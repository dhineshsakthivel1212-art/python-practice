# 12 - Exception Handling
try:
    first_number = int(input("Enter first number: "))
    second_number = int(input("Enter second number: "))
    result = first_number / second_number
except ValueError:
    print("Please enter valid whole numbers.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print("Result:", result)
finally:
    print("Program finished.")
