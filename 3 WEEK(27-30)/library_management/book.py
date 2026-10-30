
"""Manage books in the library."""

import json
from pathlib import Path
from typing import Any

from storage import load_data, save_data
from validator import validate_id, validate_text
from exceptions import (
    BookNotFoundError,
    BookNotAvailableError,
    DuplicateIDError,
)

BOOKS_FILE = Path(__file__).parent / "books.json"
DATA_BOOKS_FILE = "books.json"


class Book:
    """Represent a book in the library."""

    def __init__(
        self, book_id: int, title: str, author: str
    ) -> None:
        """Initialize book details."""
        self.book_id = validate_id(str(book_id))
        self.title = validate_text(title, "Title")
        self.author = validate_text(author, "Author")
        self.is_available = True

    def update_availability(self, availability: bool) -> None:
        """Update book availability."""
        self.is_available = availability

    def update_details(self, title: str, author: str) -> None:
        """Update the book title and author."""
        new_title = validate_text(title, "Title")
        new_author = validate_text(author, "Author")

        self.title = new_title
        self.author = new_author

    def display_details(self) -> None:
        """Display book information."""
        print(f"Book ID: {self.book_id}")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Available: {self.is_available}")


def load_books() -> list[Book]:
    """Load books from JSON storage."""

    data_file = BOOKS_FILE.parent / "data" / DATA_BOOKS_FILE

    if not data_file.exists() and BOOKS_FILE.exists():
        try:
            with BOOKS_FILE.open("r", encoding="utf-8") as file:
                book_data: Any = json.load(file)

            save_data(DATA_BOOKS_FILE, book_data)

        except (OSError, json.JSONDecodeError, TypeError, ValueError) as error:
            print(f"Error loading books: {error}")
            return []
    else:
        try:
            book_data = load_data(DATA_BOOKS_FILE)

        except (OSError, ValueError) as error:
            print(f"Error loading books: {error}")
            return []

    try:
        if not isinstance(book_data, list):
            raise ValueError("Book data must be a list.")

        loaded_books = []

        for data in book_data:
            if not isinstance(data, dict):
                raise ValueError("Invalid book record.")

            book = Book(
                int(data["book_id"]),
                data["title"],
                data["author"],
            )

            availability = data.get("is_available", True)

            if not isinstance(availability, bool):
                raise ValueError("Invalid book availability value.")

            book.update_availability(availability)
            loaded_books.append(book)

        return loaded_books

    except (KeyError, TypeError, ValueError) as error:
        print(f"Error loading books: {error}")
        return []


# Load saved books when the module starts.
books: list[Book] = load_books()


def save_books() -> None:
    """Save all books to JSON storage."""

    book_data = [
        {
            "book_id": book.book_id,
            "title": book.title,
            "author": book.author,
            "is_available": book.is_available,
        }
        for book in books
    ]

    save_data(DATA_BOOKS_FILE, book_data)


def add_book(book: Book) -> None:
    """Add a book if its ID is not already used."""

    if any(existing.book_id == book.book_id for existing in books):
        raise DuplicateIDError(
            f"Book ID {book.book_id} already exists."
        )

    books.append(book)

    try:
        save_books()
    except (OSError, ValueError):
        books.remove(book)
        raise

    print(f"Book '{book.title}' added successfully.")


def search_book(book_id: int) -> None:
    """Find and display a book by ID."""

    for book in books:
        if book.book_id == book_id:
            book.display_details()
            return

    raise BookNotFoundError(
        f"Book with ID {book_id} not found."
    )


def delete_book(book_id: int) -> None:
    """Delete a book if it is available."""

    for book in books:
        if book.book_id == book_id:

            if not book.is_available:
                raise BookNotAvailableError(
                    "Cannot delete a book that is currently issued."
                )

            books.remove(book)

            try:
                save_books()
            except (OSError, ValueError):
                books.append(book)
                raise

            print(f"Book {book_id} deleted successfully.")
            return

    raise BookNotFoundError(
        f"Book {book_id} not found."
    )


def list_books() -> None:
    """Display all books."""

    if not books:
        print("No books in the library.")
        return

    for book in books:
        print("--------------------")
        book.display_details()


def update_book(book_id: int, title: str, author: str) -> None:
    """Update an existing book's details."""

    for book in books:
        if book.book_id == book_id:

            old_title = book.title
            old_author = book.author

            book.update_details(title, author)

            try:
                save_books()
            except (OSError, ValueError):
                book.title = old_title
                book.author = old_author
                raise

            print("Book details updated successfully.")
            return

    raise BookNotFoundError(
        f"Book with ID {book_id} not found."
    )


def manage_books() -> None:
    """Display the book management menu."""

    while True:
        print("\n--- MANAGE BOOKS ---")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Delete Book")
        print("4. Display All Books")
        print("5. Update Book Details")
        print("6. Return to Main Menu")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            try:
                book_id = validate_id(input("Enter book ID: "))
                title = validate_text(
                    input("Enter book title: "), "Title"
                )
                author = validate_text(
                    input("Enter author name: "), "Author"
                )

                add_book(Book(book_id, title, author))

            except (ValueError, DuplicateIDError, OSError) as error:
                print(f"Error: {error}")

        elif choice == "2":
            try:
                book_id = validate_id(
                    input("Enter book ID to search: ")
                )
                search_book(book_id)

            except (ValueError, BookNotFoundError) as error:
                print(f"Error: {error}")

        elif choice == "3":
            try:
                book_id = validate_id(
                    input("Enter book ID to delete: ")
                )
                delete_book(book_id)

            except (
                ValueError,
                BookNotFoundError,
                BookNotAvailableError,
                OSError,
            ) as error:
                print(f"Error: {error}")

        elif choice == "4":
            list_books()

        elif choice == "5":
            try:
                book_id = validate_id(
                    input("Enter book ID to update: ")
                )
                title = validate_text(
                    input("Enter new title: "), "Title"
                )
                author = validate_text(
                    input("Enter new author: "), "Author"
                )

                update_book(book_id, title, author)

            except (ValueError, BookNotFoundError, OSError) as error:
                print(f"Error: {error}")

        elif choice == "6":
            print("Returning to the main menu.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    print("ALL BOOKS")
    list_books()
