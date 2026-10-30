
"""Manage issuing and returning books in the library."""

import json
from pathlib import Path
from datetime import date, timedelta
from typing import Optional

from book import books, save_books, Book
from member import members, Member
from storage import load_data, save_data
from validator import validate_id
from exceptions import (
    BookNotFoundError,
    MemberNotFoundError,
    BookNotAvailableError,
    LibraryError,
)

ISSUES_FILE = Path(__file__).parent / "issues.json"
DATA_ISSUES_FILE = "issues.json"

LOAN_PERIOD_DAYS = 14
FINE_PER_DAY = 5


class Issue:
    """Represent a book issued to a library member."""

    def __init__(
        self,
        issue_id: int,
        book_id: int,
        member_id: int,
        issue_date: str,
        due_date: str,
        return_date: str = "",
        book: Optional[Book] = None,
        member: Optional[Member] = None,
    ) -> None:
        """Initialize issue details and related objects."""

        self.issue_id = validate_id(str(issue_id))
        self.book_id = validate_id(str(book_id))
        self.member_id = validate_id(str(member_id))

        # Check that the dates use the correct format.
        date.fromisoformat(issue_date)
        date.fromisoformat(due_date)

        if return_date:
            date.fromisoformat(return_date)

        self.issue_date = issue_date
        self.due_date = due_date
        self.return_date = return_date

        self.book = book
        self.member = member

    def display_details(self) -> None:
        """Display issue information."""

        print(f"Issue ID: {self.issue_id}")
        print(f"Book ID: {self.book_id}")
        print(f"Member ID: {self.member_id}")
        print(f"Issue Date: {self.issue_date}")
        print(f"Due Date: {self.due_date}")

        if self.return_date:
            print(f"Return Date: {self.return_date}")
        else:
            print("Return Date: Not returned")


def find_book(book_id: int) -> Book:
    """Find a book using its ID."""

    for book in books:
        if book.book_id == book_id:
            return book

    raise BookNotFoundError(
        f"Book with ID {book_id} not found."
    )


def find_member(member_id: int) -> Member:
    """Find a member using their ID."""

    for member in members:
        if member.member_id == member_id:
            return member

    raise MemberNotFoundError(
        f"Member with ID {member_id} not found."
    )


def load_issues() -> list[Issue]:
    """Load issue records from JSON storage."""

    data_file = ISSUES_FILE.parent / "data" / DATA_ISSUES_FILE

    if not data_file.exists() and ISSUES_FILE.exists():
        try:
            with ISSUES_FILE.open("r", encoding="utf-8") as file:
                issue_data = json.load(file)

            save_data(DATA_ISSUES_FILE, issue_data)

        except (OSError, json.JSONDecodeError, TypeError, ValueError) as error:
            print(f"Error loading issues: {error}")
            return []

    else:
        try:
            issue_data = load_data(DATA_ISSUES_FILE)

        except (OSError, ValueError) as error:
            print(f"Error loading issues: {error}")
            return []

    try:
        if not isinstance(issue_data, list):
            raise ValueError("Issue data must be a list.")

        loaded_issues = []

        for data in issue_data:
            if not isinstance(data, dict):
                raise ValueError("Invalid issue record.")

            book_id = validate_id(str(data["book_id"]))
            member_id = validate_id(str(data["member_id"]))

            issue = Issue(
                issue_id=int(data["issue_id"]),
                book_id=book_id,
                member_id=member_id,
                issue_date=data["issue_date"],
                due_date=data["due_date"],
                return_date=data.get("return_date", ""),
                book=find_book(book_id),
                member=find_member(member_id),
            )

            loaded_issues.append(issue)

        return loaded_issues

    except (
        KeyError,
        TypeError,
        ValueError,
        LibraryError,
    ) as error:
        print(f"Error loading issues: {error}")
        return []


# Load saved issue records when the module starts.
issues: list[Issue] = load_issues()


def save_issues() -> None:
    """Save all issue records to JSON storage."""

    issue_data = [
        {
            "issue_id": issue.issue_id,
            "book_id": issue.book_id,
            "member_id": issue.member_id,
            "issue_date": issue.issue_date,
            "due_date": issue.due_date,
            "return_date": issue.return_date,
        }
        for issue in issues
    ]

    save_data(DATA_ISSUES_FILE, issue_data)


def issue_book(book_id: int, member_id: int) -> None:
    """Issue an available book to a registered member."""

    book = find_book(book_id)
    member = find_member(member_id)

    if not book.is_available:
        raise BookNotAvailableError(
            f"Book '{book.title}' is already issued."
        )

    issue_id = max(
        (issue.issue_id for issue in issues),
        default=0,
    ) + 1

    issue_date = date.today()
    due_date = issue_date + timedelta(days=LOAN_PERIOD_DAYS)

    new_issue = Issue(
        issue_id=issue_id,
        book_id=book_id,
        member_id=member_id,
        issue_date=issue_date.isoformat(),
        due_date=due_date.isoformat(),
        book=book,
        member=member,
    )

    issues.append(new_issue)
    book.update_availability(False)

    try:
        save_books()
        save_issues()

    except (OSError, ValueError):
        issues.remove(new_issue)
        book.update_availability(True)

        # Try to restore the saved records.
        try:
            save_books()
            save_issues()
        except (OSError, ValueError):
            pass

        raise

    print(f"Book '{book.title}' issued to {member.name}.")
    print(f"Due date: {due_date.isoformat()}")


def calculate_fine(due_date: str, return_date: str = "") -> int:
    """Calculate the fine for a late book return."""

    due = date.fromisoformat(due_date)

    if return_date:
        actual_return_date = date.fromisoformat(return_date)
    else:
        actual_return_date = date.today()

    late_days = max(
        (actual_return_date - due).days,
        0,
    )

    return late_days * FINE_PER_DAY


def return_book(book_id: int) -> None:
    """Return an issued book and calculate its fine."""

    for issue in issues:
        if issue.book_id == book_id and not issue.return_date:

            book = find_book(book_id)
            return_date = date.today().isoformat()

            issue.return_date = return_date
            book.update_availability(True)

            try:
                save_books()
                save_issues()

            except (OSError, ValueError):
                issue.return_date = ""
                book.update_availability(False)

                # Try to restore the saved records.
                try:
                    save_books()
                    save_issues()
                except (OSError, ValueError):
                    pass

                raise

            fine = calculate_fine(
                issue.due_date,
                issue.return_date,
            )

            print(f"Book '{book.title}' returned successfully.")
            print(f"Return date: {issue.return_date}")
            print(f"Late fine: ₹{fine}")

            return

    raise LibraryError(
        f"No active issue found for book ID {book_id}."
    )


def list_issues() -> None:
    """Display all issue records and their fines."""

    if not issues:
        print("No issue records found.")
        return

    for issue in issues:
        print("--------------------")
        issue.display_details()

        fine = calculate_fine(
            issue.due_date,
            issue.return_date,
        )

        print(f"Fine: ₹{fine}")


def manage_issues() -> None:
    """Display the issue and return management menu."""

    while True:
        print("\n--- ISSUE OR RETURN BOOKS ---")
        print("1. Issue Book")
        print("2. Return Book")
        print("3. Display Issue Records")
        print("4. Return to Main Menu")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            try:
                book_id = validate_id(
                    input("Enter book ID: ")
                )
                member_id = validate_id(
                    input("Enter member ID: ")
                )

                issue_book(book_id, member_id)

            except (
                BookNotFoundError,
                MemberNotFoundError,
                BookNotAvailableError,
                ValueError,
                OSError,
            ) as error:
                print(f"Issue error: {error}")

        elif choice == "2":
            try:
                book_id = validate_id(
                    input("Enter book ID to return: ")
                )

                return_book(book_id)

            except (LibraryError, ValueError, OSError) as error:
                print(f"Return error: {error}")

        elif choice == "3":
            list_issues()

        elif choice == "4":
            print("Returning to the main menu.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    manage_issues()
