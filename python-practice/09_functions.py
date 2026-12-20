# 09 - Functions
def greet(name):
    return "Hello, " + name

def add(a, b):
    return a + b

def introduce(name, city="Cuddalore"):
    print(f"My name is {name}. I am from {city}.")

print(greet("Dhinesh"))
print("Sum:", add(10, 20))
introduce("Dhinesh")
introduce("Arun", "Chennai")
