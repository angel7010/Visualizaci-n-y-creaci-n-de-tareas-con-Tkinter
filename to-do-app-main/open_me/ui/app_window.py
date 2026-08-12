import tkinter as tk
from tkinter import ttk
from services.user_service import TaskService

class AppWindow(tk.Tk):
    def __init__(self, service: TaskService) -> None:
        super().__init__()
        self.service = service

        self.title("Gestión de Tareas (Tkinter + POO)")
        self.geometry("550x400")

        self.create_widgets()

    def create_widgets(self):
        # Campos de entrada
        self.render_entries()

        # Botón para crear registro
        self.btn_create = tk.Button(self, text="Crear Tarea", command=self.create_task)
        self.btn_create.pack(pady=10)

        # Tabla de visualización (Treeview)
        self.create_data_table()
        self.render_data_table()

    def render_entries(self):
        label_title = tk.Label(self, text="Título de la Tarea:")
        label_title.pack()

        self.entry_title = tk.Entry(self, width=40)
        self.entry_title.pack()

        label_desc = tk.Label(self, text="Descripción:")
        label_desc.pack()

        self.entry_desc = tk.Entry(self, width=40)
        self.entry_desc.pack()

    def create_data_table(self):
        self.tree = ttk.Treeview(self, columns=("uuid", "title", "description"), show="headings")

        self.tree.column("uuid", anchor="center", width=80)
        self.tree.column("title", anchor="w", width=150)
        self.tree.column("description", anchor="w", width=250)

        self.tree.heading("uuid", text="ID")
        self.tree.heading("title", text="Título")
        self.tree.heading("description", text="Descripción")

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def render_data_table(self):
        # Limpiar Treeview
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Cargar tareas consumiendo el servicio
        tasks = self.service.find_all()
        for task in tasks:
            short_id = str(task.uuid)[:8] # Muestra versión corta del UUID
            self.tree.insert("", "end", values=(short_id, task.title, task.description))

    def create_task(self):
        title = self.entry_title.get()
        description = self.entry_desc.get()

        if not title or not description:
            return

        # Consumir el servicio para registrar
        self.service.create_one(title, description)

        # Refrescar tabla y limpiar campos
        self.render_data_table()
        self.clear_entries()

    def clear_entries(self):
        self.entry_title.delete(0, "end")
        self.entry_desc.delete(0, "end")
        self.entry_title.focus()