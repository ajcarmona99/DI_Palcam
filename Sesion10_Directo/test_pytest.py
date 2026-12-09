import pytest
from logica import calcular_descuento

@pytest.mark.parametrize(
    "precio, descuento, esperado",
[
    (100, 20, 80),
    (200, 50, 100),
    (100, 0, 100)
]
)

def test_calculos_correctos(
        precio, descuento, esperado
):
    assert calcular_descuento(
        precio, descuento
    ) == esperado

@pytest.mark.parametrize(
    "precio, descuento, mensaje",
    [
        (-100, 20, "El precio no puede ser negativo"),
        (100, -10, "Descuento no valido"),
        (100, 120, "Descuento no valido"),
        ("abc", 20, "Introduce valores numéricos"),
        ("", 20, "Introduce valores numéricos")
    ]
)

def test_calculos_incorrectos(
        precio, descuento, mensaje
):
    with pytest.raises(ValueError, match=mensaje):
        calcular_descuento(precio, descuento)