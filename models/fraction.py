"""
Modelo de fracción.

Este módulo contiene la clase Fraction y funciones auxiliares utilizadas para
realizar operaciones aritméticas, comparaciones, simplificación, análisis
y ordenamiento de números racionales.
"""


class Fraction:                                                                 # Se define la clase que representa una fracción matemática
    """
    Representa una fracción matemática.

    Una fracción está compuesta por un numerador y un denominador.
    La fracción se simplifica automáticamente al momento de crearse.
    """

    def __init__(self, numerator: int, denominator: int = 1):                  # Constructor: se ejecuta automáticamente al crear un objeto Fraction
        """
        Inicializa un objeto Fraction.

        Args:
            numerator (int): El numerador de la fracción.
            denominator (int): El denominador de la fracción.

        Raises:
            ValueError: Si el denominador es cero.
        """
        if denominator == 0:                                                    # Una fracción con denominador 0 es matemáticamente imposible (ej: 1/0 no existe)
            raise ValueError("El denominador no puede ser cero.")               # Se lanza un error para detener la ejecución y avisar al usuario

        self.numerator = numerator                                              # Se guarda el numerador como atributo del objeto para usarlo en otros métodos
        self.denominator = denominator                                          # Se guarda el denominador como atributo del objeto para usarlo en otros métodos

        self.simplify()                                                         # Se simplifica la fracción apenas se crea, así 4/8 queda como 1/2 automáticamente

    def simplify(self):                                                         # Método que reduce la fracción a su expresión mínima
        """
        Simplifica la fracción usando el máximo común divisor.

        También asegura que el denominador siempre sea positivo.
        """
        divisor = self.gcd(abs(self.numerator), abs(self.denominator))         # Se calcula el MCD con valores absolutos porque el MCD siempre es positivo

        self.numerator = self.numerator // divisor                              # Se divide el numerador entre el MCD para reducirlo; // es división entera (sin decimales)
        self.denominator = self.denominator // divisor                          # Se divide el denominador entre el MCD; el resultado siempre es exacto

        if self.denominator < 0:                                                # Si el denominador quedó negativo (ej: 3/-4), hay que corregir el signo
            self.numerator = self.numerator * -1                                # Se invierte el signo del numerador para pasarlo al lugar correcto
            self.denominator = self.denominator * -1                            # Se invierte el signo del denominador para que siempre sea positivo

    @staticmethod                                                               # Indica que este método no necesita acceder al objeto (self), es una función de utilidad
    def gcd(first_number: int, second_number: int) -> int:                     # Calcula el Máximo Común Divisor de dos números enteros
        """
        Calcula el máximo común divisor usando el algoritmo de Euclides.

        Args:
            first_number (int): Primer número entero.
            second_number (int): Segundo número entero.

        Returns:
            int: El máximo común divisor.
        """
        while second_number != 0:                                               # El algoritmo de Euclides se repite mientras el segundo número no sea cero
            first_number, second_number = (                                     # Intercambio simultáneo de valores sin necesitar una variable temporal
                second_number,                                                  # first_number toma el valor de second_number en este paso
                first_number % second_number,                                   # second_number toma el resto de dividir first_number entre second_number
            )                                                                   # Ejemplo: gcd(12,8) → (8, 4) → (4, 0) → sale del while con MCD=4

        if first_number == 0:                                                   # Caso borde: si ambos números eran 0, el MCD es indefinido
            return 1                                                             # Se retorna 1 para evitar división por cero en simplify()

        return first_number                                                     # Al salir del while, first_number contiene el MCD encontrado

    @staticmethod                                                               # También es función de utilidad sin acceso al objeto
    def from_string(text: str):                                                 # Método que convierte texto del usuario ("3/4", "8") en un objeto Fraction
        """
        Crea un objeto Fraction a partir de una cadena de texto.

        Formatos aceptados:
            "3/4"
            "-5/2"
            "8"

        Args:
            text (str): Texto ingresado por el usuario.

        Returns:
            Fraction: Un objeto Fraction.

        Raises:
            ValueError: Si el texto tiene un formato inválido.
        """
        text = text.strip()                                                     # strip() elimina espacios al inicio y al final para que " 3/4 " funcione igual que "3/4"

        if text == "":                                                          # Si después de quitar espacios el texto está vacío, no hay fracción que leer
            raise ValueError("Fracción vacía.")                                 # Se avisa al usuario que ingresó algo en blanco

        if "/" in text:                                                         # Si el texto contiene "/" se asume formato fracción (ej: "3/4")
            return Fraction._from_fraction_format(text)                         # Se delega el procesamiento al método especializado en formato fracción

        return Fraction._from_integer_format(text)                              # Si no tiene "/" se trata como entero (ej: "8" equivale a la fracción 8/1)

    @staticmethod                                                               # Función de utilidad interna para procesar texto en formato "a/b"
    def _from_fraction_format(text: str):                                       # El guión bajo al inicio indica que es de uso interno, no para llamar desde fuera
        """
        Convierte un texto en formato numerador/denominador a una Fraction.

        Args:
            text (str): Texto de la fracción.

        Returns:
            Fraction: Un objeto Fraction.

        Raises:
            ValueError: Si el formato es inválido.
        """
        parts = text.split("/")                                                 # split("/") corta el texto en el símbolo "/" y devuelve una lista; "3/4" → ["3","4"]

        if len(parts) != 2:                                                     # Una fracción válida tiene exactamente dos partes; "3/4/5" tendría 3 y sería inválido
            raise ValueError("Formato de fracción inválido.")                   # Se informa que el texto no tiene el formato esperado

        numerator_text = parts[0].strip()                                       # Se extrae la primera parte (numerador) y se le quitan espacios extra
        denominator_text = parts[1].strip()                                     # Se extrae la segunda parte (denominador) y se le quitan espacios extra

        if numerator_text == "" or denominator_text == "":                      # Si alguna parte quedó vacía (ej: "/4" o "3/"), el formato es inválido
            raise ValueError("Formato de fracción inválido.")                   # Se avisa que falta el numerador o el denominador

        try:                                                                    # Se intenta convertir ambas partes a números enteros
            numerator = int(numerator_text)                                     # int() convierte el texto "3" al número entero 3
            denominator = int(denominator_text)                                 # int() convierte el texto "4" al número entero 4
        except ValueError as error:                                             # Si el texto no es un número (ej: "a/b"), int() lanza un ValueError que se captura aquí
            raise ValueError(                                                   # Se relanza el error con un mensaje más claro y útil para el usuario
                "El numerador y el denominador deben ser números enteros."
            ) from error                                                        # "from error" preserva el error original para facilitar el diagnóstico

        return Fraction(numerator, denominator)                                 # Se crea y retorna la fracción; el constructor validará cero y simplificará

    @staticmethod                                                               # Función de utilidad interna para procesar texto en formato entero
    def _from_integer_format(text: str):                                        # Maneja el caso donde el usuario escribe solo un número como "8"
        """
        Convierte un texto entero en una Fraction.

        Ejemplo:
            "5" se convierte en 5/1.

        Args:
            text (str): Texto entero.

        Returns:
            Fraction: Un objeto Fraction.

        Raises:
            ValueError: Si el texto no es un número entero.
        """
        try:                                                                    # Se intenta convertir el texto a un número entero
            numerator = int(text)                                               # int() convierte "8" al número 8; si el texto no es número lanza ValueError
        except ValueError as error:                                             # Se captura el error si el texto era inválido (ej: "abc")
            raise ValueError("Formato de fracción inválido.") from error        # Se relanza con mensaje claro indicando que el formato no es válido

        return Fraction(numerator, 1)                                           # Un entero N es equivalente a N/1; se pasa 1 como denominador

    def add(self, other):                                                       # Método que suma esta fracción con otra y devuelve el resultado
        """
        Suma esta fracción con otra fracción.

        Args:
            other (Fraction): La otra fracción.

        Returns:
            Fraction: El resultado de la suma.
        """
        numerator = (                                                           # Se calcula el numerador resultante de la suma usando la fórmula a/b + c/d = (a*d + c*b) / (b*d)
            self.numerator * other.denominator                                  # a*d: numerador propio multiplicado por el denominador del otro
            + other.numerator * self.denominator                                # + c*b: numerador del otro multiplicado por el denominador propio
        )
        denominator = self.denominator * other.denominator                     # b*d: el nuevo denominador es el producto de ambos denominadores

        return Fraction(numerator, denominator)                                 # Se crea la fracción resultado; el constructor simplifica automáticamente (ej: 2/4 → 1/2)

    def subtract(self, other):                                                  # Método que resta otra fracción de esta y devuelve el resultado
        """
        Resta otra fracción de esta fracción.

        Args:
            other (Fraction): La otra fracción.

        Returns:
            Fraction: El resultado de la resta.
        """
        numerator = (                                                           # Se calcula el numerador usando la fórmula a/b - c/d = (a*d - c*b) / (b*d)
            self.numerator * other.denominator                                  # a*d: numerador propio por denominador del otro
            - other.numerator * self.denominator                                # - c*b: se resta el numerador del otro por el denominador propio
        )
        denominator = self.denominator * other.denominator                     # b*d: el denominador resultante es el producto de ambos denominadores

        return Fraction(numerator, denominator)                                 # Se devuelve la fracción simplificada con el resultado de la resta

    def multiply(self, other):                                                  # Método que multiplica esta fracción por otra y devuelve el resultado
        """
        Multiplica esta fracción por otra fracción.

        Args:
            other (Fraction): La otra fracción.

        Returns:
            Fraction: El resultado de la multiplicación.
        """
        numerator = self.numerator * other.numerator                           # a*c: en la multiplicación se multiplican numerador con numerador directamente
        denominator = self.denominator * other.denominator                     # b*d: se multiplican denominador con denominador directamente

        return Fraction(numerator, denominator)                                 # Se retorna la fracción resultado ya simplificada (ej: 6/12 → 1/2)

    def divide(self, other):                                                    # Método que divide esta fracción entre otra y devuelve el resultado
        """
        Divide esta fracción entre otra fracción.

        Args:
            other (Fraction): La otra fracción.

        Returns:
            Fraction: El resultado de la división.

        Raises:
            ValueError: Si la otra fracción es cero.
        """
        if other.numerator == 0:                                                # Dividir entre cero es imposible; una fracción es cero cuando su numerador es 0
            raise ValueError("No se puede dividir entre cero.")                 # Se detiene la operación y se avisa del error matemático

        numerator = self.numerator * other.denominator                         # a*d: dividir es multiplicar por el inverso, entonces a/b ÷ c/d = (a*d) / (b*c)
        denominator = self.denominator * other.numerator                       # b*c: se cruzan los valores (denominador propio con numerador del otro)

        return Fraction(numerator, denominator)                                 # Se retorna la fracción resultado de la división, ya simplificada

    def to_decimal(self):                                                       # Método que convierte la fracción a su valor decimal equivalente
        """
        Convierte la fracción a formato decimal.

        Returns:
            float: Valor decimal de la fracción.
        """
        return self.numerator / self.denominator                               # El operador / (no //) devuelve float con decimales; ej: 1/4 → 0.25

    def to_mixed_number(self):                                                  # Método que convierte fracción impropia a número mixto (ej: 5/4 → "1 1/4")
        """
        Convierte una fracción impropia a formato de número mixto.

        Ejemplo:
            5/4 se convierte en 1 1/4.

        Returns:
            str: Representación como número mixto.
        """
        if abs(self.numerator) < self.denominator:                             # Si el numerador es menor que el denominador, la fracción ya es propia (ej: 3/4)
            return str(self)                                                    # Una fracción propia no tiene parte entera, se devuelve tal como está

        whole_part = self.numerator // self.denominator                        # // es división entera: obtiene cuántas veces cabe el denominador en el numerador
                                                                               # Ej: 7 // 3 = 2 (la parte entera del número mixto)
        remainder = abs(self.numerator % self.denominator)                     # % es el operador módulo: da el resto de la división entera
                                                                               # abs() asegura que el resto siempre sea positivo; ej: 7 % 3 = 1

        if remainder == 0:                                                      # Si el resto es 0, la fracción es exactamente un entero (ej: 6/3 = 2 exacto)
            return str(whole_part)                                              # Se devuelve solo el entero, sin mostrar "0/3" innecesariamente

        return f"{whole_part} {remainder}/{self.denominator}"                  # Se arma el texto del número mixto: "parte_entera resto/denominador" → ej: "1 1/4"

    def __str__(self):                                                          # Método especial que Python usa cuando se llama str() o print() sobre la fracción
        """
        Retorna la fracción como texto.

        Returns:
            str: Fracción en formato legible.
        """
        if self.denominator == 1:                                               # Si el denominador es 1, la fracción es simplemente un entero (ej: 5/1 = 5)
            return str(self.numerator)                                          # Se devuelve solo el número, sin mostrar "/1"

        return f"{self.numerator}/{self.denominator}"                           # En cualquier otro caso se devuelve en formato "numerador/denominador" → ej: "3/4"

    def __eq__(self, other):                                                    # Método especial que Python usa cuando se compara con == entre dos fracciones
        """
        Verifica si dos fracciones son iguales.

        Args:
            other (Fraction): La otra fracción.

        Returns:
            bool: True si ambas fracciones son iguales.
        """
        return (                                                                # Devuelve True solo si ambas condiciones se cumplen al mismo tiempo
            self.numerator == other.numerator                                   # Los numeradores deben ser iguales (funciona porque ya están simplificados)
            and self.denominator == other.denominator                           # Los denominadores también deben ser iguales; sin simplificar 1/2 y 2/4 fallarían
        )

    def __lt__(self, other):                                                    # Método especial que Python usa para el operador < (less than = menor que)
        """
        Verifica si esta fracción es menor que otra fracción.

        Args:
            other (Fraction): La otra fracción.

        Returns:
            bool: True si esta fracción es menor que la otra.
        """
        return (                                                                # Comparación en cruz: a/b < c/d ↔ a*d < c*b (evita convertir a decimal para mayor precisión)
            self.numerator * other.denominator                                  # a*d: numerador propio por denominador del otro (lado izquierdo de la comparación)
            < other.numerator * self.denominator                                # c*b: numerador del otro por denominador propio (lado derecho de la comparación)
        )                                                                       # Ejemplo: 1/3 < 1/2 → 1*2 < 1*3 → 2 < 3 → True

    def __le__(self, other):                                                    # Método especial para el operador <= (menor o igual que)
        """
        Verifica si esta fracción es menor o igual que otra fracción.

        Args:
            other (Fraction): La otra fracción.

        Returns:
            bool: True si esta fracción es menor o igual que la otra.
        """
        return self == other or self < other                                    # Es menor o igual si son iguales (==) O si es estrictamente menor (<); reutiliza __eq__ y __lt__

    def __gt__(self, other):                                                    # Método especial para el operador > (mayor que)
        """
        Verifica si esta fracción es mayor que otra fracción.

        Args:
            other (Fraction): La otra fracción.

        Returns:
            bool: True si esta fracción es mayor que la otra.
        """
        return not self.__le__(other)                                           # Mayor que es exactamente lo contrario de menor o igual; se niega __le__ con not

    def __ge__(self, other):                                                    # Método especial para el operador >= (mayor o igual que)
        """
        Verifica si esta fracción es mayor o igual que otra fracción.

        Args:
            other (Fraction): La otra fracción.

        Returns:
            bool: True si esta fracción es mayor o igual que la otra.
        """
        return not self.__lt__(other)                                           # Mayor o igual es exactamente lo contrario de menor que; se niega __lt__ con not


def parse_fraction_list(text: str):                                             # Función que convierte un texto con varias fracciones separadas por comas en una lista
    """
    Convierte un texto separado por comas en una lista de fracciones.

    Ejemplo:
        "1/2, 3/4, 2/3"

    Args:
        text (str): Texto que contiene varias fracciones.

    Returns:
        list: Lista de objetos Fraction.

    Raises:
        ValueError: Si la entrada está vacía o contiene fracciones inválidas.
    """
    if text.strip() == "":                                                      # strip() quita espacios; si el resultado está vacío, el usuario no ingresó nada útil
        raise ValueError("Debes ingresar al menos una fracción.")               # Se avisa que se necesita al menos una fracción para ordenar

    parts = text.split(",")                                                     # split(",") corta el texto en cada coma y devuelve una lista de strings
                                                                               # Ejemplo: "1/2, 3/4" → ["1/2", " 3/4"]

    fractions = []                                                              # Se crea una lista vacía donde se irán guardando los objetos Fraction

    for part in parts:                                                          # Se recorre cada fragmento de texto de la lista
        fraction = Fraction.from_string(part)                                  # Se convierte el texto a un objeto Fraction; from_string() quita espacios con strip()
        fractions.append(fraction)                                              # Se agrega la fracción creada al final de la lista

    return fractions                                                            # Se devuelve la lista completa de objetos Fraction ya construidos


def sort_fractions(fractions, reverse: bool = False):                           # Función que ordena una lista de fracciones de menor a mayor (o al revés)
    """
    Ordena una lista de fracciones.

    Args:
        fractions (list): Lista de objetos Fraction.
        reverse (bool): Si es True, ordena de mayor a menor.

    Returns:
        list: Lista ordenada de fracciones.
    """
    return sorted(fractions, reverse=reverse)                                  # sorted() devuelve una nueva lista ordenada sin modificar la original
                                                                               # Usa los métodos __lt__, __le__, etc. definidos en Fraction para comparar
                                                                               # reverse=True invierte el orden: de mayor a menor; False es de menor a mayor