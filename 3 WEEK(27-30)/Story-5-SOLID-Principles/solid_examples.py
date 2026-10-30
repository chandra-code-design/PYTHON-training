
# Story 5: SOLID Principles
# Demonstrating all five SOLID principles with Python examples


# ==================================================
# 1. SINGLE RESPONSIBILITY PRINCIPLE (SRP)
# ==================================================
# A class should have only one main responsibility.


class Student:
    """Store student information."""

    def __init__(self, name: str, marks: int):
        self.name = name
        self.marks = marks


class StudentReport:
    """Display student information and marks."""

    def display_report(self, student: Student) -> None:
        print("\n--- STUDENT REPORT ---")
        print("Student Name:", student.name)
        print("Marks:", student.marks)


# ==================================================
# 2. OPEN/CLOSED PRINCIPLE (OCP)
# ==================================================
# Classes should be open for extension but closed for modification.


class Discount:
    """Base class for different discount types."""

    def calculate(self, amount: float) -> float:
        return 0.0


class FestivalDiscount(Discount):
    """Calculate a 10% festival discount."""

    def calculate(self, amount: float) -> float:
        return amount * 0.10


class StudentDiscount(Discount):
    """Calculate a 20% student discount."""

    def calculate(self, amount: float) -> float:
        return amount * 0.20


def show_discount(discount: Discount, amount: float) -> None:
    """Display the calculated discount."""

    print("Discount amount:", discount.calculate(amount))


# ==================================================
# 3. LISKOV SUBSTITUTION PRINCIPLE (LSP)
# ==================================================
# Child classes should be usable wherever their parent class is expected.


class Bird:
    """Base class representing a bird."""

    def eat(self) -> None:
        print("Bird is eating.")


class FlyingBird(Bird):
    """Represent birds that can fly."""

    def fly(self) -> None:
        print("Bird is flying.")


class Sparrow(FlyingBird):
    """Represent a sparrow."""

    def fly(self) -> None:
        print("Sparrow is flying.")


class Penguin(Bird):
    """Represent a penguin that cannot fly."""

    def swim(self) -> None:
        print("Penguin is swimming.")


def make_bird_eat(bird: Bird) -> None:
    """Accept any bird and make it eat."""

    bird.eat()


# ==================================================
# 4. INTERFACE SEGREGATION PRINCIPLE (ISP)
# ==================================================
# A class should not be forced to implement methods it does not need.


class Printer:
    """Provide basic printing functionality."""

    def print_document(self) -> None:
        print("Printing document.")


class Scanner:
    """Provide scanning functionality."""

    def scan_document(self) -> None:
        print("Scanning document.")


class MultiFunctionPrinter(Printer, Scanner):
    """A printer that can both print and scan."""

    pass


class SimplePrinter(Printer):
    """A printer that only prints."""

    pass


# ==================================================
# 5. DEPENDENCY INVERSION PRINCIPLE (DIP)
# ==================================================
# High-level classes should depend on abstractions,
# not directly on low-level classes.


class MessageService:
    """Define the message service interface."""

    def send_message(self, message: str) -> None:
        raise NotImplementedError


class EmailService(MessageService):
    """Send messages through email."""

    def send_message(self, message: str) -> None:
        print("Email sent:", message)


class SMSService(MessageService):
    """Send messages through SMS."""

    def send_message(self, message: str) -> None:
        print("SMS sent:", message)


class Notification:
    """Send notifications using an injected message service."""

    def __init__(self, service: MessageService):
        self.service = service

    def send(self, message: str) -> None:
        self.service.send_message(message)


# ==================================================
# MAIN PROGRAM - TEST ALL FIVE PRINCIPLES
# ==================================================

if __name__ == "__main__":

    # 1. SRP Example
    student = Student("Chandra", 90)
    report = StudentReport()
    report.display_report(student)

    # 2. OCP Example
    print("\n--- OPEN/CLOSED PRINCIPLE ---")

    festival = FestivalDiscount()
    student_discount = StudentDiscount()

    show_discount(festival, 1000)
    show_discount(student_discount, 1000)

    # 3. LSP Example
    print("\n--- LISKOV SUBSTITUTION PRINCIPLE ---")

    sparrow = Sparrow()
    penguin = Penguin()

    make_bird_eat(sparrow)
    make_bird_eat(penguin)

    sparrow.fly()
    penguin.swim()

    # 4. ISP Example
    print("\n--- INTERFACE SEGREGATION PRINCIPLE ---")

    simple_printer = SimplePrinter()
    multi_printer = MultiFunctionPrinter()

    simple_printer.print_document()

    multi_printer.print_document()
    multi_printer.scan_document()

    # 5. DIP Example
    print("\n--- DEPENDENCY INVERSION PRINCIPLE ---")

    email_notification = Notification(EmailService())
    sms_notification = Notification(SMSService())

    email_notification.send("Welcome to the Library!")
    sms_notification.send("Your book is due tomorrow!")
