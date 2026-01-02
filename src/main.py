# src/main.py

tasks = []
task_id_counter = 1

def add_task():
    global task_id_counter
    title = input("Enter task title: ")
    task = {"id": task_id_counter, "title": title, "completed": False}
    tasks.append(task)
    print(f"Task added with ID {task_id_counter}")
    task_id_counter += 1

def view_tasks():
    if not tasks:
        print("No tasks found.")
        return
    print("\n===== TASK LIST =====")
    for task in tasks:
        status = "✔" if task["completed"] else "✗"
        print(f"ID: {task['id']} | {task['title']} | Completed: {status}")
    print("====================\n")

def update_task():
    try:
        tid = int(input("Enter task ID to update: "))
        for task in tasks:
            if task["id"] == tid:
                new_title = input("Enter new task title: ")
                task["title"] = new_title
                print("Task updated successfully.")
                return
        print("Task ID not found.")
    except ValueError:
        print("Invalid input. Enter a number.")

def delete_task():
    try:
        tid = int(input("Enter task ID to delete: "))
        for task in tasks:
            if task["id"] == tid:
                tasks.remove(task)
                print("Task deleted successfully.")
                return
        print("Task ID not found.")
    except ValueError:
        print("Invalid input. Enter a number.")

def mark_complete():
    try:
        tid = int(input("Enter task ID to mark complete: "))
        for task in tasks:
            if task["id"] == tid:
                task["completed"] = True
                print("Task marked as complete.")
                return
        print("Task ID not found.")
    except ValueError:
        print("Invalid input. Enter a number.")

def main_menu():
    while True:
        print("\n===== TODO APP =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Exit")
        choice = input("Choose an option: ")
        
        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            mark_complete()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main_menu()

