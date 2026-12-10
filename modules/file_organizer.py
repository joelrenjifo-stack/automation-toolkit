
from pathlib import Path

CATEGORIAS = {
    "Imagenes": [".jpg",".jpeg",".png",".gif",".webp",".svg",".arw",".cr2",".cr3",".nef",".dng",".raf",".orf",".rw2"],
    "Documentos": [".pdf",".doc",".docx",".xls",".xlsx",".xlsm",".csv",".ppt",".pptx",".pages",".key",".txt",".rtf"],
    "Videos": [".mp4", ".mov", ".mkv", ".avi"],
    "Comprimidos": [".zip", ".rar", ".7z"],
    "Instaladores": [".dmg", ".pkg"]
}
SUBCATEGORIAS_DOCUMENTOS = {
    "PDF": [".pdf"],

    "Word": [".doc", ".docx"],

    "Excel": [".xls", ".xlsx", ".xlsm", ".csv"],

    "PowerPoint": [".ppt", ".pptx"],

    "Apple_Pages": [".pages"],

    "Apple_Keynote": [".key"],

    "Texto": [".txt", ".rtf"]
}
SUBCATEGORIAS_IMAGENES = {
    "JPG_JPEG": [".jpg", ".jpeg"],

    "PNG": [".png"],

    "GIF": [".gif"],

    "WEBP": [".webp"],

    "SVG": [".svg"],

    "RAW": [
        ".arw",
        ".cr2",
        ".cr3",
        ".nef",
        ".dng",
        ".raf",
        ".orf",
        ".rw2"
    ]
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
        errores = 0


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

            print("\n=== Resumen previo ===")

            for categoria, cantidad in resumen.items():
                print(f"{categoria}: {cantidad}")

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

                if categoria_encontrada == "Documentos":
                    subcategoria_encontrada = "Otros_Documentos"

                    for subcategoria, extensiones in SUBCATEGORIAS_DOCUMENTOS.items():
                        if extension in extensiones:
                            subcategoria_encontrada = subcategoria
                            break
                            
                    carpeta_destino = carpeta / "Documentos" / subcategoria_encontrada
                elif categoria_encontrada == "Imagenes":
                    subcategoria_encontrada = "Otras_Imagenes"

                    for subcategoria, extensiones in SUBCATEGORIAS_IMAGENES.items():
                        if extension in extensiones:
                            subcategoria_encontrada = subcategoria
                            break

                    carpeta_destino = carpeta / "Imagenes" / subcategoria_encontrada
                else:
                    carpeta_destino = carpeta / categoria_encontrada

                carpeta_destino.mkdir(parents=True, exist_ok=True)
                destino = obtener_destino_disponible(
                    carpeta_destino,
                    archivo.name
                )
                fue_renombrado = destino.name != archivo.name

                try:
                    archivo.rename(destino)
                    archivos_movidos += 1

                    if fue_renombrado:
                        archivos_renombrados += 1

                    print(archivo.name, "->", categoria_encontrada)

                except Exception as error:
                    errores += 1
                    print("Error al mover", archivo.name, ":", error)

        print("\n=== Resultado ===")
        print("Archivos movidos:", archivos_movidos)
        print("Renombrados por duplicado:", archivos_renombrados)
        print("Errores:", errores)
    else:
        print("La carpeta no existe.")