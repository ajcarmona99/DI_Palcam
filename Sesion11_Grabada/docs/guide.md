# Descripcion

Aplicación de escritorio desarrollada en Python y PySide6 que
permite añadir y guardar recordarios y notas en un archivo JSON y en un txt.

# Requisitos

* Python 3.12
* PySide6

# Instalación

Debes de instalar las dependencias necesarias.

```bash
pip install PySide6
```

# Estructura del proyecto

main
data/remiders.json notes.txt
app

# Ejecucion

Desde la carpeta del proyecto:

````bash
python main.py
````

# Mejoras pendientes

* Que lea primeramente en cada uno de los archivos las notas y 
el diario al iniciar la interfaz.
* Sobreescribir el principal para que simplemente lea la ruta
del archivo desde el módulo principal.
