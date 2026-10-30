
# Story 4: Library Management System
# This file defines custom exceptions for the library system.


# Base exception for library-related errors
class LibraryError(Exception):
    """Base exception for library management errors."""
    pass


# Exception raised when a book cannot be found
class BookNotFoundError(LibraryError):
    """Raised when the requested book does not exist."""
    pass


# Exception raised when a member cannot be found
class MemberNotFoundError(LibraryError):
    """Raised when the requested member does not exist."""
    pass


# Exception raised when a book is already issued
class BookNotAvailableError(LibraryError):
    """Raised when a book is not available for issuing."""
    pass


# Exception raised when an ID already exists
class DuplicateIDError(LibraryError):
    """Raised when a book ID or member ID already exists."""
    pass


# Exception raised when input data is invalid
class ValidationError(LibraryError):
    """Raised when input data fails validation."""
    pass


# Test the custom exceptions
if __name__ == "__main__":
    try:
        raise BookNotAvailableError("This book is already issued.")

    except BookNotAvailableError as error:
        print("Book error handled:", error)

    except LibraryError as error:
        print("Library error handled:", error)

    print("Custom exceptions are working!")
