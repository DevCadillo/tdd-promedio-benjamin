import unittest

from evaluacion import promedio


class TestPromedio(unittest.TestCase):

    def test_promedio_de_tres_notas(self):
        self.assertEqual(promedio([60, 70, 53]), 61.0)

    def test_lista_vacia_lanza_error(self):
        with self.assertRaises(ValueError):
            promedio([])

    def test_nota_negativa_lanza_error(self):
        with self.assertRaises(ValueError):
            promedio([80, -5, 90])

    def test_nota_mayor_a_cien_lanza_error(self):
        with self.assertRaises(ValueError):
            promedio([80, 105, 90])


if __name__ == "__main__":
    unittest.main()