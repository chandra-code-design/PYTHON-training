
name = "Chandra"
course = "Python Training"

print("\n1. STRINGS")
print("Name:", name)
print("Course:", course)
print("Uppercase name:", name.upper())


a = 10
b = 5

print("\n2. NUMBERS")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)


subjects = ["Python", "SQL", "Git"]
subjects.append("Excel")

print("\n3. LISTS")
print("Subjects:", subjects)
print("First subject:", subjects[0])


days = ("Monday", "Tuesday", "Wednesday")

print("\n4. TUPLES")
print("Training days:", days)
print("First day:", days[0])


skills = {"Python", "SQL", "Python", "Git"}

print("\n5. SETS")
print("Unique skills:", skills)


student = {
    "name": "Chandra",
    "age": 25,
    "course": "Python"
}

print("\n6. DICTIONARIES")
print("Student:", student)
print("Name:", student["name"])
print("Course:", student["course"])


print("\n7. PRACTICE")
print("Number of subjects:", len(subjects))

if a > b:
    print(a, "is greater than", b)