
from pathlib import Path

CATEGORIAS = {
    "Imagenes": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documentos": [".pdf", ".doc", ".docx", ".txt", ".pages"],
    "Videos": [".mp4", ".mov", ".mkv", ".avi"],
    "Comprimidos": [".zip", ".rar", ".7z"],
    "Instaladores": [".dmg", ".pkg"]
}

def obtener_destino_disponible(carpeta_destino, nombre_archivo):
    destino = carpeta_destino / nombre_archivo

    if not destino.exists():
        return destino

    nombre = destino.stem
    extension = destino.suffix
    contador = 1

    while destino.exists():
        nuevo_nombre = f"{nombre}_{contador}{extension}"
        destino = carpeta_destino / nuevo_nombre
        contador += 1

    return destino




def organizar_archivos():
    ruta = input("Escribe la ruta de la carpeta que quieres organizar: ")

    carpeta = Path(ruta).expanduser()

    if carpeta.exists():
        print("La carpeta existe.")
        archivos = []
        archivos_movidos = 0
        archivos_renombrados = 0

        for archivo in carpeta.iterdir():
            if archivo.is_file():
                archivos.append(archivo)

        print("Se encontraron", len(archivos), "archivos.")
        if len(archivos) == 0:
            print("No hay archivos para organizar.")
            return

        resumen = {
            "Imagenes": 0,
            "Documentos": 0,
            "Videos": 0,
            "Comprimidos": 0,
            "Instaladores": 0,
            "Otros": 0
        }   


        for archivo in archivos:
            extension = archivo.suffix.lower()

            categoria_encontrada = "Otros"

            for categoria, extensiones in CATEGORIAS.items():
                if extension in extensiones:
                    categoria_encontrada = categoria
                    break

            resumen[categoria_encontrada] += 1

        print("\nResumen:")
        for categoria, cantidad in resumen.items():
            print(categoria, ":", cantidad)

        confirmacion = input("¿Deseas organizar estos archivos? (s/n): ").lower()

        if confirmacion != "s":
            print("Organización cancelada.")
            return

        for archivo in carpeta.iterdir():
            if archivo.is_file():
                extension = archivo.suffix.lower()


                categoria_encontrada = "Otros"

                for categoria, extensiones in CATEGORIAS.items():
                    if extension in extensiones:
                        categoria_encontrada = categoria
                        break

                carpeta_destino = carpeta / categoria_encontrada
                carpeta_destino.mkdir(exist_ok=True)
                destino = obtener_destino_disponible(
                    carpeta_destino,
                    archivo.name
                )
                if destino.name != archivo.name:
                    archivos_renombrados += 1

                archivo.rename(destino)
                archivos_movidos += 1
                print(archivo.name, "->", categoria_encontrada)
        print("\nOrganización completada.")
        print("Archivos movidos:", archivos_movidos)
        print("Archivos renombrados por duplicado:", archivos_renombrados)
    else:
        print("La carpeta no existe.")