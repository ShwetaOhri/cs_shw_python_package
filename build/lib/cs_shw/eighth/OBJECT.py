# Define a simple Student class, which implicitly inherits from object
class Student:
    def __init__(self, name, student_id, age):
        self.name = name
        self.student_id = student_id
        self.age = age

    def display_info(self):
        return "Student Name: " + self.name + ", ID: " + str(self.student_id) + ", Age: " + str(self.age)

# Create an instance of Student
s = Student("Alice", "S12345", 20)

# Display the details of the Student object using a method
print(s.display_info())  # Output: Student Name: Alice, ID: S12345, Age: 20

# Display the default attributes and methods inherited from object
print("\nList of methods and attributes in Student (inherited from object):")
print(dir(s))  # This will list all methods and attributes, including inherited ones

# Check if Student is a subclass of object
print("\nIs Student a subclass of object?")
print(issubclass(Student, object))  # This should return True since all classes inherit from object

# Display detailed information about the object class
print("\nHelp on the object class, which is the base of all classes:")
help(object)
