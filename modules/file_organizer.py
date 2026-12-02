
from pathlib import Path

CATEGORIAS = {
    "Imagenes": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documentos": [".pdf", ".doc", ".docx", ".txt", ".pages"],
    "Videos": [".mp4", ".mov", ".mkv", ".avi"],
    "Comprimidos": [".zip", ".rar", ".7z"],
    "Instaladores": [".dmg", ".pkg"]
}

def organizar_archivos():
    ruta = input("Escribe la ruta de la carpeta que quieres organizar: ")

    carpeta = Path(ruta)

    if carpeta.exists():
        print("La carpeta existe.")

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
                destino = carpeta_destino / archivo.name
                archivo.rename(destino)

                print(archivo.name, "->", categoria_encontrada)
    else:
        print("La carpeta no existe.")