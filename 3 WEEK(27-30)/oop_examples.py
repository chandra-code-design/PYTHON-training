
# My practice file for the main OOP concepts in Python.
#
# Topics:
#   1. Encapsulation
#   2. Inheritance (single, multiple, multilevel, hierarchical)
#   3. Polymorphism and method overriding
#   4. Method overloading using default arguments
#   5. Composition and aggregation
#
# Run it with:  python oop_examples.py



# 1. ENCAPSULATION
#-----------------------------------------------------------------------------------

# Idea: keep the data private inside the class and let other code
# use it only through methods.
# Real life: an ATM. You press buttons, but you can't open the
# machine and touch the cash yourself.

class BankAccount:
    def __init__(self, owner, balance):       # runs when we create an account
        self.owner = owner                    # public: anyone can read this
        self._account_type = "Savings"        # protected: one underscore means "please don't touch"
        self.__balance = balance              # private: two underscores hide it from outside

    def deposit(self, amount):
        if amount <= 0:                       # money added must be positive
            print("Deposit failed: amount must be more than 0")
        else:
            self.__balance = self.__balance + amount     # only this method adds money
            print("Deposited", amount)

    def withdraw(self, amount):
        if amount <= 0:                       # money taken out must be positive
            print("Withdraw failed: amount must be more than 0")
        elif amount > self.__balance:         # can't take more than we have
            print("Withdraw failed: not enough balance")
        else:
            self.__balance = self.__balance - amount     # only this method removes money
            print("Withdrew", amount)

    def get_balance(self):                    # the safe way to read the private balance
        return self.__balance


# ------------------------------------------------------------
# 2. INHERITANCE
# ------------------------------------------------------------

# Idea: a child class gets everything from its parent class,
# so we don't write the same code again.
# Easy way to remember: inheritance means "IS A" (a Dog IS an Animal).

# 2A. Single inheritance: one parent -> one child

class Employee:                               # parent class
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print("Employee name:", self.name)


class Developer(Employee):                    # child class: gets name and show_name() from Employee
    def __init__(self, name, language):
        super().__init__(name)                # super() calls the parent's __init__ to set the name
        self.language = language              # extra data that only a Developer has

    def write_code(self):
        print(self.name, "is writing code in", self.language)


# 2B. Multiple inheritance: two parents -> one child

class Camera:                                 # parent 1
    def take_photo(self):
        print("Photo taken")


class Phone:                                  # parent 2
    def make_call(self):
        print("Calling...")


class Smartphone(Camera, Phone):              # child gets abilities from BOTH parents
    pass                                      # nothing extra to add


# 2C. Multilevel inheritance: a chain  LivingBeing -> Animal -> Dog

class LivingBeing:                            # grandparent
    def breathe(self):
        print("Breathing")


class Animal(LivingBeing):                    # parent: gets breathe()
    def eat(self):
        print("Eating food")


class Dog(Animal):                            # child: gets breathe() and eat()
    def bark(self):
        print("Woof woof!")


# 2D. Hierarchical inheritance: one parent -> many children

class Vehicle:                                     # one parent
    def start(self):
        print("Vehicle started")


class Car(Vehicle):                           # child 1
    def drive(self):
        print("Car is driving")


class Bike(Vehicle):                          # child 2
    def ride(self):
        print("Bike is being ridden")


# ------------------------------------------------------------
# 3. POLYMORPHISM AND METHOD OVERRIDING
# ------------------------------------------------------------
# Polymorphism means "many forms": the same method name works
# in different ways for different objects.

# 3A. Polymorphism: same method name, different classes

class PDFReport:
    def generate(self):
        print("Making a PDF report")


class ExcelReport:
    def generate(self):
        print("Making an Excel report")


def create_report(report):                    # works with ANY object that has generate()
    report.generate()                         # we don't care which type it is


# 3B. Method overriding: the child replaces the parent's method
# Real life: every notification is "sent", but email and SMS send differently.

class Notification:                           # parent
    def send(self):
        print("Sending a normal notification")


class EmailNotification(Notification):        # child
    def send(self):                           # same name as the parent's method = overriding
        print("Sending an email")


class SMSNotification(Notification):          # child
    def send(self):                           # overriding again, with a different message
        print("Sending an SMS")


# ------------------------------------------------------------
# 4. METHOD OVERLOADING USING DEFAULT ARGUMENTS
# ------------------------------------------------------------

# Some languages allow many methods with the same name. Python doesn't
# (the last one would replace the others). So we give the parameters
# default values and one method can handle different cases.

class Calculator:
    def add(self, a, b=0, c=0):               # b and c are optional, their default is 0
        return a + b + c


# ------------------------------------------------------------
# 5. COMPOSITION AND AGGREGATION
# ------------------------------------------------------------
# Both mean "HAS A" (one object contains another object).
#   Composition: the whole creates its own part. The part can't live without it.
#   Aggregation: the part is created outside and handed over. It can live on its own.

# 5A. Composition: a car HAS an engine, and the car creates it

class Engine:
    def start(self):
        print("Engine started")


class PetrolCar:
    def __init__(self):
        self.engine = Engine()                # the car creates its own engine here

    def start_car(self):
        self.engine.start()                   # the car uses its engine
        print("Car is ready to go")


# 5B. Aggregation: a school HAS a teacher, but the teacher exists on their own

class Teacher:
    def __init__(self, name):
        self.name = name


class School:
    def __init__(self, teacher):              # the teacher is passed in from outside
        self.teacher = teacher

    def show_teacher(self):
        print("Teacher at school:", self.teacher.name)


# ------------------------------------------------------------
# DEMO: this part runs everything above, topic by topic
# ------------------------------------------------------------

def main():
    print("--- 1. Encapsulation ---")
    account = BankAccount("Ravi", 5000)       # create an object
    account.deposit(1000)                     # balance becomes 6000
    account.withdraw(500)                     # balance becomes 5500
    account.withdraw(99999)                   # blocked: not enough balance
    account.deposit(-100)                     # blocked: negative amount
    print("Owner:", account.owner)
    print("Balance:", account.get_balance())  # read the private balance safely
    print("Can we see __balance from outside?", hasattr(account, "__balance"))   # False

    print("\n--- 2A. Single inheritance ---")
    dev = Developer("Anil", "Python")
    dev.show_name()                           # came from Employee
    dev.write_code()                          # belongs to Developer

    print("\n--- 2B. Multiple inheritance ---")
    phone = Smartphone()
    phone.take_photo()                        # came from Camera
    phone.make_call()                         # came from Phone

    print("\n--- 2C. Multilevel inheritance ---")
    dog = Dog()
    dog.breathe()                             # came from LivingBeing (grandparent)
    dog.eat()                                 # came from Animal (parent)
    dog.bark()                                # belongs to Dog

    print("\n--- 2D. Hierarchical inheritance ---")
    car = Car()
    bike = Bike()
    car.start()                               # both children use start() from Vehicle
    car.drive()
    bike.start()
    bike.ride()

    print("\n--- 3A. Polymorphism ---")
    create_report(PDFReport())                # same function, different behaviour
    create_report(ExcelReport())

    print("\n--- 3B. Method overriding ---")
    Notification().send()                     # parent version
    EmailNotification().send()                # child version 1
    SMSNotification().send()                  # child version 2

    print("\n--- 4. Overloading with default arguments ---")
    calc = Calculator()
    print("One number   :", calc.add(10))             # 10
    print("Two numbers  :", calc.add(10, 20))         # 30
    print("Three numbers:", calc.add(10, 20, 30))     # 60

    print("\n--- 5A. Composition ---")
    my_car = PetrolCar()
    my_car.start_car()

    print("\n--- 5B. Aggregation ---")
    teacher = Teacher("Priya")                # created on its own, outside the school
    school = School(teacher)                  # handed over to the school
    school.show_teacher()
    del school                                # the school is gone...
    print("Teacher still exists:", teacher.name)      # ...but the teacher is still here


if __name__ == "__main__":                    # runs main() only when we run this file directly
    main()