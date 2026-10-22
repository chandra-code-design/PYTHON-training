
import json

FILE_NAME = "contacts.json"


def load_contacts():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Contacts file is invalid. Starting with an empty list.")
        return []


def save_contacts():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=4)


contacts = load_contacts()


def show_menu():
    print("\n--- Contact Manager ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Exit")


def add_contact():
    name = input("Enter contact name: ").strip()
    phone = input("Enter phone number: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    if not phone.isdigit():
        print("Phone number must contain digits only.")
        return

    contact = {
        "name": name,
        "phone": phone
    }

    contacts.append(contact)

    try:
        save_contacts()
        print("Contact added successfully!")

    except OSError:
        contacts.pop()
        print("Error: Could not save the contact.")


def view_contacts():
    if not contacts:
        print("No contacts found.")
        return

    print("\n--- Saved Contacts ---")

    for contact in contacts:
        print(contact["name"], "-", contact["phone"])


def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_contact()

        elif choice == "2":
            view_contacts()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
