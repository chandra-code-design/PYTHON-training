# Python OOP Basics: Simple Notes

**OOP** means writing code using **objects**. An object holds **data** (what it has) and **actions** (what it does).

Example: a phone has a brand and a battery (data). It can call and charge (actions).

---

## 1. Class and Object

- **Class** = the blueprint (like a house plan).
- **Object** = the real thing made from it (like a house).
- One class can make many objects.

```
Class: Car  ──►  car1 (Toyota)
                 car2 (Honda)
                 car3 (BMW)
```

```python
class Car:
    def drive(self):
        print("Car is driving")

car1 = Car()     # object 1
car2 = Car()     # object 2
car1.drive()     # Car is driving
```

| Class | Object |
|---|---|
| Blueprint | Real thing |
| Written once | Made many times |

---

## 2. Constructor (`__init__`)

- It runs **automatically** when you create an object.
- It sets the starting data.
- Example: when a student joins a school, you note their name and age straight away.

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Asha", 20)
print(s1.name, s1.age)    # Asha 20
```

---

## 3. `self` and `cls`

- `self` = **this object**.
- `cls` = **this class**.
- Python passes both automatically. You don't type them when calling.

```python
class Student:
    def __init__(self, name):
        self.name = name

    def hello(self):
        print("Hi, I am", self.name)

Student("Asha").hello()   # Hi, I am Asha
Student("Ravi").hello()   # Hi, I am Ravi
```

| `self` | `cls` |
|---|---|
| The object | The class |
| Used in normal methods | Used in class methods |

---

## 4. Instance Variable vs Class Variable

- **Instance variable** = each object has its own copy (name, age).
- **Class variable** = all objects share one copy (company name).

```python
class Employee:
    company = "TechCorp"        # class variable (shared)

    def __init__(self, name):
        self.name = name        # instance variable (own copy)

e1 = Employee("Asha")
e2 = Employee("Ravi")

print(e1.name, e2.name)         # Asha Ravi      (different)
print(e1.company, e2.company)   # TechCorp TechCorp (same)
```

| Instance variable | Class variable |
|---|---|
| Different for each object | Same for all objects |
| Written inside `__init__` with `self.` | Written in the class body |
| Example: name | Example: company |

---

## 5. Instance, Class and Static Methods

| Type | Uses | Decorator | Use it for |
|---|---|---|---|
| Instance method | `self` | none | work on one object's data |
| Class method | `cls` | `@classmethod` | work on shared class data |
| Static method | nothing | `@staticmethod` | a helper function |

```python
class Student:
    school = "ABC School"

    def __init__(self, name):
        self.name = name

    def show(self):                      # instance method
        print(self.name, "-", self.school)

    @classmethod
    def change_school(cls, new_name):    # class method
        cls.school = new_name

    @staticmethod
    def is_adult(age):                   # static method
        return age >= 18

s = Student("Asha")
s.show()                      # Asha - ABC School
Student.change_school("XYZ")
s.show()                      # Asha - XYZ
print(Student.is_adult(20))   # True
```

---

## 6. Object Lifecycle

An object has 3 stages: **created → used → destroyed**.

```
__init__  ──►  use the object  ──►  __del__ (when nothing uses it)
```

Example: a movie ticket is issued, used, then thrown away.

```python
class Ticket:
    def __init__(self):
        print("Ticket created")

    def __del__(self):
        print("Ticket destroyed")

t = Ticket()    # Ticket created
del t           # Ticket destroyed
```

---

## Cheat Sheet

| Term | Meaning |
|---|---|
| Class | Blueprint |
| Object | Thing made from the blueprint |
| `__init__` | Runs when the object is created |
| `self` | This object |
| `cls` | This class |
| Instance variable | Each object has its own |
| Class variable | Shared by all objects |
| Instance method | Uses `self` |
| Class method | Uses `cls` |
| Static method | Uses neither |
| `__del__` | Runs when the object is destroyed |