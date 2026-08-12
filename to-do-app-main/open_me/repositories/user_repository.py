from models.user import Task
from uuid import UUID

class TaskRepository:
    def __init__(self) -> None:
        # Los datos iniciales se instancian al crear la instancia del repositorio
        self._tasks: list[Task] = [
            Task("Diseñar UI", "Crear la interfaz gráfica con Tkinter"),
            Task("Conectar capas", "Implementar la comunicación entre Service y Repository")
        ]

    def find_all(self) -> list[Task]:
        return self._tasks

    def create_one(self, task: Task):
        self._tasks.append(task)