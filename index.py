from datetime import datetime

# Node of the linked list
class Node:
    def __init__(self, task_id, title, description, priority, status, due_date, category, assignee, notes):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.priority = priority
        self.status = status
        self.creation_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.due_date = due_date
        self.category = category
        self.assignee = assignee
        self.notes = notes
        self.next = None


# Singly linked list of tasks
class TaskList:
    def __init__(self):
        self.head = None
        self.task_counter = 1

    # Add task
    def add_task(self, title, description, priority, status, due_date, category, assignee, notes):
        new_node = Node(self.task_counter, title, description, priority, status, due_date, category, assignee, notes)
        self.task_counter += 1

        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

        print(f"Tarea '{title}' agregada con ID {new_node.task_id}.")

    # Search task by ID or title
    def search_task(self, key):
        current = self.head
        while current:
            if str(current.task_id) == key or current.title.lower() == key.lower():
                self.show_details(current)
                return True
            current = current.next
        print(" Tarea no encontrada.")
        return False

    # List all tasks
    def list_tasks(self):
        if not self.head:
            print(" No hay tareas registradas.")
            return
        print("\n LISTA DE TAREAS:")
        current = self.head
        while current:
            print(f"ID:{current.task_id} | {current.title} | Estado:{current.status} | Prioridad:{current.priority} | Responsable:{current.assignee}")
            current = current.next

    # Show full task details
    def show_details(self, task):
        print("\n📌 DETALLE DE LA TAREA")
        print(f"ID: {task.task_id}")
        print(f"Título: {task.title}")
        print(f"Descripción: {task.description}")
        print(f"Prioridad: {task.priority}")
        print(f"Estado: {task.status}")
        print(f"Fecha de creación: {task.creation_date}")
        print(f"Fecha límite: {task.due_date}")
        print(f"Categoría: {task.category}")
        print(f"Responsable: {task.assignee}")
        print(f"Notas: {task.notes}")


# ===========================
#      MAIN MENU
# ===========================
def menu():
    tasks = TaskList()

    while True:
        print("\n=== MENÚ DE TAREAS PENDIENTES ===")
        print("1. Agregar tarea")
        print("2. Buscar tarea")
        print("3. Listar todas las tareas")
        print("4. Salir")

        option = input("Seleccione una opción: ")

        if option == "1":
            title = input("Título: ")
            description = input("Descripción: ")
            priority = input("Prioridad (Alta/Media/Baja): ")
            status = input("Estado (Pendiente/En progreso/Completada): ")
            due_date = input("Fecha límite (YYYY-MM-DD): ")
            category = input("Categoría: ")
            assignee = input("Responsable: ")
            notes = input("Notas adicionales: ")
            tasks.add_task(title, description, priority, status, due_date, category, assignee, notes)

        elif option == "2":
            key = input("Ingrese el ID o título de la tarea a buscar: ")
            tasks.search_task(key)

        elif option == "3":
            tasks.list_tasks()

        elif option == "4":
            print(" Saliendo del programa...")
            break

        else:
            print(" Opción no válida. Intente de nuevo.")


# Run menu
menu()
