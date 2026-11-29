import unittest
from logica import validar_login

# Esto hereda de una clase padre que representa a unas pruebas automatizadas
class TestLogin(unittest.TestCase):
    def test_login_correcto(self):
        self.assertEqual(
            validar_login("admin", "1234"),
            "Acceso permitido"
        )

    def test_password_incorrect(self):
        self.assertEqual(
            validar_login("admin", "0000"),
            "Credenciales incorrectas"
        )

    def test_usuario_incorrecto(self):
        self.assertEqual(
            validar_login("pepe", "1234"),
            "Credenciales incorrectas"
        )

    def test_usuario_vacio(self):
        self.assertEqual(
            validar_login("", "1234"),
            "Los campos son obligatorios"
        )

    def test_password_vacia(self):
        self.assertEqual(
            validar_login("admin", ""),
            "Los campos son obligatorios"
        )

    def test_campos_vacios(self):
        self.assertEqual(
            validar_login("", ""),
            "Los campos son obligatorios"
        )

# Es el patron AAA

# Arrange -> Prepara los datos de entrada
# Act -> Ejecutar la funcionalidad
# Assert -> Comprueba el resultado obtenido

# assertEqual -> Comprobar el texto de un QLabel
# assertTrue -> Comprobar si un botón está habilitado
# assertFalse -> Comprobar si un campo está deshabilitado
# assertIn -> Comprobar el contenido de un mensaje
# assertIsNone -> Comprobar la ausencia de un valor
# assertRaises -> Comprobar excepciones