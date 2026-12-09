import unittest

from logica import calcular_descuento

class TestDescuentos(unittest.TestCase):
    def test_descuento_normal(self):
        self.assertEqual(calcular_descuento(100, 20), 80)

    def test_descuento_mitad(self):
        self.assertEqual(calcular_descuento(200, 50), 100)

    def test_sin_descuento(self):
        self.assertEqual(calcular_descuento(100, 0), 100)

    def test_precio_negativo(self):
        with self.assertRaises(ValueError): calcular_descuento(-100, 20)

    def test_descuento_negativo(self):
        with self.assertRaises(ValueError): calcular_descuento(100, -10)

    def test_descuento_superior_a_100(self):
        with self.assertRaises(ValueError): calcular_descuento(100, 120)

    def test_texto_invalido(self):
        with self.assertRaises(ValueError) : calcular_descuento("abc", 20)

    def test_campo_vacio(self):
        with self.assertRaises(ValueError): calcular_descuento("", 20)
if __name__ == "__main__":
    unittest.main()