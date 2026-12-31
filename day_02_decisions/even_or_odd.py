# Day 2 - Even or Odd Checker
# Checks whether a whole number entered by the user is even or odd.

# Ask the user for a whole number (saved as text first).
number_text = input("Enter a whole number: ")

# int() converts the text into a whole number (integer), with no decimals.
number = int(number_text)

# The "%" (modulo) operator gives the remainder after division.
# If dividing by 2 leaves a remainder of 0, the number is even.
if number % 2 == 0:
    # This line is indented (4 spaces), so it only runs when the if condition is True.
    print(f"{number} is even.")
else:
    # The else block runs when the if condition is False (remainder is not 0).
    print(f"{number} is odd.")
