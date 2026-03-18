import os
import shutil
from pathlib import Path

EXTENSIONES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".pptx"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
    "Video": [".mp4", ".avi", ".mov", ".mkv", ".wmv"],
    "Code": [".py", ".js", ".html", ".css", ".json", ".yaml", ".yml", ".sh"],
    "Archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
}

def obtener_carpeta_destino(extension_input):  #formato
    for folder_name, extensions in EXTENSIONES.items():  #folder_name = clave // extensions = valores // Recorre el diccionario
        if extension_input.lower() in extensions: #formato pedido en la lista entera de valores // Recorre el diccionario y si encuentra el valor:
            return folder_name #captura su clave con el valor dentro
    return "others"

def organize_folder(folder_input):
    folder = Path(folder_input)

    if not folder.exists():
        print("El archivo no existe")
    if not folder.is_dir():
        print("El archivo no es una carpeta")

    for item in folder.iterdir():
        if item.is_dir():
            continue
        extension_input = item.suffix  #agarro el formato ejemplo : ".png"
        destination_name = obtener_carpeta_destino(extension_input) #uso la primera funcion

        # Crear la subcarpeta destino si no existe
        destination_folder = folder / destination_name  #ruta entera con el Path gps y el resultado del llamado anterior
        destination_folder.mkdir(exist_ok=True)

        destination_path = destination_folder / item.name

        shutil.move(str(item), str(destination_path))
        print(f"✅ Movido: '{item.name}' → '{destination_name}/'")


# =====================================================================
# BOTÓN DE ENCENDIDO
# =====================================================================
if __name__ == "__main__":
    # Como tu test_folder está en la misma ubicación que el script,
    # no hace falta la ruta larga, solo su nombre:
    organize_folder("test_folder") #le paso la carpeta a organizar
