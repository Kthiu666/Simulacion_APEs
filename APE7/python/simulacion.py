"""Modelo geométrico: genera puntos y cuenta la pertenencia al círculo."""

from generador import GeneradorLCG


def contar_dentro(n: int, semilla: int) -> int:
    """Genera n puntos en [-1, 1)^2 sin almacenarlos: memoria O(1)."""
    if n <= 0:
        raise ValueError("El número de puntos debe ser positivo.")
    generador = GeneradorLCG(semilla)
    dentro = 0
    for _ in range(n):
        x = 2.0 * generador.siguiente() - 1.0
        y = 2.0 * generador.siguiente() - 1.0
        if x * x + y * y <= 1.0:
            dentro += 1
    return dentro
