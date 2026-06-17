from Service.task_service import TaskService
from Service.user_service import UserService

def main():
    print("Welcome to the Task Management System!")
    task_service = TaskService()
    user_service = UserService()

    # Create users
    user_service.add_user(1, "Alice", "alice@example.com")
    #user_service.add_user(2, "Bob", "bob@example.com")

    # Create tasks
    task_service.create_task(1, "Teach DSA", "Description for Task 1")
    task_service.create_task(2, "Review Code", "Description for Task 2")
    task_service.create_task(3, "Write Tests", "Description for Task 3")    

    print(task_service.complete_task())  # Output: Teach DSA
    print(task_service.complete_task())  # Output: Review Code
    print(task_service.complete_task())  # Output: Write Tests

    history = task_service.get_task_history()
    if history:
        for task in history.stack:
            print(f"Task ID: {task.id}, Title: {task.title}, Description: {task.description}")

if __name__ == "__main__":
    main()