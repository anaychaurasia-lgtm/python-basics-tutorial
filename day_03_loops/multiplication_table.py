# Day 3 - Multiplication Table
# Prints the multiplication table from 1 to 10 for a number chosen by the user.

# Ask the user for a whole number and convert it using int().
number = int(input("Enter a number to see its multiplication table: "))

# range(1, 11) produces the numbers 1, 2, 3, ..., 10 (the end value 11 is NOT included).
# The for loop repeats the indented lines once for each value of i.
for i in range(1, 11):
    # Multiply the user's number by the current value of i.
    result = number * i
    # Print one row of the multiplication table.
    print(f"{number} x {i} = {result}")
