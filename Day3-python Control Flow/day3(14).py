
print("\n1. CONDITIONS")

marks = 82

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
else:
    print("Grade: Needs improvement")


print("\n2. LOOPS")

print("Numbers from 1 to 5:")
for number in range(1, 6):
    print(number)

count = 3
while count > 0:
    print("Countdown:", count)
    count -= 1


print("\n3. FUNCTIONS")

def greet(name):
    return f"Hello, {name}!"

def add_numbers(a, b):
    return a + b

print(greet("Chandra"))
print("Sum:", add_numbers(10, 5))


print("\n4. LIST COMPREHENSION")

numbers = [1, 2, 3, 4, 5, 6]

squares = [number ** 2 for number in numbers]
even_numbers = [number for number in numbers if number % 2 == 0]

print("Numbers:", numbers)
print("Squares:", squares)
print("Even numbers:", even_numbers)


print("\n5. PRACTICE")

students = {"Chandra": 82, "Ravi": 68, "Priya": 91}

def get_result(mark):
    if mark >= 75:
        return "Pass with good marks"
    elif mark >= 50:
        return "Pass"
    return "Needs improvement"

for name, mark in students.items():
    print(f"{name}: {mark} - {get_result(mark)}")
