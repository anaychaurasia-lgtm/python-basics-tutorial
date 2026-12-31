# Day 7 - Contact Book Mini-Project
# Combines dictionaries, loops, conditionals, and functions in one complete app.

# Function to add a new contact to the contacts dictionary.
def add_contact(contacts):
    name = input("Enter contact name: ")
    phone = input("Enter phone number: ")
    # Store the phone number using the contact's name as the key.
    contacts[name] = phone
    print(f"Saved {name}!")

# Function to search for a contact by name.
def find_contact(contacts):
    name = input("Enter name to search: ")
    # Check if the name exists as a key in the dictionary.
    if name in contacts:
        print(f"{name}'s phone number is: {contacts[name]}")
    else:
        print(f"No contact found for '{name}'.")

# Function to display every contact currently saved.
def list_contacts(contacts):
    if len(contacts) == 0:
        print("Your contact book is empty.")
        return
    print("\n--- All Contacts ---")
    # Loop over every (name, phone) pair in the dictionary.
    for name, phone in contacts.items():
        print(f"{name}: {phone}")

# Main function that runs the menu loop.
def main():
    # Start with an empty dictionary to hold contacts.
    contacts = {}

    while True:
        print("\n=== Contact Book ===")
        print("1. Add contact")
        print("2. Find contact")
        print("3. List all contacts")
        print("4. Quit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            find_contact(contacts)
        elif choice == "3":
            list_contacts(contacts)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

# This standard Python check ensures main() runs only when you execute this file directly.
if __name__ == "__main__":
    main()
