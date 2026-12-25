import unittest
from logica import (validar_producto, calcular_valor_stock)

class TestInventario(unittest.TestCase):
    def test_calculo_correcto(self):
        resultado = calcular_valor_stock(10, 5)
        self.assertEqual(resultado, 50)

    def test_stock_cero(self):
        resultado = calcular_valor_stock(15, 0)
        self.assertEqual(resultado, 0)

    def test_negativo(self):
        with self.assertRaises(ValueError):
            calcular_valor_stock(-10, 5)

    def test_nombre_vacio(self):
        with self.assertRaises(ValueError):
            validar_producto("", "10", 5)

    def test_producto_correcto(self):
        resultado = validar_producto(
            "Teclado", "25", "10"
        )
        self.assertEqual(resultado, ("Teclado", 25, 10))