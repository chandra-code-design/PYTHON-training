
# Story 6 – OOP Coding Challenges

# 1. STUDENT CLASS

class Student:
    """Store and display student information."""

    def __init__(self, name: str, age: int, marks: float):
        self.name = name
        self.age = age
        self.marks = marks

    def display_details(self) -> None:
        """Display student details."""
        print("\n--- STUDENT DETAILS ---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)


# Example usage
student1 = Student("Chandra", 22, 90)

student1.display_details()



# 2. BANK ACCOUNT CLASS

class BankAccount:
    """Manage bank account deposits and withdrawals."""

    def __init__(self, account_holder: str, balance: float = 0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount: float) -> None:
        """Add money to the account."""
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return

        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount: float) -> None:
        """Withdraw money from the account."""
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print("Withdrawn:", amount)

    def display_balance(self) -> None:
        """Display account information."""
        print("\n--- BANK ACCOUNT DETAILS ---")
        print("Account Holder:", self.account_holder)
        print("Current Balance:", self.balance)


# Example usage
account1 = BankAccount("Chandra", 5000)

account1.deposit(2000)
account1.withdraw(1000)
account1.display_balance()




# 3. EMPLOYEE MANAGEMENT

class Employee:
    """Store and manage employee information."""

    def __init__(self, employee_id: int, name: str, salary: float):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def update_salary(self, new_salary: float) -> None:
        """Update employee salary."""
        if new_salary <= 0:
            print("Salary must be greater than zero.")
            return

        self.salary = new_salary
        print("Salary updated successfully.")

    def display_details(self) -> None:
        """Display employee information."""
        print("\n--- EMPLOYEE DETAILS ---")
        print("Employee ID:", self.employee_id)
        print("Name:", self.name)
        print("Salary:", self.salary)


# Example usage
employee1 = Employee(101, "Chandra", 30000)

employee1.display_details()
employee1.update_salary(35000)
employee1.display_details()


# 4. VEHICLE INHERITANCE

class Vehicle:
    """Base class for vehicles."""

    def __init__(self, brand: str, model: str):
        self.brand = brand
        self.model = model

    def display_details(self) -> None:
        print("Brand:", self.brand)
        print("Model:", self.model)


class Car(Vehicle):
    """Represent a car inherited from Vehicle."""

    def __init__(self, brand: str, model: str, doors: int):
        super().__init__(brand, model)
        self.doors = doors

    def display_car(self) -> None:
        print("\n--- CAR DETAILS ---")
        self.display_details()
        print("Number of Doors:", self.doors)


class Bike(Vehicle):
    """Represent a bike inherited from Vehicle."""

    def __init__(self, brand: str, model: str, engine_cc: int):
        super().__init__(brand, model)
        self.engine_cc = engine_cc

    def display_bike(self) -> None:
        print("\n--- BIKE DETAILS ---")
        self.display_details()
        print("Engine CC:", self.engine_cc)


# Example usage
car1 = Car("Toyota", "Innova", 4)
bike1 = Bike("Honda", "Shine", 125)

car1.display_car()
bike1.display_bike()



# 5. SHAPE AREA CALCULATOR

import math


class Shape:
    """Base class for calculating shape areas."""

    def area(self):
        pass


class Circle(Shape):
    """Calculate the area of a circle."""

    def __init__(self, radius: float):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Rectangle(Shape):
    """Calculate the area of a rectangle."""

    def __init__(self, length: float, width: float):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Triangle(Shape):
    """Calculate the area of a triangle."""

    def __init__(self, base: float, height: float):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


# Example usage
circle1 = Circle(5)
rectangle1 = Rectangle(10, 5)
triangle1 = Triangle(6, 4)

print("\n--- SHAPE AREAS ---")
print("Circle Area:", round(circle1.area(), 2))
print("Rectangle Area:", rectangle1.area())
print("Triangle Area:", triangle1.area())


# 6. SHOPPING CART

class ShoppingCart:
    """Manage products in a shopping cart."""

    def __init__(self):
        self.items = {}

    def add_item(self, name: str, price: float, quantity: int = 1):
        if price <= 0 or quantity <= 0:
            print("Price and quantity must be greater than zero.")
            return

        if name in self.items:
            self.items[name]["quantity"] += quantity
        else:
            self.items[name] = {
                "price": price,
                "quantity": quantity
            }

        print(name, "added to cart.")

    def remove_item(self, name: str):
        if name in self.items:
            del self.items[name]
            print(name, "removed from cart.")
        else:
            print("Item not found.")

    def display_cart(self):
        print("\n--- SHOPPING CART ---")

        if not self.items:
            print("Cart is empty.")
            return

        total = 0

        for name, details in self.items.items():
            item_total = details["price"] * details["quantity"]
            total += item_total

            print(
                name,
                "| Price:", details["price"],
                "| Quantity:", details["quantity"],
                "| Total:", item_total
            )

        print("Grand Total:", total)


# Example usage
cart = ShoppingCart()

cart.add_item("Laptop", 50000, 1)
cart.add_item("Mouse", 500, 2)
cart.add_item("Keyboard", 1000, 1)

cart.display_cart()

cart.remove_item("Mouse")

cart.display_cart()


# 7. MOVIE RATING SYSTEM

class Movie:
    """Store movie details and manage ratings."""

    def __init__(self, title: str):
        self.title = title
        self.ratings = []

    def add_rating(self, rating: float):
        if rating < 1 or rating > 10:
            print("Rating must be between 1 and 10.")
            return

        self.ratings.append(rating)
        print("Rating added successfully.")

    def average_rating(self):
        if not self.ratings:
            return 0

        return sum(self.ratings) / len(self.ratings)

    def display_details(self):
        print("\n--- MOVIE DETAILS ---")
        print("Movie Title:", self.title)
        print("Total Ratings:", len(self.ratings))
        print("Average Rating:", round(self.average_rating(), 2))


# Example usage
movie1 = Movie("Inception")

movie1.add_rating(9)
movie1.add_rating(8)
movie1.add_rating(10)

movie1.display_details()



# 8. HOSPITAL PATIENT RECORDS

class Patient:
    """Store and manage hospital patient records."""

    def __init__(self, patient_id: int, name: str, age: int, disease: str):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.disease = disease

    def update_disease(self, new_disease: str):
        self.disease = new_disease
        print("Patient record updated successfully.")

    def display_details(self):
        print("\n--- PATIENT DETAILS ---")
        print("Patient ID:", self.patient_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Disease:", self.disease)

# Example usage
patient1 = Patient(101, "Chandra", 22, "Fever")
patient1.display_details()
patient1.update_disease("Viral Fever")
patient1.display_details()


# 9. SCHOOL RESULT PROCESSING

class StudentResult:
    """Calculate and display student examination results."""

    def __init__(self, name: str, marks: list):
        self.name = name
        self.marks = marks

    def calculate_total(self):
        return sum(self.marks)

    def calculate_average(self):
        return self.calculate_total() / len(self.marks)

    def calculate_grade(self):
        average = self.calculate_average()

        if average >= 90:
            return "A"
        elif average >= 75:
            return "B"
        elif average >= 60:
            return "C"
        elif average >= 40:
            return "D"
        else:
            return "Fail"

    def display_result(self):
        print("\n--- SCHOOL RESULT ---")
        print("Student Name:", self.name)
        print("Marks:", self.marks)
        print("Total Marks:", self.calculate_total())
        print("Average Marks:", round(self.calculate_average(), 2))
        print("Grade:", self.calculate_grade())

# Example usage
result1 = StudentResult("Chandra", [90, 85, 95, 80, 90])
result1.display_result()


# 10. ONLINE COURSE MANAGEMENT

class Course:
    """Manage online course details and student enrollment."""

    def __init__(self, course_name: str, instructor: str):
        self.course_name = course_name
        self.instructor = instructor
        self.students = []

    def enroll_student(self, student_name: str):
        if student_name in self.students:
            print(student_name, "is already enrolled.")
        else:
            self.students.append(student_name)
            print(student_name, "enrolled successfully.")

    def remove_student(self, student_name: str):
        if student_name in self.students:
            self.students.remove(student_name)
            print(student_name, "removed successfully.")
        else:
            print("Student not found.")

    def display_course(self):
        print("\n--- ONLINE COURSE DETAILS ---")
        print("Course Name:", self.course_name)
        print("Instructor:", self.instructor)
        print("Total Students:", len(self.students))
        print("Enrolled Students:", self.students)

# Example usage
course1 = Course("Python Programming", "Mr. Kumar")

course1.enroll_student("Chandra")
course1.enroll_student("Rahul")
course1.enroll_student("Priya")
course1.display_course()
course1.remove_student("Rahul")
course1.display_course()



