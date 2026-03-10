TASKS = []


class Task:
    def __init__(self, title, completed=False):
        self.title = title
        self.completed = completed

    # tasks.append({self.title: self.completed, self.completed: self.completed})


class TaskManager():

    def __init__(self):
        self.tasks = []  # this are list of task objects

    def add_task(self, tasks):
        self.tasks.append(tasks)

    def view_tasks(self):
        print(f" * {self.tasks}")
        for index, task in enumerate(self.tasks):
            print(f"{index + 1}: {task.title}, {task.completed}")
        # for index, task in tasks:
        #     print(f"{index, task.self.title, task.self.completed}")

    def save_tasks(self, tasks):
        with open("tasks.txt", "a") as file:
            for index, task in enumerate(self.tasks):
                file.write(
                    f"{index + 1}. {task.title}: {task.completed}\n")
                TASKS.append({task.title: task.completed})
            print("Tasks saved successfully!")

    def delete_task(self, task_title):
        with open('tasks.txt', 'r') as fr:
            # reading line by line
            lines = fr.readlines()
            with open("tasks.txt", "w") as file:
                for index, line in enumerate(lines):
                    if task_title not in line:
                        t = line.split(".")[1]
                        file.write(f"{t}")
                print(f"Task '{task_title}' deleted successfully!")


task_manager = TaskManager()


def main():
    print("Welcome to the Task Manager!")
    print("Please select an option:")
    choice = input(
        "1. Add Task\n2. View Tasks\n3. Save Tasks\n4. Delete Task\n5. Exit\n")
    if choice == "1":
        title = input("Enter task title: ")
        completed = input("Is the task completed? (yes/no): ").lower()
        if completed in ["yes", "y"]:
            completed = True
        task = Task(title, completed)
        task_manager.add_task(task)
        task_manager.save_tasks(task)
        print("Task added successfully!")
    elif choice == "2":
        task_manager.view_tasks()
    elif choice == "3":
        task_manager.save_tasks(task_manager.tasks)
    elif choice == "4":
        task_title = input("Enter the title of the task to delete: ")
        task_manager.delete_task(task_title)
    elif choice == "5":
        print("Exiting the Task Manager. Goodbye!")
        return


keep_running = True
while keep_running:
    main()
    continue_choice = input("Do you want to continue? (yes/no): ").lower()
    if continue_choice in ("yes", "y", "Y"):
        keep_running = True
    else:
        keep_running = False
        print("Goodbye!")
boo = [1, 2, 3]
for i in boo:
    print(i)
