"""
Project 2: Simple Calculator

Practise input, numbers, conditionals, and arithmetic.
"""

first_number = float(input("Enter the first number: "))
operator = input("Choose an operation (+, -, *, /): ")
second_number = float(input("Enter the second number: "))

if operator == "+":
    result = first_number + second_number
elif operator == "-":
    result = first_number - second_number
elif operator == "*":
    result = first_number * second_number
elif operator == "/":
    if second_number == 0:
        result = None
        print("You cannot divide by zero.")
    else:
        result = first_number / second_number
else:
    result = None
    print("That operation is not supported.")

if result is not None:
    print(f"Result: {result}")
