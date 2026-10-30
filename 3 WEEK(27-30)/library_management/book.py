
# Story 4: Library Management System
# This file manages books in the library.

# Import the storage functions
from storage import load_data, save_data

# Import validation functions
from validator import validate_id, validate_text

# Import custom exceptions
from exceptions import (
    LibraryError,
    BookNotFoundError,
    BookNotAvailableError,
    DuplicateIDError
)

# Import Path to find the books.json file
from pathlib import Path

# Store the location of the original JSON file
BOOKS_FILE = Path(__file__).parent / "books.json"

# Store the location of the new JSON file
DATA_BOOKS_FILE = "books.json"


# Define the Book class
class Book:
    """Represent a book in the library."""

    # Initialize the book details
    def __init__(self, book_id: int, title: str, author: str):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = True

    # Update the book's availability
    def update_availability(self, availability: bool) -> None:
        """Update whether the book is available."""
        self.is_available = availability

    # Update the book's title and author
    def update_details(self, title: str, author: str) -> None:
        """Update the book's title and author."""
        self.title = title
        self.author = author

    # Display the book details
    def display_details(self) -> None:
        """Display the book's information."""
        print(f"Book ID: {self.book_id}")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Available: {self.is_available}")


# Load books from the JSON file
def load_books() -> list[Book]:
    """Load books from JSON storage."""
    data_folder = Path(__file__).parent / "data"
    data_file = data_folder / DATA_BOOKS_FILE

    # Load existing data from the new storage location
    if data_file.exists():
        book_data = load_data(DATA_BOOKS_FILE)

    # Otherwise, copy the existing books into the new location
    elif BOOKS_FILE.exists():
        try:
            import json

            with open(BOOKS_FILE, "r", encoding="utf-8") as file:
                book_data = json.load(file)

            # Save the existing books in the new location
            save_data(DATA_BOOKS_FILE, book_data)

        # Handle errors while reading the original file
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            print(f"Error loading books: {error}")
            return []

    else:
        return []

    try:
        # Create Book objects using the saved details
        loaded_books = []

        for data in book_data:
            book = Book(
                int(data["book_id"]),
                data["title"],
                data["author"]
            )

            # Restore the saved availability
            book.update_availability(data.get("is_available", True))
            loaded_books.append(book)

        return loaded_books

    # Handle errors while creating Book objects
    except (KeyError, TypeError, ValueError) as error:
        print(f"Error loading books: {error}")
        return []


# Create a list of books for the library
books: list[Book] = load_books()


# Save all books to the JSON file
def save_books() -> None:
    """Save all books to JSON storage."""
    book_data = []

    # Convert each Book object into a dictionary
    for book in books:
        book_data.append({
            "book_id": book.book_id,
            "title": book.title,
            "author": book.author,
            "is_available": book.is_available
        })

    # Save the book details using the storage module
    save_data(DATA_BOOKS_FILE, book_data)


# Add a new book to the library
def add_book(book: Book) -> None:
    """Add a book if its ID is not already in use."""

    # Check whether the book ID already exists
    for existing_book in books:
        if existing_book.book_id == book.book_id:
            raise DuplicateIDError(
                f"Book ID {book.book_id} already exists."
            )

    # Add the book to the list
    books.append(book)

    # Save the updated book list
    save_books()
    print(f"Book '{book.title}' added successfully.")


# Search for a book using its ID
def search_book(book_id: int) -> None:
    """Search for and display a book by ID."""

    for book in books:
        if book.book_id == book_id:
            book.display_details()
            return

    raise BookNotFoundError(f"Book with ID {book_id} not found.")


# Delete a book using its ID
def delete_book(book_id: int) -> None:
    """Delete a book if it is available."""

    for book in books:
        if book.book_id == book_id:

            # Do not delete a book that is currently borrowed
            if not book.is_available:
                raise BookNotAvailableError(
                    "Cannot delete a book that is currently issued."
                )

            books.remove(book)

            # Save the updated book list
            save_books()
            print(f"Book {book_id} deleted successfully.")
            return

    raise BookNotFoundError(f"Book {book_id} not found.")


# Display all books in the library
def list_books() -> None:
    """Display all books."""

    if not books:
        print("No books in the library.")
        return

    for book in books:
        print("--------------------")
        book.display_details()


# Update book details using its ID
def update_book(book_id: int, title: str, author: str) -> None:
    """Update a book's title and author."""

    for book in books:
        if book.book_id == book_id:
            book.update_details(title, author)

            # Save the updated book details
            save_books()
            print("Book details updated successfully.")
            return

    raise BookNotFoundError(f"Book with ID {book_id} not found.")


# Show the menu for managing books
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
                title = validate_text(input("Enter book title: "), "Title")
                author = validate_text(input("Enter author name: "), "Author")

                add_book(Book(book_id, title, author))

            except ValueError as error:
                print(f"Invalid input: {error}")

            except DuplicateIDError as error:
                print(f"Duplicate ID error: {error}")

        elif choice == "2":
            try:
                book_id = validate_id(input("Enter book ID to search: "))
                search_book(book_id)

            except ValueError as error:
                print(f"Invalid input: {error}")

            except BookNotFoundError as error:
                print(f"Book error: {error}")

        elif choice == "3":
            try:
                book_id = validate_id(input("Enter book ID to delete: "))
                delete_book(book_id)

            except ValueError as error:
                print(f"Invalid input: {error}")

            except LibraryError as error:
                print(f"Library error: {error}")

        elif choice == "4":
            list_books()

        elif choice == "5":
            try:
                book_id = validate_id(input("Enter book ID to update: "))
                title = validate_text(input("Enter new title: "), "Title")
                author = validate_text(input("Enter new author: "), "Author")

                update_book(book_id, title, author)

            except ValueError as error:
                print(f"Invalid input: {error}")

            except BookNotFoundError as error:
                print(f"Book error: {error}")

        elif choice == "6":
            print("Returning to the main menu.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


# Test the search feature
# Run these tests only when this file is executed directly
if __name__ == "__main__":
    print("SEARCHING FOR BOOK ID 2")

    try:
        search_book(2)
    except BookNotFoundError as error:
        print("Book error:", error)

    # Test displaying all books
    print("\nALL BOOKS")
    list_books()
