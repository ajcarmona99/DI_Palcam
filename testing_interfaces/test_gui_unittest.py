import unittest
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QLineEdit
from PySide6.QtCore import Qt
from app import LoginApp

# Hasta ahora hemos comprobado que la lógica funciona correctamente.
# Sin embargo, todavía no sabemos si hemos conectado correctamente las señales, si el boton funciona o si el mensaje aparece
# en el componente adecuado.

class TestInterfaz(unittest.TestCase):
    #setUpClass() -> Prepara la aplicación Qt una vez
    @classmethod
    def setUpClass(cls):
        cls.app = (
            QApplication.instance() or QApplication([])
        )

    #setUp() -> Crea una ventana cada prueba
    def setUp(self):
        self.ventana = LoginApp()
        self.ventana.show()

    #tearDown() -> Limpia la ventana despues de cada prueba
    def tearDown(self):
        self.ventana.close()
        self.ventana.deleteLater()
        self.app.processEvents()

    def test_login_correcto(self):
        # QTest.keyClicks() -> Simula la escritura mediante teclado
        # QTest.mouseClick() -> Simula un click del raton
        # echoMode() -> Comprueba como se muestra la contraseña

        QTest.keyClicks(
            self.ventana.usuario, "admin"
        )

        QTest.keyClicks(
            self.ventana.password, "1234"
        )

        QTest.mouseClick(
            self.ventana.boton,
            Qt.MouseButton.LeftButton
        )

        self.assertEqual(
            self.ventana.resultado.text(),
            "Acceso permitido"
        )

    def test_login_incorrecto(self):
        QTest.keyClicks(
            self.ventana.usuario, "admin"
        )

        QTest.keyClicks(
            self.ventana.password, "0000"
        )

        QTest.mouseClick(
            self.ventana.boton,
            Qt.MouseButton.LeftButton
        )

        self.assertEqual(
            self.ventana.resultado.text(),
            "Credenciales incorrectas"
        )

    def test_password_oculta(self):
        self.assertEqual(
            self.ventana.password.echoMode(),
            QLineEdit.EchoMode.Password
        )