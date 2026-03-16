import json
class Task:
    def __init__(self,title,done=False,priority=1) -> None:
        self.title = title
        self.done= done
        self.priority = priority
class TaskManager():
    def __init__(self,filepath="Tasks.json") -> None:
        self.tasks =[]
        self.filepath = filepath
    
    def load_tasks(self):
        with open(self.filepath,"r") as file:
            data = json.load()
            for d in data:
                task = Task(d["title"],d["done"],d["priority"])
                self.tasks.append(task)
    def save_task(self):
        data = []
        for task in self.tasks:
            task_dict = {
                "title": task.title,
                "done": task.done,
                "priority": task.priority
            }
            data.append(task_dict)
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)
    def add_task(self):
        title = input("Enter task:")
        priority = int(input("Enter priority (1-5): "))

        task = Task(title,False,priority)
        self.tasks.append(task)

        self.save_task()
        