
# __str__() method is used to return a user-friendly string
# representation of an object when you print it.
               
class Student:   # Define the Student class

    def __init__(self, name):   # Initialize the student's name
        self.name = name
                 
    def __str__(self):  # Define how the student object should be displayed
        return "Student name: " + self.name

                           
student1 = Student("Chandra")  # Create a student object

          
print(student1)  # Print the student object
print("\nTHE TOPIC IS __repr__() method")

# __repr__() method is used to return a developer-friendly string
#  representation of an object, mainly for debugging. It is called
#  when you use the repr() function.

class Student:

    def __init__(self, name):
        self.name = name
             
    def __str__(self):   # Define how the student object should be displayed
        return "Student name: " + self.name

student1 = Student("Chandra") # Print the student objects
student2 = Student("Rahul")
student3 = Student("Priya")

print(student1)  # Print the student objects
print(student2)
print(student3)
print("\nTHE TOPIC IS __len__() method")


# __len__() method is used to return the length or size of an object.
# It is called automatically when you use the len() function.
        
class Book:  # Define the Book class 
                                  
    def __init__(self, title, pages):   # Initialize the book title and number of pages
        self.title = title
        self.pages = pages
                     
    def __len__(self):     # Define the length of the book
        return self.pages
                                
book1 = Book("Python Basics", 250) # Create a book object
                              
print("Book title:", book1.title)  # Display the book title
                                   
print("Number of pages:", len(book1))  # Display the number of pages using len()
print("\nTHE TOPIC IS __eq__() method")


  
# __eq__() method is used to compare two objects for equality.
# It is called automatically when you use the == operator.


class Student:    # Define the Student class

    def __init__(self, name, marks):    # Initialize the student's name and marks
        self.name = name
        self.marks = marks
    
    def __eq__(self, other):     # Define how two student objects are compared for equality
        return self.marks == other.marks

student1 = Student("Chandra", 85)    # Create student objects
student2 = Student("Rahul", 85)
student3 = Student("Priya", 92)

print("Chandra == Rahul:", student1 == student2)  # Compare student objects using the == operator
print("Chandra == Priya:", student1 == student3)
print("\nTHE TOPIC IS __lt__() method")



# __lt__() method compares two objects using the less than (<) operator.

class Marks:    # Define the Marks class
    
    def __init__(self, name, marks):   # Initialize the student's name and marks
        self.name = name
        self.marks = marks

    def __lt__(self, other):  # Compare two students based on their marks
        return self.marks < other.marks

student1 = Marks("Chandra", 85)  # Create student objects
student2 = Marks("Rahul", 90)

print("Is Chandra's score less than Rahul's?", student1 < student2)  # Compare the students using the less than operator
print("\nTHE TOPIC IS __gt__() method")

print("\nTHE TOPIC IS __gt__() method")

# __gt__() compares two objects using the greater than (>) operator.

class Marks:  # Define the Marks class

    def __init__(self, name, marks):  # Initialize the student's name and marks
        self.name = name
        self.marks = marks

    def __gt__(self, other):  # Compare two students based on their marks
        return self.marks > other.marks

student1 = Marks("Chandra", 85)  # Create student objects
student2 = Marks("Rahul", 90)

print("Is Chandra's score greater than Rahul's?", student1 > student2)  # Compare the students using the greater than operator
print("\nTHE TOPIC IS __add__() method")


# __add__() defines how two objects are added using the + operator.

class Money:  # Define the Money class

    def __init__(self, amount):  # Initialize the amount
        self.amount = amount

    def __add__(self, other):  # Add the amounts of two Money objects
        return Money(self.amount + other.amount)

money1 = Money(100)  # Create Money objects
money2 = Money(200)

total = money1 + money2  # Add the two objects using the + operator

print("Total amount:", total.amount)  # Display the total amount
print("\nTHE TOPIC IS __sub__() method")


# __sub__() defines how two objects are subtracted using the - operator.

class Money:  # Define the Money class

    def __init__(self, amount):  # Initialize the amount
        self.amount = amount

    def __sub__(self, other):  # Subtract the amount of one Money object from another
        return Money(self.amount - other.amount)

money1 = Money(500)  # Create Money objects
money2 = Money(200)

remaining = money1 - money2  # Subtract the objects using the - operator

print("Remaining amount:", remaining.amount)  # Display the remaining amount
