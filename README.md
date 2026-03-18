# 🗂️ OS-Level File Organizer | Python Automation Script

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![OS Operations](https://img.shields.io/badge/OS_Operations-Pathlib_%7C_Shutil-150458?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

Un script de automatización desarrollado en Python para resolver el caos de los directorios desordenados. Utiliza un motor de clasificación basado en diccionarios para identificar formatos de archivos (imágenes, documentos, código, etc.) y reubicarlos físicamente en subcarpetas estructuradas de forma automática.

## 🎯 El Problema que Resuelve (Business Value)
La gestión manual de archivos es un cuello de botella logístico en cualquier entorno de trabajo o servidor. Este proyecto demuestra cómo optimizar tareas operativas de sistema mediante *scripting*, logrando:
* **Clasificación instantánea:** Procesa, clasifica y ordena decenas de archivos en milisegundos.
* **Operaciones Seguras (Defensive Programming):** Implementa validaciones previas y el parámetro `exist_ok=True` para garantizar que la ejecución nunca sobreescriba ni elimine datos existentes por accidente.
* **Estructura Mantenible:** Separa la regla de negocio (el diccionario de `EXTENSIONES`) de la lógica de ejecución (la mudanza física de archivos), facilitando su actualización sin tocar el código central.

## 🛠️ Stack Tecnológico y Herramientas Nativas
Este proyecto está construido 100% con librerías estándar de Python, sin dependencias externas pesadas, maximizando su portabilidad entre sistemas operativos:
* **`pathlib`:** Para la manipulación segura, moderna y multiplataforma de rutas (Paths).
* **`shutil`:** Para la interacción directa con el sistema operativo (traslados y operaciones de disco de alto nivel).

## ⚙️ Arquitectura del Pipeline
El flujo de ejecución consta de dos componentes principales:
1. `obtener_carpeta_destino(extension_input)`: Actúa como el "cerebro" clasificador. Evalúa la extensión del archivo contra el diccionario principal y devuelve el directorio de destino correspondiente.
2. `organize_folder(folder_input)`: Es el ejecutor físico. Escanea el directorio, extrae la metadata de cada archivo (ignorando subcarpetas), crea los directorios faltantes si es necesario y realiza la reubicación física de forma segura.

## 🚀 Guía de Uso Rápido

1. **Clona el repositorio:**
   ```bash
   git clone [https://github.com/TU-USUARIO/file-organizer.git](https://github.com/TU-USUARIO/file-organizer.git)
   cd file-organizer
