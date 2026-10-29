
# Library Management System


print("     LIBRARY MANAGEMENT SYSTEM")             # Display the available options
print("===================================")

print("\nWelcome to the Library Management System!")       # Display the available options
print("1. Manage Books")
print("2. Manage Members")
print("3. Issue or Return Books")
print("4. View Reports")
print("5. Exit")

choice = input("\nEnter your choice (1-5): ")   # Ask the user to select an option


if choice == "1":                        # Display the selected option
    print("You selected Manage Books.")

elif choice == "2":
    print("You selected Manage Members.")

elif choice == "3":
    print("You selected Issue or Return Books.")

elif choice == "4":
    print("You selected View Reports.")

elif choice == "5":
    print("Thank you for using the Library Management System!")

else:
    print("Invalid choice. Please enter a number from 1 to 5.")

