# This script asks the user for two numbers, adds them together, and shows the result.

# input() displays the message inside the quotes, pauses the program, and waits for you to type something and press Enter.
# Whatever you type is always returned as text (a "string"), even if you type digits like 5.
# The "=" sign stores that text in a variable named first_text so we can use it on the next line.
first_text = input("Enter the first number: ")

# float() converts the text stored in first_text into a number that supports decimals (a "floating-point number").
# Using float() instead of int() lets the script handle both whole numbers (like 4) and decimals (like 4.5).
# The converted number is then stored in a new variable named first_number.
first_number = float(first_text)

# Repeat the input step for the second number, saving what the user types as text in second_text.
second_text = input("Enter the second number: ")

# Convert second_text into a number using float() and store it in second_number.
second_number = float(second_text)

# The "+" operator adds the two numbers together because both variables now hold numeric (float) values.
# (If they were still strings, "+" would glue them together instead — e.g., "2" + "3" would become "23".)
# Store the calculated sum in a new variable named total.
total = first_number + second_number

# print() shows text on the screen.
# The "f" right before the opening quote creates an "f-string", which lets you insert variables inside {curly braces}.
# Python replaces {first_number}, {second_number}, and {total} with their actual values before printing.
print(f"The sum of {first_number} and {second_number} is {total}")
