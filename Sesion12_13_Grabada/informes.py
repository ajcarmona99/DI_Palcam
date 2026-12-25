from pathlib import Path
import pandas as pd
import database
import matplotlib
matplotlib.use("Agg")
# Utilizamos Agg porque queremos generar imágenes de los graficos, no abrir ventanas independientes del matplotlib
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
RUTA_DATOS = BASE_DIR / "data"
RUTA_INFORMES = BASE_DIR / "informes"

RUTA_DATOS.mkdir(exist_ok=True)
RUTA_INFORMES.mkdir(exist_ok=True)

def obtener_dataframe():
    productos = database.obtener_productos()

    df = pd.DataFrame(
        productos,
        columns=["id", "nombre", "precio", "stock"]
    )

    df["valor_total"] = df["precio"] * df["stock"]
    return df

def obtener_estadisticas(df):
    estadisticas = {
        "productos": len(df), # Con el numero de filas obtengo el numero totales de productos
        "unidades": df["stock"].sum(), # Con la suma de todo el stock tengo todas las unidades
        "valor": df["valor_total"].sum()
    }

    return estadisticas

def exportar_csv():
    df = obtener_dataframe()
    ruta = RUTA_DATOS / "productos.csv"

    df.to_csv(
        ruta, index=False, encoding="utf-8"
    )
    return ruta

def generar_grafico_stock(df):
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(df["nombre"], df["stock"], color="steelblue")
    ax.set_title("Stock por producto")
    ax.set_xlabel("Productos")
    ax.set_ylabel("Unidades")
    fig.tight_layout()
    ruta = RUTA_INFORMES / "stock.png"
    fig.savefig(ruta)
    plt.close(fig)
    return ruta

def generar_grafico_valor(df):
    fig, ax = plt.subplots(figsize=(7, 4))
    if df.empty or df["valor_total"].sum() == 0:
        ax.text(
            0.5, 0.5, "No valor de inventario", ha="center", va="center"
        )
        ax.axis("off")

    else:
        ax.pie(
            df["valor_total"], labels=df["nombre"], autopct="%1.1f%%", startangle=90
        )
        ax.set_title("Valor del inventario")
        fig.tight_layout()
        ruta = RUTA_INFORMES / "valor.png"
        fig.savefig(ruta)
        plt.close(fig)
    return ruta

def generar_informe():
    df = obtener_dataframe()
    estadisticas = obtener_estadisticas(df)
    generar_grafico_valor(df)
    generar_grafico_stock(df)

    tabla_html = df.to_html(
        index=False, classes="tabla", border=0
    )

    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Informe de inventario</title>
    </head>
    <body>
        <h1>Informe de inventario</h1>
        <h2>Productos:{estadisticas["productos"]}</h2>
        <h2>Unidades:{estadisticas["unidades"]}</h2>
        <h2>Valor total:{estadisticas["valor"]:.2f} €</h2>
        <h2>Gráficos</h2>
        <img src="stock.png">
        <img src="valor.png">
        <h2>Listado de productos</h2>
        {tabla_html}
    </body>
    </html>
    """
    ruta = RUTA_INFORMES / "informe.html"
    ruta.write_text(
        html, encoding="utf-8"
    )
    return ruta

generar_informe()