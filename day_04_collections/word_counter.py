# Day 4 - Word Counter
# Counts how many times each word appears in a sentence.

# Ask the user for a sentence.
sentence = input("Enter a sentence: ")

# .lower() converts all letters to lowercase so "Apple" and "apple" count as the same word.
# .split() breaks the sentence into a list of words wherever there is a space.
words = sentence.lower().split()

# Create an empty dictionary using curly braces {}.
# A dictionary stores key -> value pairs. Here: word -> count.
counts = {}

# Loop through every word in the list.
for word in words:
    # Check if this word is already a key in the dictionary.
    if word in counts:
        # If it is, increase its count by 1.
        counts[word] += 1
    else:
        # If it's the first time we see this word, start its count at 1.
        counts[word] = 1

print("\nWord counts:")
# .items() lets us loop over both the key (word) and value (count) at the same time.
for word, count in counts.items():
    print(f"{word}: {count}")
