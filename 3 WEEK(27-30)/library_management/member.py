
"""Manage members in the library."""

import json
from pathlib import Path
from typing import Any

from storage import load_data, save_data
from validator import validate_id, validate_text, validate_email
from exceptions import DuplicateIDError, MemberNotFoundError

MEMBERS_FILE = Path(__file__).parent / "members.json"
DATA_MEMBERS_FILE = "members.json"


class Member:
    """Represent a member of the library."""

    def __init__(
        self, member_id: int, name: str, email: str
    ) -> None:
        """Initialize member details."""
        self.member_id = validate_id(str(member_id))
        self.name = validate_text(name, "Name")
        self.email = validate_email(email)

    def update_details(self, name: str, email: str) -> None:
        """Update the member's name and email."""
        new_name = validate_text(name, "Name")
        new_email = validate_email(email)

        self.name = new_name
        self.email = new_email

    def display_details(self) -> None:
        """Display member information."""
        print(f"Member ID: {self.member_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")


def load_members() -> list[Member]:
    """Load member records from JSON storage."""

    data_file = MEMBERS_FILE.parent / "data" / DATA_MEMBERS_FILE

    if not data_file.exists() and MEMBERS_FILE.exists():
        try:
            with MEMBERS_FILE.open("r", encoding="utf-8") as file:
                member_data: Any = json.load(file)

            save_data(DATA_MEMBERS_FILE, member_data)

        except (OSError, json.JSONDecodeError, TypeError, ValueError) as error:
            print(f"Error loading members: {error}")
            return []
    else:
        try:
            member_data = load_data(DATA_MEMBERS_FILE)

        except (OSError, ValueError) as error:
            print(f"Error loading members: {error}")
            return []

    try:
        if not isinstance(member_data, list):
            raise ValueError("Member data must be a list.")

        loaded_members = []

        for data in member_data:
            if not isinstance(data, dict):
                raise ValueError("Invalid member record.")

            member = Member(
                int(data["member_id"]),
                data["name"],
                data["email"],
            )

            loaded_members.append(member)

        return loaded_members

    except (KeyError, TypeError, ValueError) as error:
        print(f"Error loading members: {error}")
        return []


# Load saved members when the module starts.
members: list[Member] = load_members()


def save_members() -> None:
    """Save all members to JSON storage."""

    member_data = [
        {
            "member_id": member.member_id,
            "name": member.name,
            "email": member.email,
        }
        for member in members
    ]

    save_data(DATA_MEMBERS_FILE, member_data)


def add_member(member: Member) -> None:
    """Add a member if the ID is not already used."""

    if any(
        existing.member_id == member.member_id
        for existing in members
    ):
        raise DuplicateIDError(
            f"Member ID {member.member_id} already exists."
        )

    members.append(member)

    try:
        save_members()
    except (OSError, ValueError):
        members.remove(member)
        raise

    print(f"Member '{member.name}' added successfully.")


def search_member(member_id: int) -> None:
    """Find and display a member by ID."""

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

            try:
                save_members()
            except (OSError, ValueError):
                members.append(member)
                raise

            print(f"Member {member_id} deleted successfully.")
            return

    raise MemberNotFoundError(
        f"Member with ID {member_id} not found."
    )


def update_member(
    member_id: int, name: str, email: str
) -> None:
    """Update an existing member's details."""

    for member in members:
        if member.member_id == member_id:
            old_name = member.name
            old_email = member.email

            member.update_details(name, email)

            try:
                save_members()
            except (OSError, ValueError):
                member.name = old_name
                member.email = old_email
                raise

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
                member_id = validate_id(
                    input("Enter member ID: ")
                )
                name = validate_text(
                    input("Enter member name: "), "Name"
                )
                email = validate_email(
                    input("Enter member email: ")
                )

                add_member(Member(member_id, name, email))

            except (
                ValueError,
                DuplicateIDError,
                OSError,
            ) as error:
                print(f"Error: {error}")

        elif choice == "2":
            try:
                member_id = validate_id(
                    input("Enter member ID to search: ")
                )
                search_member(member_id)

            except (ValueError, MemberNotFoundError) as error:
                print(f"Error: {error}")

        elif choice == "3":
            try:
                member_id = validate_id(
                    input("Enter member ID to delete: ")
                )
                delete_member(member_id)

            except (
                ValueError,
                MemberNotFoundError,
                OSError,
            ) as error:
                print(f"Error: {error}")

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

            except (
                ValueError,
                MemberNotFoundError,
                OSError,
            ) as error:
                print(f"Error: {error}")

        elif choice == "6":
            print("Returning to the main menu.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    print("TESTING MEMBER MANAGEMENT")
    list_members()
