

from modules.file_organizer import organizar_archivos


def main():
    while True:
        print("=== Automation Toolkit ===")
        print("1. Organizar archivos")
        print("2. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            organizar_archivos()
        elif opcion == "2":
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida")


if __name__ == "__main__":
    main()