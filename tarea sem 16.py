import tkinter as tk
from tkinter import messagebox

class TaskApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Tareas")
        self.root.geometry("400x450")

        # Lista de tareas (texto, estado)
        self.tasks = []

        # Campo de entrada
        self.entry = tk.Entry(root, width=30, font=("Arial", 12))
        self.entry.pack(pady=10)

        # Botones
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="Añadir", command=self.add_task).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Completar", command=self.complete_task).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Eliminar", command=self.delete_task).grid(row=0, column=2, padx=5)

        # Lista de tareas
        self.listbox = tk.Listbox(root, width=40, height=15, font=("Arial", 11))
        self.listbox.pack(pady=10)

        # Atajos de teclado
        self.root.bind("<Return>", lambda event: self.add_task())
        self.root.bind("<c>", lambda event: self.complete_task())
        self.root.bind("<C>", lambda event: self.complete_task())
        self.root.bind("<Delete>", lambda event: self.delete_task())
        self.root.bind("<d>", lambda event: self.delete_task())
        self.root.bind("<D>", lambda event: self.delete_task())
        self.root.bind("<Escape>", lambda event: self.root.quit())

    def add_task(self):
        task_text = self.entry.get().strip()
        if task_text == "":
            messagebox.showwarning("Advertencia", "No puedes añadir una tarea vacía")
            return

        self.tasks.append({"text": task_text, "completed": False})
        self.entry.delete(0, tk.END)
        self.update_listbox()

    def complete_task(self):
        try:
            index = self.listbox.curselection()[0]
            self.tasks[index]["completed"] = not self.tasks[index]["completed"]
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Advertencia", "Selecciona una tarea primero")

    def delete_task(self):
        try:
            index = self.listbox.curselection()[0]
            del self.tasks[index]
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Advertencia", "Selecciona una tarea primero")

    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            if task["completed"]:
                self.listbox.insert(tk.END, f"✔ {task['text']}")
            else:
                self.listbox.insert(tk.END, f"✗ {task['text']}")

# Ejecutar aplicación
if __name__ == "__main__":
    root = tk.Tk()
    app = TaskApp(root)
    root.mainloop()