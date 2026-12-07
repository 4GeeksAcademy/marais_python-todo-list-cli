import csv
from pathlib import Path


tasks = []


def add_one_task(title):
    tasks.append(title)


def print_list():
    for position, task in enumerate(tasks, start=1):
        print(f"{position}. {task}")


def delete_task(number_to_delete):
    if 1 <= number_to_delete <= len(tasks):
        tasks.pop(number_to_delete - 1)
    else:
        print(f"Posición inválida: debe estar entre 1 y {len(tasks)}.")


def save_todos():
    with open("todos.csv", "w", encoding="utf-8", newline="") as csv_file:
        writer = csv.writer(csv_file)
        for task in tasks:
            writer.writerow([task])


def load_todos():
    tasks.clear()
    if not Path("todos.csv").exists():
        return

    with open("todos.csv", "r", encoding="utf-8", newline="") as csv_file:
        reader = csv.reader(csv_file)
        tasks.extend(row[0] for row in reader if row)


def main():
    load_todos()

    while True:
        print("\nTodo List")
        print("1. Agregar")
        print("2. Listar")
        print("3. Eliminar")
        print("4. Salir")
        option = input("Elegí una opción: ").strip()

        if option == "1":
            title = input("Título de la tarea: ").strip()
            if not title:
                print("El título no puede estar vacío.")
                continue
            add_one_task(title)
            save_todos()
            print("Tarea agregada.")
        elif option == "2":
            if tasks:
                print_list()
            else:
                print("No hay tareas.")
        elif option == "3":
            if not tasks:
                print("No hay tareas para eliminar.")
                continue
            number_text = input("Número de tarea a eliminar: ").strip()
            try:
                number = int(number_text)
            except ValueError:
                print("Ingresá un número de tarea válido.")
                continue
            if 1 <= number <= len(tasks):
                delete_task(number)
                save_todos()
                print("Tarea eliminada.")
            else:
                delete_task(number)
        elif option == "4":
            print("¡Hasta luego!")
            break
        else:
            print("Opción desconocida. Elegí del 1 al 4.")


if __name__ == "__main__":
    main()
