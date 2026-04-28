"""
Controlador de fracciones.

Este módulo conecta la interfaz de usuario con el modelo de fracciones.
Recibe texto de entrada desde la vista, lo procesa usando el modelo,
y devuelve resultados formateados o mensajes de error.
"""

from models.fraction import Fraction, parse_fraction_list, sort_fractions


class FractionController:
    """
    Controlador para operaciones con fracciones.

    Esta clase maneja cálculos, comparaciones y operaciones de ordenamiento.
    No contiene código de interfaz gráfica.
    """

    def calculate(self, first_text: str, second_text: str, operator: str):
        """
        Realiza una operación aritmética entre dos fracciones.

        Args:
            first_text (str): Primera fracción ingresada por el usuario.
            second_text (str): Segunda fracción ingresada por el usuario.
            operator (str): Operador aritmético: "+", "-", "*" o "/".

        Returns:
            dict: Resultado de la operación o mensaje de error.
        """
        try:
            first_fraction = Fraction.from_string(first_text)
            second_fraction = Fraction.from_string(second_text)

            result = self._apply_operation(
                first_fraction,
                second_fraction,
                operator,
            )

            return {
                "success": True,
                "operation": (
                    f"{first_fraction} {operator} "
                    f"{second_fraction} = {result}"
                ),
                "result": str(result),
                "mixed_number": result.to_mixed_number(),
                "decimal": result.to_decimal(),
            }

        except ValueError as error:
            return {
                "success": False,
                "error": str(error),
            }

    def _apply_operation(
        self,
        first_fraction: Fraction,
        second_fraction: Fraction,
        operator: str,
    ):
        """
        Aplica la operación aritmética seleccionada.

        Args:
            first_fraction (Fraction): Objeto de la primera fracción.
            second_fraction (Fraction): Objeto de la segunda fracción.
            operator (str): Operador aritmético.

        Returns:
            Fraction: Resultado de la operación.

        Raises:
            ValueError: Si el operador es inválido.
        """
        if operator == "+":
            return first_fraction.add(second_fraction)

        if operator == "-":
            return first_fraction.subtract(second_fraction)

        if operator == "*":
            return first_fraction.multiply(second_fraction)

        if operator == "/":
            return first_fraction.divide(second_fraction)

        raise ValueError("Operador inválido.")

    def compare(self, first_text: str, second_text: str):
        """
        Compara dos fracciones.

        Args:
            first_text (str): Primera fracción ingresada por el usuario.
            second_text (str): Segunda fracción ingresada por el usuario.

        Returns:
            dict: Resultado de la comparación o mensaje de error.
        """
        try:
            first_fraction = Fraction.from_string(first_text)
            second_fraction = Fraction.from_string(second_text)

            if first_fraction == second_fraction:
                message = f"{first_fraction} es igual a {second_fraction}"
            elif first_fraction > second_fraction:
                message = f"{first_fraction} es mayor que {second_fraction}"
            else:
                message = f"{first_fraction} es menor que {second_fraction}"

            return {
                "success": True,
                "result": message,
            }

        except ValueError as error:
            return {
                "success": False,
                "error": str(error),
            }

    def order_fractions(self, text: str, descending: bool = False):
        """
        Ordena múltiples fracciones.

        Args:
            text (str): Fracciones separadas por comas.
            descending (bool): Si es True, ordena de mayor a menor.

        Returns:
            dict: Fracciones ordenadas o mensaje de error.
        """
        try:
            fractions = parse_fraction_list(text)
            ordered_fractions = sort_fractions(
                fractions,
                reverse=descending,
            )

            ordered_text = ", ".join(str(fraction) for fraction in ordered_fractions)

            return {
                "success": True,
                "result": ordered_text,
            }

        except ValueError as error:
            return {
                "success": False,
                "error": str(error),
            }