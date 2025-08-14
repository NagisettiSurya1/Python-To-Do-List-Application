

todo_list = []

def show_menu():
    print("\n---- To-Do List ----")
    print("1. View tasks")
    print("2. Add task")
    print("3. Remove task")
    print("4. Mark task as done")
    print("5. Exit")

def view_tasks():
    if not todo_list:
        print("No tasks yet!")
    else:
        for i, (task, done) in enumerate(todo_list, start=1):
            status = "✅" if done else "❌"
            print(f"{i}. {task} - {status}")

def add_task():
    task = input("Enter a new task: ")
    todo_list.append((task, False))
    print("Task added!")

def remove_task():
    view_tasks()
    try:
        task_num = int(input("Enter task number to remove: ")) - 1
        if 0 <= task_num < len(todo_list):
            todo_list.pop(task_num)
            print("Task removed!")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number.")

def mark_done():
    view_tasks()
    try:
        task_num = int(input("Enter task number to mark as done: ")) - 1
        if 0 <= task_num < len(todo_list):
            task, _ = todo_list[task_num]
            todo_list[task_num] = (task, True)
            print("Task marked as done!")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number.")

while True:
    show_menu()
    choice = input("Enter choice: ")

    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        mark_done()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Please select again.")
