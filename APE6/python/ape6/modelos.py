"""Objetos de datos y validación de los parámetros compartidos con Java."""
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class ParametrosLCG:
    nombre: str
    semilla: int
    a: int
    c: int
    m: int

    def __post_init__(self):
        if not self.nombre or any(ch not in "abcdefghijklmnopqrstuvwxyz0123456789_-" for ch in self.nombre):
            raise ValueError("Nombre: use letras minúsculas, números, guion o guion bajo.")
        if any(type(v) is not int for v in (self.semilla, self.a, self.c, self.m)):
            raise ValueError("Los parámetros LCG deben ser enteros.")
        if not (2 <= self.m <= 2**53 and 0 <= self.semilla < self.m and 0 <= self.a < self.m and 0 <= self.c < self.m):
            raise ValueError("Se requiere 2 <= m <= 2^53 y 0 <= semilla, a, c < m.")
        # Java long debe reproducir la aritmética exacta de Python.
        if self.a * (self.m - 1) + self.c > 2**63 - 1:
            raise ValueError("a*(m-1)+c excede long de Java; reduzca los parámetros.")


def validar_diseno(n, intervalos, alpha):
    if type(n) is not int or type(intervalos) is not int or intervalos < 2 or n < 1:
        raise ValueError("n debe ser positivo e intervalos un entero >= 2.")
    if n / intervalos < 5:
        raise ValueError("Chi-cuadrado requiere frecuencia esperada n/k >= 5.")
    if not math.isfinite(alpha) or not 0 < alpha < 1:
        raise ValueError("alpha debe estar entre 0 y 1.")

