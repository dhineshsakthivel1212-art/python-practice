# 04 - Lists
fruits = ["apple", "banana", "mango"]
print("Original:", fruits)

fruits.append("orange")
fruits.insert(1, "grapes")
print("After adding:", fruits)

fruits.remove("banana")
print("After removing banana:", fruits)

print("First item:", fruits[0])
print("List length:", len(fruits))

for fruit in fruits:
    print(fruit)
