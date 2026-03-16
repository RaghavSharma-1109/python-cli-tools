import json
def load_task():
    try:
        with open("tasks.json", "r") as f:
            return json.load(f)
    except:
        return []
def save_task(tasks):
    with open("tasks.json", "w") as file:
        json.dump(tasks,file,indent=4)
def add_task(tasks):
    title = input("Enter Task: ")
    task = {
        "title": title,
        "done": False
    }
    tasks.append(task)
    save_task(tasks)

def view_task(tasks):
    if not tasks:
        print("No tasks found.")
        return

    for i, task in enumerate(tasks):
        status = "✔" if task["done"] else "✘"
        print(f"{i+1}. {task['title']} [{status}]")
def mark_complete(tasks):
    view_task(tasks)
    index = int(input("Task number to mark complete: ")) -1

    if 0<= index<len(tasks):
        tasks[index]["done"] = True
        save_task(tasks)
        print("Task Completed")
    
def delete_task(tasks):
    view_task(tasks)
    task_number = int(input("Enter task number to delete")) -1

    if 0<= task_number<len(tasks):
        tasks.pop(task_number)
        save_task(tasks)
        print("Task Deleted!")
def main():
    tasks = load_task()

    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose Option: ")
        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_task(tasks)

        elif choice == "3":
            mark_complete(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            break

        else:
            print("Invalid option")
if __name__ == "__main__":
    main()