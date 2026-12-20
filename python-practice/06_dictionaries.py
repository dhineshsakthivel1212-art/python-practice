# 06 - Dictionaries
student = {
    "name": "Dhinesh",
    "age": 21,
    "department": "IT"
}

print("Student:", student)
print("Name:", student["name"])

student["city"] = "Cuddalore"
student["age"] = 22

for key, value in student.items():
    print(key, ":", value)
