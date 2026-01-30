FILE_NAME = "tasks.txt"

def add_task():
    task = input("Enter a new task: ")
    with open(FILE_NAME, "a") as file:
        file.write(task + " | Pending\n")
    print("Task added successfully!\n")

def view_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            tasks = file.readlines()
            if not tasks:
                print("No tasks found.\n")
                return
            print("\nYour Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task.strip()}")
            print()
    except FileNotFoundError:
        print("No tasks file found.\n")

def mark_completed():
    try:
        with open(FILE_NAME, "r") as file:
            tasks = file.readlines()

        if not tasks:
            print("No tasks to update.\n")
            return

        view_tasks()
        task_no = int(input("Enter task number to mark as completed: "))

        if 1 <= task_no <= len(tasks):
            task_text = tasks[task_no - 1].split("|")[0]
            tasks[task_no - 1] = task_text + "| Completed\n"

            with open(FILE_NAME, "w") as file:
                file.writelines(tasks)

            print("Task marked as completed!\n")
        else:
            print("Invalid task number.\n")

    except FileNotFoundError:
        print("No tasks file found.\n")
    except ValueError:
        print("Please enter a valid number.\n")

while True:
    print("---- To-Do List Manager ----")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        mark_completed()
    elif choice == "4":
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.\n")
