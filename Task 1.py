tasks = []

def show_tasks():
    if not tasks:
        print("\nNo tasks found!")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, start=1):
            status = "valid" if task['done'] else "invalid"
            print(f"{i}. [{status}] {task['title']}")

def add_task():
    title = input("Enter the task: ")
    tasks.append({"title": title, "done": False})
    print("Task added successfully!")

def update_task():
    show_tasks()
    try:
        task_no = int(input("\nEnter task number to update: "))
        if 1 <= task_no <= len(tasks):
            new_title = input("Enter new title: ")
            tasks[task_no - 1]['title'] = new_title
            print("Task updated successfully!")
        else:
            print('Invalid task number.')
    except ValueError:
        print("Please enter a valid number.")

def mark_done():
    show_tasks()
    try:
        task_no = int(input("\nEnter task number to mark as done: "))
        if 1 <= task_no <= len(tasks):
            tasks[task_no - 1]['done'] = True
            print("Task marked as done!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_task():
    show_tasks()
    try:
        task_no = int(input("\nEnter task number to delete: "))
        if 1 <= task_no <= len(tasks):
            removed = tasks.pop(task_no - 1)
            print(f"Task '{removed['title']}' deleted!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    while True:
        print("\n=== To-Do LIST MENU ===")
        print("1. View tasks")
        print("2. Add task")
        print("3. Update task")
        print("4. Mark task as done")
        print("5. Delete task")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            show_tasks()
        elif choice == '2':
            add_task()
        elif choice == '3':
            update_task()
        elif choice == '4':
            mark_done()
        elif choice == '5':
            delete_task()
        elif choice == '6':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

