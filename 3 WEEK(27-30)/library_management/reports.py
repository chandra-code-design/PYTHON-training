
# Story 4: Library Management System
# This file generates reports about library books and borrowers.

from book import books
from issue import issues, calculate_fine


def list_available_books() -> None:
    """Display all books currently available in the library."""

    print("\n--- AVAILABLE BOOKS ---")

    found = False

    for book in books:
        if book.is_available:
            print("--------------------")
            book.display_details()
            found = True

    if not found:
        print("No available books found.")


def list_borrowed_books() -> None:
    """Display all books that have not yet been returned."""

    print("\n--- BORROWED BOOKS ---")

    found = False

    for issue in issues:
        if not issue.return_date:
            print("--------------------")
            issue.display_details()
            found = True

    if not found:
        print("No borrowed books found.")


def list_top_borrowers() -> None:
    """Display members ranked by their borrowing transactions."""

    print("\n--- TOP BORROWERS ---")

    borrower_counts: dict[int, int] = {}

    for issue in issues:
        member_id = issue.member_id

        if member_id in borrower_counts:
            borrower_counts[member_id] += 1
        else:
            borrower_counts[member_id] = 1

    if not borrower_counts:
        print("No borrowing records found.")
        return

    sorted_borrowers = sorted(
        borrower_counts.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for member_id, count in sorted_borrowers:
        print(f"Member ID: {member_id}")
        print(f"Books borrowed: {count}")
        print("--------------------")


def generate_fine_report() -> None:
    """Display individual fines and the total fine amount."""

    print("\n--- FINE REPORT ---")

    if not issues:
        print("No issue records found.")
        return

    total_fines = 0

    for issue in issues:
        fine = calculate_fine(
            issue.due_date,
            issue.return_date
        )

        print(f"Issue ID: {issue.issue_id}")
        print(f"Book ID: {issue.book_id}")
        print(f"Member ID: {issue.member_id}")
        print(f"Fine: ₹{fine}")
        print("--------------------")

        total_fines += fine

    print(f"Total fines: ₹{total_fines}")
