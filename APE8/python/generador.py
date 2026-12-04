"""Responsabilidad: producir la fuente de números pseudoaleatorios."""
import numpy as np


class GeneradorUniformes:
    """Encapsula el generador y la semilla; entrega uniformes U(0,1)."""

    def __init__(self, semilla: int):
        self._rng = np.random.default_rng(semilla)

    def generar(self, n: int):
        """Devuelve un vector de n uniformes en (0,1)."""
        return self._rng.random(n)
