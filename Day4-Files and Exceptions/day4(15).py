import math
import json
import csv

print("1. MODULES")

number = 25
print("Square root:", math.sqrt(number))


print("\n2. FILE HANDLING")


with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Hello! I am learning Python.\n")
    file.write("Today I am practising file handling.")

print("Text file created successfully.")


with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()

print("File content:")
print(content)


print("\n3. EXCEPTION HANDLING")

try:
    first_number = int(input("Enter the first number: "))
    second_number = int(input("Enter the second number: "))

    result = first_number / second_number
    print("Division result:", result)

except ValueError:
    print("Please enter valid whole numbers.")

except ZeroDivisionError:
    print("You cannot divide by zero.")


print("\n4. JSON FILE")

student = {
    "name": "Chandra",
    "course": "Python",
    "day": 4
}

with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

with open("student.json", "r", encoding="utf-8") as file:
    loaded_student = json.load(file)

print("Student details:", loaded_student)


print("\n5. CSV FILE")

students = [
    ["Name", "Marks"],
    ["Chandra", 82],
    ["Ravi", 68],
    ["Priya", 91]
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(students)

print("CSV file created successfully.")

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    print("Student records:")
    for row in reader:
        print(row)


