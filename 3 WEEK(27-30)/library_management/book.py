
# Library Management System
                            # This file contains the Book class.


class Book:   # Define the Book class

    def __init__(self, book_id: int, title: str, author: str):    # Initialize the book details
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = True

    def update_availability(self, availability: bool):   # Update the book's availability
        self.is_available = availability

    def update_details(self, title: str, author: str):   # Update the book's title and author
        self.title = title
        self.author = author

    def display_details(self):                     # Display the book details
        print(f"Book ID: {self.book_id}")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Available: {self.is_available}")

book1 = Book(1, "Python Basics", "John Smith")  # Create a book object for testing

print("Before updating:")   # Display the original book details
book1.display_details()

book1.update_availability(False)  # Mark the book as borrowed

print("\nAfter updating:")  # Display the updated book details
book1.display_details()

book1.update_details("Advanced Python", "David Smith")  # Update the book's details

print("\nAfter updating book details:")  # Display the updated book details
book1.display_details()

books = [book1]  # Store the book object in a list

def delete_book(book_id: int):  # Delete a book from the library
    
    for book in books:  # Search for the book using its ID
        if book.book_id == book_id:
            books.remove(book)
            print(f"Book {book_id} deleted successfully.")
            return

    print(f"Book {book_id} not found.")  # Display a message if the book is not found

delete_book(1)  # Delete the book with ID 1

print("Remaining books:", len(books))  # Display the remaining books
