tasks = []

def add_task(task_name):
    tasks.append(task_name)
    print(f'Task "{task_name}" added.')

def view_tasks():
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")

def remove_task(task_index):
    removed_task = tasks.pop(task_index - 1)
    print(f'Task "{removed_task}" removed.')

while True:
    print("\n1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Quit")
    choice = input("Choose an option: ")

    if choice == "1":
        task_name = input("Enter the task name: ")
        add_task(task_name)

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        view_tasks()
        remove_task(int(input("Enter the task number to remove: ")))

    elif choice == "4":
        break
    else:
        print("Not a valid option, try again.")

