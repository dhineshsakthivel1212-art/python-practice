# 07 - Conditional Statements
mark = 78

if mark >= 90:
    grade = "A"
elif mark >= 75:
    grade = "B"
elif mark >= 50:
    grade = "C"
else:
    grade = "Fail"

print("Mark:", mark)
print("Grade:", grade)

# Example: even or odd
number = 12
if number % 2 == 0:
    print(number, "is even")
else:
    print(number, "is odd")
