
class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def display(self):
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("Email:", self.email)

    def get_details(self):
        return f"{self.name} | {self.phone} | {self.email}"

    def update_phone(self, new_phone):
        if not new_phone.isdigit() or len(new_phone) != 10:
            print("Error: Phone number must contain exactly 10 digits.")
            return

        self.phone = new_phone
        print("Phone number updated successfully.")
