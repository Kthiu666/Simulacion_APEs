"""Cálculo de estadísticas descriptivas y correlación para secuencias LCG."""

from __future__ import annotations

import math
from dataclasses import dataclass

from ..domain import ObservacionLCG

MEDIA_TEORICA_UNIFORME = 0.5
VARIANZA_TEORICA_UNIFORME = 1.0 / 12.0
DESVIACION_TEORICA_UNIFORME = math.sqrt(VARIANZA_TEORICA_UNIFORME)


@dataclass(frozen=True)
class ResumenEstadistico:
    """Métricas descriptivas de una secuencia normalizada U(0, 1)."""

    cantidad: int
    estados_unicos: int
    media: float
    varianza: float
    desviacion_estandar: float
    minimo: float
    maximo: float
    error_media: float
    error_varianza: float
    autocorrelacion_lag1: float


def calcular_estadisticas(secuencia: list[ObservacionLCG]) -> ResumenEstadistico:
    """Calcula estadísticas poblacionales y autocorrelación de orden 1."""
    if not secuencia:
        raise ValueError("No se pueden calcular estadísticas de una secuencia vacía.")

    n = len(secuencia)
    valores = [obs.uniforme for obs in secuencia]
    estados_unicos = len({obs.estado for obs in secuencia})

    media = sum(valores) / n
    varianza = sum((u - media) ** 2 for u in valores) / n
    desviacion = math.sqrt(varianza)
    minimo = min(valores)
    maximo = max(valores)

    autocorr = _calcular_autocorrelacion_lag1(valores, media)

    return ResumenEstadistico(
        cantidad=n,
        estados_unicos=estados_unicos,
        media=media,
        varianza=varianza,
        desviacion_estandar=desviacion,
        minimo=minimo,
        maximo=maximo,
        error_media=abs(media - MEDIA_TEORICA_UNIFORME),
        error_varianza=abs(varianza - VARIANZA_TEORICA_UNIFORME),
        autocorrelacion_lag1=autocorr,
    )


def calcular_correlacion(
    secuencia_a: list[ObservacionLCG],
    secuencia_b: list[ObservacionLCG],
) -> float:
    """Calcula el coeficiente de correlación de Pearson entre dos secuencias de igual tamaño."""
    if len(secuencia_a) != len(secuencia_b):
        raise ValueError("Las secuencias deben tener la misma longitud para calcular correlación.")
    if len(secuencia_a) < 2:
        return 0.0

    xs = [obs.uniforme for obs in secuencia_a]
    ys = [obs.uniforme for obs in secuencia_b]
    media_x = sum(xs) / len(xs)
    media_y = sum(ys) / len(ys)

    num = sum((x - media_x) * (y - media_y) for x, y in zip(xs, ys))
    den_x = math.sqrt(sum((x - media_x) ** 2 for x in xs))
    den_y = math.sqrt(sum((y - media_y) ** 2 for y in ys))
    if den_x == 0.0 or den_y == 0.0:
        return 0.0
    return num / (den_x * den_y)


def _calcular_autocorrelacion_lag1(valores: list[float], media: float) -> float:
    if len(valores) < 2:
        return 0.0
    xs = valores[:-1]
    ys = valores[1:]
    num = sum((x - media) * (y - media) for x, y in zip(xs, ys))
    den = sum((u - media) ** 2 for u in valores)
    if den == 0.0:
        return 0.0
    return num / den
