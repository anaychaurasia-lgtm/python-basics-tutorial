# Day 2 - Grade Calculator
# Converts a numeric score (0 to 100) into a letter grade.

# Read the score from the user and convert it to a decimal number.
score = float(input("Enter your score (0-100): "))

# Python checks these conditions from top to bottom and runs the FIRST one that is True.
if score >= 90:
    # Runs if score is 90 or higher.
    grade = "A"
elif score >= 80:
    # "elif" means "else if". Runs only if score was less than 90 AND at least 80.
    grade = "B"
elif score >= 70:
    # Runs if score is between 70 and 79.99...
    grade = "C"
elif score >= 60:
    # Runs if score is between 60 and 69.99...
    grade = "D"
else:
    # Runs if none of the conditions above were True (score below 60).
    grade = "F"

# Print the final letter grade using an f-string.
print(f"With a score of {score}, your grade is: {grade}")
