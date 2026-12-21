class Student:
    college_name = "Paavai Engineering College"  
    def __init__(self, name, department):
        self.name = name                    
        self.department = department        
    def display(self):
        print(self.name, self.department, Student.college_name)
student1 = Student("Dhinesh", "IT")
student2 = Student("Arun", "CSE")
student1.display()
student2.display()
print("Change class variable:")
Student.college_name = "Example Engineering College"
student1.display()
student2.display()
