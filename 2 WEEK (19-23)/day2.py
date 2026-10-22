
from contact import Contact

my_contact = Contact("Chandra", "9876543210", "chandra@example.com")


print("First contact:")
my_contact.display()
print("Uppercase name:", my_contact.name.upper())
print("Contact details:", my_contact.get_details())

print()


print("Test 1: Valid phone number")
my_contact.update_phone("9999999999")
my_contact.display()

print()


print("Test 2: Invalid phone number")
my_contact.update_phone("12345")
my_contact.display()

print()


print("Test 3: Phone number containing letters")
my_contact.update_phone("12345abcde")
my_contact.display()

print()


contact2 = Contact("Rahul", "9123456780", "rahul@example.com")


print("Second contact:")
contact2.display()
print("Contact details:", contact2.get_details())
