"""Comparación entre secuencias Python/Java y entre distintas semillas."""

from __future__ import annotations

from dataclasses import dataclass

from ..domain import ObservacionLCG
from .estadisticas import ResumenEstadistico, calcular_correlacion, calcular_estadisticas


@dataclass(frozen=True)
class FilaComparacionLenguajes:
    """Comparación fila por fila de una observación en Python y Java."""

    indice: int
    estado_python: int
    estado_java: int
    uniforme_python: float
    uniforme_java: float
    diferencia_absoluta: float
    coincide_exacto: bool


@dataclass(frozen=True)
class ResultadoComparacionLenguajes:
    """Resultado global de comparar Python contra Java para una semilla."""

    semilla: int
    total_comparados: int
    coincidencias_estados: int
    coincidencias_uniformes: int
    diferencia_maxima: float
    primeras_observaciones: list[FilaComparacionLenguajes]

    @property
    def es_equivalente(self) -> bool:
        return (
            self.coincidencias_estados == self.total_comparados
            and self.coincidencias_uniformes == self.total_comparados
        )


@dataclass(frozen=True)
class ResultadoComparacionSemillas:
    """Comparación estadística y de divergencia entre dos semillas distintas."""

    semilla_a: int
    semilla_b: int
    estadisticas_a: ResumenEstadistico
    estadisticas_b: ResumenEstadistico
    coincidencias_en_misma_posicion: int
    correlacion_pearson: float
    diferencia_medias: float
    diferencia_varianzas: float


def comparar_python_java(
    semilla: int,
    secuencia_python: list[ObservacionLCG],
    secuencia_java: list[ObservacionLCG],
    cantidad_detalle: int = 20,
) -> ResultadoComparacionLenguajes:
    """Verifica equivalencia exacta entre Python y Java y arma la tabla inicial."""
    if len(secuencia_python) != len(secuencia_java):
        raise ValueError(
            f"Longitudes distintas entre Python ({len(secuencia_python)}) y Java ({len(secuencia_java)})."
        )

    coincidencias_estados = 0
    coincidencias_uniformes = 0
    diferencia_maxima = 0.0
    primeras: list[FilaComparacionLenguajes] = []

    for obs_py, obs_java in zip(secuencia_python, secuencia_java):
        mismo_estado = obs_py.estado == obs_java.estado
        diff = abs(obs_py.uniforme - obs_java.uniforme)
        mismo_uniforme = diff == 0.0

        if mismo_estado:
            coincidencias_estados += 1
        if mismo_uniforme:
            coincidencias_uniformes += 1
        if diff > diferencia_maxima:
            diferencia_maxima = diff

        if obs_py.indice <= cantidad_detalle:
            primeras.append(
                FilaComparacionLenguajes(
                    indice=obs_py.indice,
                    estado_python=obs_py.estado,
                    estado_java=obs_java.estado,
                    uniforme_python=obs_py.uniforme,
                    uniforme_java=obs_java.uniforme,
                    diferencia_absoluta=diff,
                    coincide_exacto=mismo_estado and mismo_uniforme,
                )
            )

    return ResultadoComparacionLenguajes(
        semilla=semilla,
        total_comparados=len(secuencia_python),
        coincidencias_estados=coincidencias_estados,
        coincidencias_uniformes=coincidencias_uniformes,
        diferencia_maxima=diferencia_maxima,
        primeras_observaciones=primeras,
    )


def comparar_semillas(
    semilla_a: int,
    secuencia_a: list[ObservacionLCG],
    semilla_b: int,
    secuencia_b: list[ObservacionLCG],
) -> ResultadoComparacionSemillas:
    """Compara las propiedades estadísticas y la divergencia entre dos semillas."""
    est_a = calcular_estadisticas(secuencia_a)
    est_b = calcular_estadisticas(secuencia_b)
    coincidencias = sum(1 for a, b in zip(secuencia_a, secuencia_b) if a.estado == b.estado)
    correlacion = calcular_correlacion(secuencia_a, secuencia_b)

    return ResultadoComparacionSemillas(
        semilla_a=semilla_a,
        semilla_b=semilla_b,
        estadisticas_a=est_a,
        estadisticas_b=est_b,
        coincidencias_en_misma_posicion=coincidencias,
        correlacion_pearson=correlacion,
        diferencia_medias=abs(est_a.media - est_b.media),
        diferencia_varianzas=abs(est_a.varianza - est_b.varianza),
    )
