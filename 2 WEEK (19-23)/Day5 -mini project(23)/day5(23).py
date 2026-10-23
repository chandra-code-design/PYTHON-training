
import json
from pathlib import Path

FILE_NAME = Path(__file__).with_name("contacts.json")


def load_contacts():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Contacts file is invalid. Starting with an empty list.")
        return []


def save_contacts(contacts):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=4)


def show_menu():
    print("\n--- Contact Manager ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Exit")


def add_contact(contacts):
    name = input("Enter contact name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email address: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    if not phone.isdigit() or len(phone) != 10:
        print("Phone number must contain exactly 10 digits.")
        return

    if not email or "@" not in email:
        print("Please enter a valid email address.")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)

    try:
        save_contacts(contacts)
        print("Contact added successfully!")

    except OSError:
        contacts.pop()
        print("Error: Could not save the contact.")


def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print("\n--- Saved Contacts ---")

    for contact in contacts:
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact.get("email", "Not provided"))
        print("-" * 25)


def main():
    contacts = load_contacts()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            view_contacts(contacts)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
