# Day 6 - Notes Saver (Reading and Writing Files)
# Saves a short note to notes.txt and reads all saved notes back.

# Store the filename in a variable so we don't repeat it.
filename = "notes.txt"

# Ask the user for a note to save.
note = input("Write a note to save: ")

# "with open(..., 'a')" opens the file in append mode ('a'), which adds to the end without erasing old notes.
# The "with" block automatically closes the file when it finishes, even if an error occurs.
with open(filename, "a") as file:
    # Write the note followed by "\n" (a newline character) so the next note starts on a new line.
    file.write(note + "\n")

print("\nNote saved! Here are all your notes so far:")

# Open the same file in read mode ('r') to view its contents.
with open(filename, "r") as file:
    # .read() loads the entire file as a single string.
    content = file.read()
    print(content)
