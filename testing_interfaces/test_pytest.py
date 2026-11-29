from logica import validar_login
import pytest

# Voy a parametrizar todas las pruebas porque son funciones muy parecidas
@pytest.mark.parametrize(
    "usuario, password, esperado",
    [
        ("admin", "1234", "Acceso permitido"),
        ("admin", "0000", "Credenciales incorrectas"),
        ("pepe", "1234", "Credenciales incorrectas"),
        ("", "1234", "Los campos son obligatorios"),
        ("admin", "", "Los campos son obligatorios"),
        ("", "", "Los campos son obligatorios")
    ]
)

def test_validar_login(usuario, password, esperado):
    resultado = validar_login(usuario, password)
    assert resultado == esperado

# La principal diferencia que observamos es que putest permite escribir pruebas sin necesidad de crear clases
# Esta técnia es especialmente útil cuando trabajamos con formularios, validaciones, calculadorass y campos de entrada.