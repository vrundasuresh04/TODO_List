# --------------------------------------------
# TO-DO LIST APPLICATION USING ARRAY + LINKED LIST
# --------------------------------------------

# Linked List for Completed Tasks
class Node:
    def __init__(self, task):
        self.task = task
        self.next = None

class CompletedTasks:
    def __init__(self):
        self.head = None

    def add_completed(self, task):
        new_node = Node(task)
        if self.head is None:
            self.head = new_node
        else:
            curr = self.head
            while curr.next:
                curr = curr.next
            curr.next = new_node

    def display_completed(self):
        if self.head is None:
            print("\nNo completed tasks yet.")
            return
        print("\n--- Completed Tasks (Linked List) ---")
        curr = self.head
        pos = 1
        while curr:
            print(f"{pos}. {curr.task}")
            curr = curr.next
            pos += 1


# Array/List for ACTIVE tasks
tasks = []
task_id = 1

completed = CompletedTasks()

def add_task():
    global task_id
    task = input("Enter task description: ")
    priority = input("Enter priority (Low/Medium/High): ")
    tasks.append({"id": task_id, "task": task, "priority": priority})
    print("Task added successfully!")
    task_id += 1

def view_tasks():
    if not tasks:
        print("\nNo tasks available.")
        return
    print("\n--- Active Tasks (Array) ---")
    for t in tasks:
        print(f"ID: {t['id']} | Task: {t['task']} | Priority: {t['priority']}")

def mark_completed():
    if not tasks:
        print("No tasks to complete.")
        return

    tid = int(input("Enter task ID to mark completed: "))
    for t in tasks:
        if t["id"] == tid:
            completed.add_completed(t["task"])
            tasks.remove(t)
            print("Task marked as completed!")
            return

    print("Task not found.")

def delete_task():
    if not tasks:
        print("No tasks to delete.")
        return

    tid = int(input("Enter task ID to delete: "))
    for t in tasks:
        if t["id"] == tid:
            tasks.remove(t)
            print("Task deleted successfully!")
            return

    print("Task not found.")

def search_task():
    key = input("Enter keyword to search: ").lower()
    found = False
    for t in tasks:
        if key in t["task"].lower():
            print(f"Found: ID {t['id']} | {t['task']} | Priority: {t['priority']}")
            found = True
    if not found:
        print("No matching tasks found.")

# Main Menu
while True:
    print("\n===== TO-DO LIST MENU =====")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. View Completed Tasks")
    print("7. Exit")

    ch = input("Enter your choice: ")

    if ch == '1':
        add_task()
    elif ch == '2':
        view_tasks()
    elif ch == '3':
        mark_completed()
    elif ch == '4':
        delete_task()
    elif ch == '5':
        search_task()
    elif ch == '6':
        completed.display_completed()
    elif ch == '7':
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.")
