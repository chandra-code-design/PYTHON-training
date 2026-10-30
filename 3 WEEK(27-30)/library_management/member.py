
# Story 4: Library Management System
# This file manages members in the library.

import json
from pathlib import Path

# Import storage functions
from storage import load_data, save_data

# Import validation functions
from validator import validate_id, validate_text, validate_email

# Import custom exceptions
from exceptions import DuplicateIDError, MemberNotFoundError

# Store the location of the original JSON file
MEMBERS_FILE = Path(__file__).parent / "members.json"

# Store the location of the new JSON file
DATA_MEMBERS_FILE = "members.json"


class Member:
    """Represent a member of the library."""

    def __init__(self, member_id: int, name: str, email: str):
        """Initialize member details."""
        self.member_id = member_id
        self.name = name
        self.email = email

    def update_details(self, name: str, email: str) -> None:
        """Update the member's name and email."""
        self.name = name
        self.email = email

    def display_details(self) -> None:
        """Display the member's information."""
        print(f"Member ID: {self.member_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")


def load_members() -> list[Member]:
    """Load member records from JSON storage."""

    data_folder = Path(__file__).parent / "data"
    data_file = data_folder / DATA_MEMBERS_FILE

    if data_file.exists():
        member_data = load_data(DATA_MEMBERS_FILE)

    elif MEMBERS_FILE.exists():
        try:
            with open(MEMBERS_FILE, "r", encoding="utf-8") as file:
                member_data = json.load(file)

            save_data(DATA_MEMBERS_FILE, member_data)

        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            print(f"Error loading members: {error}")
            return []

    else:
        return []

    try:
        loaded_members = []

        for data in member_data:
            member = Member(
                int(data["member_id"]),
                data["name"],
                data["email"]
            )
            loaded_members.append(member)

        return loaded_members

    except (KeyError, TypeError, ValueError) as error:
        print(f"Error loading members: {error}")
        return []


# Create a list of members for the library
members: list[Member] = load_members()


def save_members() -> None:
    """Save all member records to JSON storage."""

    member_data = []

    for member in members:
        member_data.append({
            "member_id": member.member_id,
            "name": member.name,
            "email": member.email
        })

    save_data(DATA_MEMBERS_FILE, member_data)


def add_member(member: Member) -> None:
    """Add a new member if the ID is not already in use."""

    for existing_member in members:
        if existing_member.member_id == member.member_id:
            raise DuplicateIDError(
                f"Member ID {member.member_id} already exists."
            )

    members.append(member)
    save_members()

    print(f"Member '{member.name}' added successfully.")


def search_member(member_id: int) -> None:
    """Search for and display a member by ID."""

    for member in members:
        if member.member_id == member_id:
            member.display_details()
            return

    raise MemberNotFoundError(
        f"Member with ID {member_id} not found."
    )


def delete_member(member_id: int) -> None:
    """Delete a member using their ID."""

    for member in members:
        if member.member_id == member_id:
            members.remove(member)
            save_members()

            print(f"Member {member_id} deleted successfully.")
            return

    raise MemberNotFoundError(
        f"Member with ID {member_id} not found."
    )


def update_member(member_id: int, name: str, email: str) -> None:
    """Update an existing member's details."""

    for member in members:
        if member.member_id == member_id:
            member.update_details(name, email)
            save_members()

            print("Member details updated successfully.")
            return

    raise MemberNotFoundError(
        f"Member with ID {member_id} not found."
    )


def list_members() -> None:
    """Display all registered members."""

    if not members:
        print("No members in the library.")
        return

    for member in members:
        print("--------------------")
        member.display_details()


def manage_members() -> None:
    """Display the member management menu."""

    while True:
        print("\n--- MANAGE MEMBERS ---")
        print("1. Add Member")
        print("2. Search Member")
        print("3. Delete Member")
        print("4. Display All Members")
        print("5. Update Member Details")
        print("6. Return to Main Menu")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            try:
                member_id = validate_id(input("Enter member ID: "))
                name = validate_text(input("Enter member name: "), "Name")
                email = validate_email(input("Enter member email: "))

                add_member(Member(member_id, name, email))

            except DuplicateIDError as error:
                print(f"Duplicate ID error: {error}")

            except ValueError as error:
                print(f"Invalid input: {error}")

        elif choice == "2":
            try:
                member_id = validate_id(
                    input("Enter member ID to search: ")
                )
                search_member(member_id)

            except MemberNotFoundError as error:
                print(f"Member error: {error}")

            except ValueError as error:
                print(f"Invalid input: {error}")

        elif choice == "3":
            try:
                member_id = validate_id(
                    input("Enter member ID to delete: ")
                )
                delete_member(member_id)

            except MemberNotFoundError as error:
                print(f"Member error: {error}")

            except ValueError as error:
                print(f"Invalid input: {error}")

        elif choice == "4":
            list_members()

        elif choice == "5":
            try:
                member_id = validate_id(
                    input("Enter member ID to update: ")
                )
                name = validate_text(
                    input("Enter new member name: "), "Name"
                )
                email = validate_email(
                    input("Enter new member email: ")
                )

                update_member(member_id, name, email)

            except MemberNotFoundError as error:
                print(f"Member error: {error}")

            except ValueError as error:
                print(f"Invalid input: {error}")

        elif choice == "6":
            print("Returning to the main menu.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    print("TESTING MEMBER MANAGEMENT")
    list_members()
