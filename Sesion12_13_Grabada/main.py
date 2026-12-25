from PySide6.QtCore import QLine
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QMainWindow, QApplication, QWidget, QVBoxLayout, QLabel, QGridLayout, QLineEdit, \
    QHBoxLayout, QPushButton, QTableWidget, QAbstractItemView, QMessageBox, QTableWidgetItem
from logica import validar_producto
from componentes import BotonPersonalizado
import database
from informes import exportar_csv
from ventana_informes import VentanaInformes

class VentanaPrincipal(QMainWindow): # Permite crear una ventana principal con menús y barras de herramientas
    def __init__(self):
        super().__init__() # Ejecuta el constructor de la clase padre

        self.setWindowTitle("Gestion de productos")
        self.resize(800, 500)
        self.crear_interfaz()
        self.crear_menus()

    def crear_interfaz(self):
        # Contenedor princiapl
        contenedor = QWidget()
        self.setCentralWidget(contenedor)

        #Layout principal
        layout_principal = QVBoxLayout()

        # Titulo
        titulo = QLabel("Gestión de productos")
        titulo.setStyleSheet(
            "font-size: 24px; font-weight: bold;"
        )

        layout_principal.addWidget(titulo)

        # Formulario
        formulario = QGridLayout()
        self.txt_nombre = QLineEdit()
        self.txt_precio = QLineEdit()
        self.txt_stock = QLineEdit()

        formulario.addWidget(QLabel("Nombre: "), 0, 0)
        formulario.addWidget(self.txt_nombre, 0, 1)

        formulario.addWidget(QLabel("Precio: "), 1, 0)
        formulario.addWidget(self.txt_precio, 1, 1)

        formulario.addWidget(QLabel("Stock: "), 2, 0)
        formulario.addWidget(self.txt_stock, 2, 1)

        layout_principal.addLayout(formulario)

        # Botones
        layout_botones = QHBoxLayout()
        self.btn_agregar = BotonPersonalizado("Añadir", "#198754")
        self.btn_modificar = BotonPersonalizado("Modificar", "#0d6efd")
        self.btn_eliminar = BotonPersonalizado("Eliminar", "#dc3545")
        self.btn_limpiar = BotonPersonalizado("Limpiar", "#6c757d")

        layout_botones.addWidget(self.btn_agregar)
        layout_botones.addWidget(self.btn_modificar)
        layout_botones.addWidget(self.btn_eliminar)
        layout_botones.addWidget(self.btn_limpiar)

        layout_principal.addLayout(layout_botones)

        # Tabla
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(4)
        self.tabla.setHorizontalHeaderLabels([
            "ID", "Nombre", "Precio", "Stock"
        ])
        self.tabla.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.tabla.setSelectionMode(
            QAbstractItemView.SelectionMode.SingleSelection
        )

        self.tabla.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.tabla.horizontalHeader().setStretchLastSection(
            True
        )

        layout_principal.addWidget(self.tabla)
        contenedor.setLayout(layout_principal)

        self.conectar_eventos()
        self.cargar_productos()

    def cargar_productos(self):
        productos = database.obtener_productos()
        self.tabla.setRowCount(len(productos))

        for fila, producto in enumerate(productos):
            for columna, valor in enumerate(producto):
                self.tabla.setItem(
                    fila, columna, QTableWidgetItem(str(valor))
                )

    def conectar_eventos(self):
        self.btn_limpiar.clicked.connect(
            self.limpiar_campos
        )
        self.btn_agregar.clicked.connect(
            self.agregar_producto
        )
        self.tabla.cellClicked.connect(self.seleccionar_producto)
        self.btn_modificar.clicked.connect(self.modificar_producto)
        self.btn_eliminar.clicked.connect(self.eliminar_producto)

    def agregar_producto(self):
        try:
            nombre, precio, stock = validar_producto(
                self.txt_nombre.text(),
                self.txt_precio.text(),
                self.txt_stock.text()
            )
            database.insertar_producto(nombre, precio, stock)
            QMessageBox.information(self, "Producto correcto", "OK")
            self.cargar_productos()
            self.limpiar_campos()

        except ValueError as error:
            QMessageBox.warning(self, "Error de validación", str(error))
    def limpiar_campos(self):
        self.txt_nombre.clear()
        self.txt_precio.clear()
        self.txt_stock.clear()

    def seleccionar_producto(self, fila, columna):
        nombre = self.tabla.item(fila, 1).text()
        precio = self.tabla.item(fila, 2).text()
        stock = self.tabla.item(fila, 3).text()

        self.txt_nombre.setText(nombre)
        self.txt_precio.setText(precio)
        self.txt_stock.setText(stock)

    def obtener_id_seleccionado(self):
        filas = self.tabla.selectionModel().selectedRows()
        if not filas:
            return None

        fila = filas[0].row()
        return int(self.tabla.item(fila, 0).text())

    def modificar_producto(self):
        id_producto = self.obtener_id_seleccionado()
        if id_producto is None:
            return
        try:
            nombre, precio, stock = validar_producto(
                self.txt_nombre.text(),
                self.txt_precio.text(),
                self.txt_stock.text()
            )
            database.actualizar_producto(id_producto,nombre, precio, stock)
            QMessageBox.information(self, "Producto correcto", "OK")
            self.cargar_productos()
            self.limpiar_campos()
            QMessageBox.information(self, "Producto actualizado", "OK")
        except ValueError as error:
            QMessageBox.warning(self, "Error de validación", str(error))

    def eliminar_producto(self):
        id_producto = self.obtener_id_seleccionado()
        if id_producto is None:
            return

        respuesta = QMessageBox.question(
            self,
            "Confirmar eleccion",
            "¿Deseas eliminar el producto?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.Yes
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            database.eliminar_producto(id_producto)

            self.cargar_productos()
            self.limpiar_campos()
            self.statusBar().showMessage("Producto eliminado", 3000)

    def crear_menus(self):
        barra_menu = self.menuBar()

        menu_archivo = barra_menu.addMenu("Archivo")
        menu_productos = barra_menu.addMenu("Productos")
        menu_ayuda = barra_menu.addMenu("Ayuda")

        accion_exportar = QAction("Exportar CSV", self)
        accion_exportar.triggered.connect(exportar_csv)
        menu_archivo.addAction(accion_exportar)

        accion_salir = QAction("Salir", self)
        accion_salir.setShortcut("Ctrl+Q")
        accion_salir.triggered.connect(self.close)

        menu_archivo.addAction(accion_salir)
        accion_agregar = QAction("Añadir", self)
        accion_agregar.setShortcut("Ctrl+N")
        accion_agregar.triggered.connect(
            self.agregar_producto
        )
        accion_eliminar = QAction("Eliminar", self)
        accion_eliminar.triggered.connect(
            self.eliminar_producto
        )

        menu_productos.addAction(accion_agregar)
        menu_productos.addAction(accion_eliminar)

        accion_acerca = QAction("Acerca de ", self)
        accion_acerca.setShortcut("F1")
        accion_acerca.triggered.connect(
            self.mostar_ayuda
        )
        menu_ayuda.addAction(accion_acerca)

        menu_informes = barra_menu.addMenu("Informes")
        accion_informe = QAction("Ver informe", self)
        accion_informe.triggered.connect(
            self.abrir_informe
        )
        menu_informes.addAction(accion_informe)

    def abrir_informe(self):
        ventana = VentanaInformes()
        ventana.exec()

    def mostar_ayuda(self):
        QMessageBox.information(
            self,
            "Acerca de",
            "Gestor de productos\n",
            "Desarrollo de interfaces"
        )

if __name__ == "__main__":
    app = QApplication() # Gestiona la aplicación y sus eventos
    ventana = VentanaPrincipal()
    ventana.show() # Hace visible la ventana
    app.exec() # inicia el bucle de eventos