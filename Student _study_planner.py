
tasks = []

def add_task():
    task = input("Enter your study task: ")
    subject = input("Enter subject name: ")

    tasks.append({
        "task": task,
        "subject": subject,
        "status": "Pending"
    })

    print("Task added successfully!")

def view_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        print("\n===== YOUR STUDY TASKS =====")

        for i, task in enumerate(tasks, start=1):
            print(i, task["subject"], "-", task["task"],
                  "-", task["status"])

def complete_task():
    view_tasks()

    if len(tasks) == 0:
        return

    number = int(input("Enter task number to complete: "))

    if 1 <= number <= len(tasks):
        tasks[number - 1]["status"] = "Completed"
        print("Task completed successfully!")
    else:
        print("Invalid task number.")

while True:
    print("\n===== STUDENT STUDY PLANNER =====")
    print("1. Add Study Task")
    print("2. View Study Tasks")
    print("3. Complete Study Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        print("Thank you for using Study Planner!")
        break
    else:
        print("Invalid choice. Try again.")
