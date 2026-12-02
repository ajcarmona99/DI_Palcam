import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import QMainWindow, QComboBox, QPushButton, QVBoxLayout, QWidget, QMessageBox, QApplication

# CARGAMOS LOS ARCHIVOS
fichero = "Informatica.csv"
df = pd.read_csv(fichero)

# Calculamos el importe total de cada venta
df['Total'] = df['Unidades'] * df['Precio']

IMG_BARRAS = Path("Ventas.png")
IMG_PIE = Path("Productos.png")
HTML = Path("Informe.html")

# GENERAR LOS GRAFICOS
def generar_graficos(df, mes):

    datos_mes = df[df["Mes"] == mes]
    plt.figure()
    datos_mes.groupby("Producto")["Total"].sum().plot(kind="bar")
    plt.tight_layout()
    plt.savefig(IMG_BARRAS)
    plt.close()

    plt.figure()
    datos_mes.groupby("Producto")["Unidades"].sum().plot(kind="pie")
    plt.tight_layout()
    plt.savefig(IMG_PIE)
    plt.close()

def generar_html(df, mes):
    datos_mes = df[df["Mes"] == mes]

    tabla_html = datos_mes.to_html(index = False)
    generar_graficos(df, mes)

    html = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <title>Tabla filtrada por {mes}</title>
        </head>
        <body>
        <h1>Informe de ventas</h1>
        <h3>Ventas por vendedor</h3>
        <img src="{IMG_BARRAS.name}">
        <h3>Detalle de ventas</h3>
        <img src="{IMG_PIE.name}">
        <h3>Tabla</h3>
        {tabla_html}
        </body>
        </html>
        """

    HTML.write_text(html, encoding="utf-8")

class Interfaz(QMainWindow):
    def __init__(self):
        super().__init__()
        self.df = df

        self.setWindowTitle("Tienda")
        self.resize(1100, 800)

        # Creamos el desplegble de todos los meses
        self.combo = QComboBox()
        self.combo.addItems(list(df["Mes"].unique()))

        self.boton = QPushButton("Consultar ventas")
        self.boton.clicked.connect(self.actualizar)

        self.web = QWebEngineView()
        layout = QVBoxLayout()

        layout.addWidget(self.combo)
        layout.addWidget(self.boton)
        layout.addWidget(self.web)

        contenedor = QWidget()
        contenedor.setLayout(layout)

        self.setCentralWidget(contenedor)

        self.actualizar()

    def actualizar(self):

        mes = self.combo.currentText()
        try:
            generar_html(self.df, mes)
            self.web.setUrl(
                QUrl.fromLocalFile(str(HTML.resolve()))
            )

            self.web.reload()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


app = QApplication()
ventana = Interfaz()
ventana.show()
app.exec()