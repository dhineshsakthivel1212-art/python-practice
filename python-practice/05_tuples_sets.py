# 05 - Tuples and Sets
colors = ("red", "green", "blue")
print("Tuple:", colors)
print("First color:", colors[0])

numbers = {1, 2, 2, 3, 4}
print("Set (duplicates removed):", numbers)

numbers.add(5)
numbers.discard(2)
print("Updated set:", numbers)

other_numbers = {3, 4, 5, 6}
print("Union:", numbers | other_numbers)
print("Intersection:", numbers & other_numbers)
