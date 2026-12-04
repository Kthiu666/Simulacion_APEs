"""Definición de los casos de aceptación-rechazo (densidad, propuesta, M y teoría)."""
from dataclasses import dataclass
from typing import Callable

import numpy as np

Densidad = Callable[[np.ndarray], np.ndarray]


@dataclass(frozen=True)
class Caso:
    """Parámetros de una distribución objetivo y de su propuesta."""

    nombre: str
    archivo: str
    f: Densidad
    g: Densidad
    M: float
    cdf: Densidad
    media: float
    var: float


CASOS = {
    "f(x)=2x": Caso(
        nombre="f(x)=2x",
        archivo="principal",
        f=lambda x: 2 * x,
        g=lambda x: np.ones_like(x),
        M=2.0,
        cdf=lambda x: x ** 2,
        media=2 / 3,
        var=1 / 18,
    ),
    "f(x)=3x^2": Caso(
        nombre="f(x)=3x^2",
        archivo="complementaria",
        f=lambda x: 3 * x ** 2,
        g=lambda x: np.ones_like(x),
        M=3.0,
        cdf=lambda x: x ** 3,
        media=3 / 4,
        var=3 / 80,
    ),
}
