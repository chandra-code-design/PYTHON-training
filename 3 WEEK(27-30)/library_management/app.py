
# Story 4: Library Management System

# Import the book management function
from book import manage_books

# Import the member management function
from member import manage_members

# Import the issue management function
from issue import manage_issues

# Import the report functions
from reports import (
    list_available_books,
    list_borrowed_books,
    list_top_borrowers,
    generate_fine_report
)


# Show the reports menu
def manage_reports() -> None:
    """Display the reports menu and run the selected report."""
    while True:
        print("\n--- VIEW REPORTS ---")
        print("1. List Available Books")
        print("2. List Borrowed Books")
        print("3. View Top Borrowers")
        print("4. Generate Fine Report")
        print("5. Return to Main Menu")

        report_choice = input("Enter your choice (1-5): ").strip()

        if report_choice == "1":
            list_available_books()
        elif report_choice == "2":
            list_borrowed_books()
        elif report_choice == "3":
            list_top_borrowers()
        elif report_choice == "4":
            generate_fine_report()
        elif report_choice == "5":
            print("Returning to the main menu.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


# Keep showing the main menu until the user chooses Exit
def main() -> None:
    """Run the main Library Management System menu."""
    while True:
        print("\n     LIBRARY MANAGEMENT SYSTEM")
        print("===================================")

        print("\nWelcome to the Library Management System!")
        print("1. Manage Books")
        print("2. Manage Members")
        print("3. Issue or Return Books")
        print("4. View Reports")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            print("You selected Manage Books.")
            manage_books()
        elif choice == "2":
            print("You selected Manage Members.")
            manage_members()
        elif choice == "3":
            print("You selected Issue or Return Books.")
            manage_issues()
        elif choice == "4":
            print("You selected View Reports.")
            manage_reports()
        elif choice == "5":
            print("Thank you for using the Library Management System!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


# Run the application only when this file is executed directly
if __name__ == "__main__":
    main()
