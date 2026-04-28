"""
Pruebas unitarias para el proyecto de calculadora de fracciones.

Estas pruebas verifican el comportamiento correcto del modelo Fraction
y del FractionController.
"""

import unittest

from controllers.fraction_controller import FractionController
from models.fraction import Fraction, parse_fraction_list, sort_fractions


class TestFractionModel(unittest.TestCase):
    """Pruebas para el modelo Fraction."""

    def test_fraction_is_simplified(self):
        """Prueba que una fracción se simplifica automáticamente."""
        fraction = Fraction(2, 4)

        self.assertEqual(str(fraction), "1/2")

    def test_fraction_with_negative_denominator(self):
        """Prueba que el signo negativo se mueve al numerador."""
        fraction = Fraction(1, -2)

        self.assertEqual(str(fraction), "-1/2")

    def test_denominator_cannot_be_zero(self):
        """Prueba que un denominador igual a cero lanza un error."""
        with self.assertRaises(ValueError):
            Fraction(5, 0)

    def test_add_fractions(self):
        """Prueba la suma de fracciones."""
        first_fraction = Fraction.from_string("1/2")
        second_fraction = Fraction.from_string("3/4")

        result = first_fraction.add(second_fraction)

        self.assertEqual(str(result), "5/4")

    def test_subtract_fractions(self):
        """Prueba la resta de fracciones."""
        first_fraction = Fraction.from_string("5/6")
        second_fraction = Fraction.from_string("1/3")

        result = first_fraction.subtract(second_fraction)

        self.assertEqual(str(result), "1/2")

    def test_multiply_fractions(self):
        """Prueba la multiplicación de fracciones."""
        first_fraction = Fraction.from_string("2/5")
        second_fraction = Fraction.from_string("4/7")

        result = first_fraction.multiply(second_fraction)

        self.assertEqual(str(result), "8/35")

    def test_divide_fractions(self):
        """Prueba la división de fracciones."""
        first_fraction = Fraction.from_string("8/9")
        second_fraction = Fraction.from_string("2/3")

        result = first_fraction.divide(second_fraction)

        self.assertEqual(str(result), "4/3")

    def test_division_by_zero_fraction(self):
        """Prueba que dividir por una fracción de valor cero lanza un error."""
        first_fraction = Fraction.from_string("1/2")
        second_fraction = Fraction.from_string("0/3")

        with self.assertRaises(ValueError):
            first_fraction.divide(second_fraction)

    def test_fraction_from_integer(self):
        """Prueba que un número entero puede convertirse en fracción."""
        fraction = Fraction.from_string("5")

        self.assertEqual(str(fraction), "5")

    def test_invalid_fraction_format(self):
        """Prueba que un formato de fracción inválido lanza un error."""
        with self.assertRaises(ValueError):
            Fraction.from_string("hello")

    def test_parse_fraction_list(self):
        """Prueba la conversión de texto a una lista de fracciones."""
        fractions = parse_fraction_list("1/2, 3/4, 2/3")

        self.assertEqual(len(fractions), 3)
        self.assertEqual(str(fractions[0]), "1/2")
        self.assertEqual(str(fractions[1]), "3/4")
        self.assertEqual(str(fractions[2]), "2/3")

    def test_sort_fractions_ascending(self):
        """Prueba el ordenamiento de fracciones de menor a mayor."""
        fractions = parse_fraction_list("3/4, 1/2, 5/6, 2/3")
        ordered_fractions = sort_fractions(fractions)

        result = ", ".join(str(fraction) for fraction in ordered_fractions)

        self.assertEqual(result, "1/2, 2/3, 3/4, 5/6")

    def test_sort_fractions_descending(self):
        """Prueba el ordenamiento de fracciones de mayor a menor."""
        fractions = parse_fraction_list("3/4, 1/2, 5/6, 2/3")
        ordered_fractions = sort_fractions(fractions, reverse=True)

        result = ", ".join(str(fraction) for fraction in ordered_fractions)

        self.assertEqual(result, "5/6, 3/4, 2/3, 1/2")


class TestFractionController(unittest.TestCase):
    """Pruebas para el FractionController."""

    def setUp(self):
        """Crea el controlador antes de cada prueba."""
        self.controller = FractionController()

    def test_controller_addition(self):
        """Prueba la suma usando el controlador."""
        response = self.controller.calculate("1/2", "3/4", "+")

        self.assertTrue(response["success"])
        self.assertEqual(response["result"], "5/4")

    def test_controller_subtraction(self):
        """Prueba la resta usando el controlador."""
        response = self.controller.calculate("5/6", "1/3", "-")

        self.assertTrue(response["success"])
        self.assertEqual(response["result"], "1/2")

    def test_controller_multiplication(self):
        """Prueba la multiplicación usando el controlador."""
        response = self.controller.calculate("2/5", "4/7", "*")

        self.assertTrue(response["success"])
        self.assertEqual(response["result"], "8/35")

    def test_controller_division(self):
        """Prueba la división usando el controlador."""
        response = self.controller.calculate("8/9", "2/3", "/")

        self.assertTrue(response["success"])
        self.assertEqual(response["result"], "4/3")

    def test_controller_invalid_fraction(self):
        """Prueba una entrada inválida usando el controlador."""
        response = self.controller.calculate("abc", "1/2", "+")

        self.assertFalse(response["success"])

    def test_controller_compare_equal_fractions(self):
        """Prueba la comparación de fracciones iguales."""
        response = self.controller.compare("1/2", "2/4")

        self.assertTrue(response["success"])
        self.assertIn("equal", response["result"])

    def test_controller_sort_ascending(self):
        """Prueba el ordenamiento ascendente usando el controlador."""
        response = self.controller.order_fractions(
            "3/4, 1/2, 5/6, 2/3"
        )

        self.assertTrue(response["success"])
        self.assertEqual(response["result"], "1/2, 2/3, 3/4, 5/6")

    def test_controller_sort_descending(self):
        """Prueba el ordenamiento descendente usando el controlador."""
        response = self.controller.order_fractions(
            "3/4, 1/2, 5/6, 2/3",
            descending=True,
        )

        self.assertTrue(response["success"])
        self.assertEqual(response["result"], "5/6, 3/4, 2/3, 1/2")


if __name__ == "__main__":
    unittest.main()