# todo.py
# Simple To-Do List Application (Console-based)

def load_tasks():
    """Load tasks from file into a list."""
    try:
        with open("tasks.txt", "r") as f:
            tasks = [line.strip() for line in f]
        return tasks
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    """Save the current list of tasks to the file."""
    with open("tasks.txt", "w") as f:
        for task in tasks:
            f.write(task + "\n")


def view_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("\nNo tasks available.\n")
        return

    print("\nYour Tasks:")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")
    print()


def add_task(tasks):
    """Add a new task."""
    task = input("Enter new task: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("Task added successfully!\n")
    else:
        print("Task cannot be empty.\n")


def remove_task(tasks):
    """Remove a task using index."""
    view_tasks(tasks)

    if not tasks:
        return

    try:
        index = int(input("Enter task number to remove: "))
        if 1 <= index <= len(tasks):
            removed = tasks.pop(index - 1)
            save_tasks(tasks)
            print(f"Removed task: {removed}\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Enter a valid number.\n")


def main():
    print("\n===== To-Do List Application =====")

    tasks = load_tasks()

    while True:
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
