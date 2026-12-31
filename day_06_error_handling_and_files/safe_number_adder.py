# Day 6 - Safe Number Adder (Error Handling)
# Upgrades Day 1's add_numbers.py so it won't crash if you type letters instead of numbers.

# Define a helper function that keeps asking until the user enters a valid number.
def get_number(prompt):
    # Keep looping until a valid number is returned.
    while True:
        # "try" runs code that might raise an error.
        try:
            # Try to convert the user's input into a float.
            return float(input(prompt))
        # "except ValueError" runs ONLY if float() fails (e.g., user typed "hello").
        except ValueError:
            print("That doesn't look like a number. Please try again.")

# Use our safe function to read both numbers.
first_number = get_number("Enter the first number: ")
second_number = get_number("Enter the second number: ")

# Add the two validated numbers together.
total = first_number + second_number

# Display the result.
print(f"The sum of {first_number} and {second_number} is {total}")
