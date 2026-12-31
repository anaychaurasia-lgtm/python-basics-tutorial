# Day 3 - Number Guessing Game
# The computer picks a random number from 1 to 20 and you try to guess it.

# "import" loads Python's built-in random module so we can generate random numbers.
import random

# random.randint(1, 20) picks a random whole number between 1 and 20 (both included).
secret_number = random.randint(1, 20)

# Keep track of how many guesses the player has made.
attempts = 0

print("I'm thinking of a number between 1 and 20. Try to guess it!")

# "while True:" creates a loop that keeps repeating until we hit a "break" statement.
while True:
    # Read the player's guess and convert it to a whole number.
    guess = int(input("Your guess: "))

    # Add 1 to the attempt counter (same as: attempts = attempts + 1).
    attempts += 1

    # Compare the guess to the secret number and give a hint.
    if guess < secret_number:
        print("Too low! Try a bigger number.")
    elif guess > secret_number:
        print("Too high! Try a smaller number.")
    else:
        # The guess matched! Print a win message and exit the loop with break.
        print(f"Correct! You guessed {secret_number} in {attempts} tries.")
        break
