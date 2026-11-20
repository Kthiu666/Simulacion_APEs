"""Generador congruencial lineal de 32 bits, idéntico al de Java."""

MODULO = 1 << 32
MULTIPLICADOR = 1664525
INCREMENTO = 1013904223


class GeneradorLCG:
    """Estado de 32 bits; se divide por 2**32 para obtener U en [0, 1)."""

    def __init__(self, semilla: int):
        if not 0 <= semilla < MODULO:
            raise ValueError("La semilla debe estar entre 0 y 4294967295.")
        self.estado = semilla

    def siguiente(self) -> float:
        self.estado = (MULTIPLICADOR * self.estado + INCREMENTO) % MODULO
        return self.estado / MODULO
