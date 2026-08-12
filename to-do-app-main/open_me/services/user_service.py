from models.user import Task
from repositories.user_repository import TaskRepository

class TaskService:
    def __init__(self, repository: TaskRepository) -> None:
        self.repository = repository

    def find_all(self) -> list[Task]:
        return self.repository.find_all()

    def create_one(self, title: str, description: str):
        task = Task(title, description)
        self.repository.create_one(task)