# Vamos a desarollar un formulario de inicio de sesión que permita introducir un usuario y una contraseña que muestre un mensaje
# dependiendo de las credenciales introducidas
from PySide6.QtWidgets import QWidget, QLineEdit, QPushButton, QLabel, QVBoxLayout, QApplication
from logica import validar_login

class LoginApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Inicio de sesion")

        self.usuario = QLineEdit()
        self.usuario.setPlaceholderText("Usuario")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Contraseña")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        self.boton = QPushButton("Iniciar sesion")

        self.resultado = QLabel("")

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Usuario:"))
        layout.addWidget(self.usuario)

        layout.addWidget(QLabel("Contraseña:"))
        layout.addWidget(self.password)

        layout.addWidget(self.boton)
        layout.addWidget(self.resultado)

        self.setLayout(layout)

        self.boton.clicked.connect(self.login)

    def login(self):
        mensaje = validar_login(self.usuario.text(), self.password.text())
        self.resultado.setText(mensaje)

if __name__ == "__main__":
    app = QApplication()
    ventana = LoginApp()
    ventana.show()
    app.exec()

# Cada vez que modifiques esta aplicación tienes que repetir estas comprobaciones.
# Si tienes decenas de ventanas y cientos de componentes gráficos, esto supone una gran cantidad de trabajo.
# Vamos a conseguir que Python realice estas pruebas por nosotros.