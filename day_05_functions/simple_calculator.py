# Day 5 - Simple Calculator Using Functions
# Demonstrates how to group reusable logic into functions with def and return.

# Define a function named "add" that accepts two inputs (parameters): a and b.
def add(a, b):
    # "return" sends the result back to whoever called this function.
    return a + b

# Define a function for subtraction.
def subtract(a, b):
    return a - b

# Define a function for multiplication.
def multiply(a, b):
    return a * b

# Define a function for division, handling the special case of dividing by zero.
def divide(a, b):
    if b == 0:
        # Returning a message avoids crashing with a ZeroDivisionError.
        return "Cannot divide by zero!"
    return a / b

# Ask the user for two numbers.
first = float(input("Enter the first number: "))
second = float(input("Enter the second number: "))

# Ask which operation to perform.
operation = input("Choose operation (+, -, *, /): ")

# Call the matching function based on the user's choice and print the returned result.
if operation == "+":
    print("Result:", add(first, second))
elif operation == "-":
    print("Result:", subtract(first, second))
elif operation == "*":
    print("Result:", multiply(first, second))
elif operation == "/":
    print("Result:", divide(first, second))
else:
    print("Unknown operation. Please choose +, -, *, or /.")
