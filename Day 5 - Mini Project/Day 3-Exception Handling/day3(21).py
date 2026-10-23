
import json

file_path = "Day 5 - Mini Project/Day 3-Exception Handling/contacts.json"


try:
    with open(file_path, "r") as file:
        contacts = json.load(file)

    name = input("Enter name: ").strip()
    phone = input("Enter phone (10 digits): ").strip()
    email = input("Enter email: ").strip()

    if not phone.isdigit() or len(phone) != 10:
        print("Error: Phone number must contain exactly 10 digits.")

    elif "@" not in email or "." not in email.split("@")[-1]:
        print("Error: Please enter a valid email address.")

    else:
        new_contact = {
            "name": name,
            "phone": phone,
            "email": email
        }

        contacts.append(new_contact)

        with open(file_path, "w") as file:
            json.dump(contacts, file, indent=4)

        print("Contact saved successfully!")

except FileNotFoundError:
    print("Error: Contacts file not found.")

except json.JSONDecodeError:
    print("Error: Contacts file contains invalid JSON.")
