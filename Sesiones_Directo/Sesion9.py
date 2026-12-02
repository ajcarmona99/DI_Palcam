import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Crear el archivo csv
datos = {
    "Mes": [
        "Enero", "Enero", "Enero", "Febrero", "Febrero", "Febrero", "Marzo", "Marzo", "Marzo"
    ],
    "Producto": [
        "Ordenador", "Teclado", "Raton", "Ordenador", "Teclado", "Raton", "Ordenador", "Teclado", "Raton"
    ],
    "Unidades": [
        5, 12, 20, 8, 15, 25, 10, 18, 30
    ],
    "Precio": [
        600, 30, 15, 600, 30, 15, 600, 30, 15
    ]
}

tabla = pd.DataFrame(datos)
tabla.to_csv("Informatica.csv", index=False)