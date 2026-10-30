# Story 5 – SOLID Principles

## 1. Introduction
This project demonstrates the five SOLID principles using simple Python examples. These principles help us write clean, reusable, and maintainable code.

## 2. Project Objectives
- Understand all five SOLID principles.
- Practice object-oriented programming in Python.
- Learn how to organize classes and responsibilities.
- Improve code reusability and maintainability.

## 3. SOLID Principles

### 1. Single Responsibility Principle (SRP)
A class should have only one main responsibility.

**Example:** The `Student` class stores student information, while the `StudentReport` class displays the report.

### 2. Open/Closed Principle (OCP)
A class should be open for extension but closed for modification.

**Example:** Different discount classes can provide different discount calculations without changing the original discount structure.

### 3. Liskov Substitution Principle (LSP)
A child class should be usable wherever its parent class is expected without causing errors.

**Example:** Sparrow and Penguin share common bird behaviour, while each has its own movement behaviour.

### 4. Interface Segregation Principle (ISP)
A class should not be forced to implement methods it does not need.

**Example:** A printer only prints documents, while a scanner can scan documents.

### 5. Dependency Inversion Principle (DIP)
High-level classes should depend on abstractions rather than specific implementations.

**Example:** A notification service can use different notification methods, such as email or SMS.

## 4. Technologies Used
- Python
- Object-Oriented Programming
- Classes and Inheritance
- Type Hints
- Docstrings

## 5. Project Structure

```text
Story-5-SOLID-Principles/
│
├── solid_examples.py
└── README.md
```

## 6. How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

```bash
python solid_examples.py
```

## 7. Testing
The program was executed successfully. All five SOLID principle examples displayed their expected output.

## 8. Conclusion
This project helped me understand the five SOLID principles and how they can be applied in Python. I learned how to organize classes, separate responsibilities, and write more maintainable code.