from PySide6.QtCore import QUrl
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import QDialog, QVBoxLayout, QPushButton, QApplication
from informes import generar_informe

class VentanaInformes(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Informe de inventario")
        self.resize(1000, 700)

        layout = QVBoxLayout()
        self.visor = QWebEngineView()
        self.btn_actualizar = QPushButton("Actualizar informe")
        self.btn_actualizar.clicked.connect(self.cargar_informe)
        layout.addWidget(self.btn_actualizar)
        layout.addWidget(self.visor)
        self.setLayout(layout)
        self.cargar_informe()

    def cargar_informe(self):
        ruta = generar_informe()
        self.visor.load(
            QUrl.fromLocalFile(str(ruta))
        )

app = QApplication()
ventana = VentanaInformes()
ventana.show()
app.exec()