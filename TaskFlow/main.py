from src.tasks import add_task, view_tasks

tasks = []

while True:
    print("\n===== TASKFLOW =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        add_task(tasks, task)

    elif choice == "2":
        view_tasks(tasks)

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")