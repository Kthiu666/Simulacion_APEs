"""Definición y validación de parámetros del Generador Congruencial Lineal."""

from __future__ import annotations

from dataclasses import dataclass

MAX_LONG_JAVA = (1 << 63) - 1
MAX_EXACT_DOUBLE = 1 << 53


@dataclass(frozen=True)
class ParametrosLCG:
    """Parámetros inmutables del LCG: X_{n+1} = (a * X_n + c) mod m."""

    a: int
    c: int
    m: int
    semilla: int

    def __post_init__(self) -> None:
        if self.m <= 1:
            raise ValueError(f"El módulo m debe ser mayor que 1 (recibido: {self.m}).")
        if not (0 <= self.a < self.m):
            raise ValueError(f"El multiplicador a debe cumplir 0 <= a < m (recibido: {self.a}).")
        if not (0 <= self.c < self.m):
            raise ValueError(f"El incremento c debe cumplir 0 <= c < m (recibido: {self.c}).")
        if not (0 <= self.semilla < self.m):
            raise ValueError(
                f"La semilla X0 debe cumplir 0 <= semilla < m (recibido: {self.semilla})."
            )
        if self.m > MAX_EXACT_DOUBLE:
            raise ValueError(
                f"El módulo m={self.m} supera 2^53 y pierde exactitud al convertir a double."
            )
        if self.a * (self.m - 1) + self.c > MAX_LONG_JAVA:
            raise ValueError(
                "Los parámetros a*(m-1)+c desbordan un entero con signo de 64 bits (long en Java)."
            )

    def con_semilla(self, nueva_semilla: int) -> ParametrosLCG:
        """Devuelve una nueva instancia con los mismos (a, c, m) y distinta semilla."""
        return ParametrosLCG(a=self.a, c=self.c, m=self.m, semilla=nueva_semilla)
