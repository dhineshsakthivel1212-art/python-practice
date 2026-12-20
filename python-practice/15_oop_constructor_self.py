# 15 - OOP: Constructor and self
class Student:
    def __init__(self, name, department):
        self.name = name
        self.department = department

    def display(self):
        print("Name:", self.name)
        print("Department:", self.department)

student1 = Student("Dhinesh", "IT")
student1.display()
