from Models.Task import Task
from Models.Queue import Queue
from Models.Stack import Stack
from Models.Graph import Graph

class TaskService:
    def __init__(self):
        self.tasks = []
        self.tasks_queue = Queue()
        self.task_history = Stack()

    def create_task(self, id, title, description):
        task = Task(id, title, description)
        self.tasks.append(task) 
        self.tasks_queue.enqueue(task)
        return task


    def complete_task(self):
        if not self.tasks_queue.is_empty():
            task = self.tasks_queue.dequeue()
            self.task_history.push(task)
            return task.title
        
        return None
    

    def get_task_history(self):
        return self.task_history