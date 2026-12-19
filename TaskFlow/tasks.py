def add_task(tasks, task):
    tasks.append({
        "title": task,
        "completed": False
    })
    print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index}. {task['title']} - {status}")


def complete_task(tasks, task_number):
    if 0 <= task_number < len(tasks):
        tasks[task_number]["completed"] = True
        print("Task completed successfully!")
    else:
        print("Invalid task number.")