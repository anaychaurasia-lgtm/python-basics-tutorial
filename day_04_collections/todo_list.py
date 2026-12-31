# Day 4 - Simple To-Do List
# Lets you add tasks to a list and view them numbered.

# Create an empty list using square brackets []. A list holds items in order.
tasks = []

# Loop forever until the user chooses to quit.
while True:
    # Show the menu options.
    print("\n1. Add a task")
    print("2. View tasks")
    print("3. Quit")

    # Ask the user which option they want.
    choice = input("Choose an option (1-3): ")

    if choice == "1":
        # Ask for the task description as text.
        task = input("Enter the task: ")
        # .append() adds the new item to the end of the tasks list.
        tasks.append(task)
        print("Task added!")

    elif choice == "2":
        # len(tasks) returns how many items are in the list.
        if len(tasks) == 0:
            print("Your to-do list is empty.")
        else:
            print("\nYour Tasks:")
            # enumerate(tasks, start=1) gives both the item number (starting at 1) and the task text.
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

    elif choice == "3":
        # Say goodbye and exit the while loop.
        print("Goodbye!")
        break

    else:
        # Handle any input other than "1", "2", or "3".
        print("Please enter 1, 2, or 3.")
