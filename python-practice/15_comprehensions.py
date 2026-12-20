# 10 - List, Set, and Dictionary Comprehensions
squares = [number ** 2 for number in range(1, 6)]
print("Squares:", squares)

even_numbers = [number for number in range(1, 11) if number % 2 == 0]
print("Even numbers:", even_numbers)

unique_lengths = {len(word) for word in ["cat", "dog", "apple", "mango"]}
print("Unique word lengths:", unique_lengths)

number_map = {number: number ** 2 for number in range(1, 5)}
print("Number map:", number_map)
