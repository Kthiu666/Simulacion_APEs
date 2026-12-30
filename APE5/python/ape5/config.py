"""Configuración central de parámetros, escenarios de período y rutas de APE 5."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .domain import ParametrosLCG

RAIZ_PROYECTO = Path(__file__).resolve().parents[2]
DIR_JAVA_SRC = RAIZ_PROYECTO / "java" / "src"
DIR_JAVA_BUILD = RAIZ_PROYECTO / "java" / "build"
DIR_RESULTADOS = RAIZ_PROYECTO / "resultados"
DIR_GRAFICAS = RAIZ_PROYECTO / "graficas"

# Parámetros exigidos por la guía de la Práctica 05
A_DEFECTO = 1664525
C_DEFECTO = 1013904223
M_DEFECTO = 2**32  # 4294967296
SEMILLA_PRINCIPAL = 12345
SEMILLA_ALTERNATIVA = 54321
CANTIDAD_VALORES = 10_000
CANTIDAD_COMPARACION_INICIAL = 20


@dataclass(frozen=True)
class CasoEstudioPeriodo:
    """Escenario para analizar el período teórico y empírico según sus parámetros."""

    nombre: str
    descripcion: str
    parametros: ParametrosLCG
    max_pasos_busqueda: int


def parametros_principales(semilla: int = SEMILLA_PRINCIPAL) -> ParametrosLCG:
    """Construye los parámetros estándar de la práctica."""
    return ParametrosLCG(a=A_DEFECTO, c=C_DEFECTO, m=M_DEFECTO, semilla=semilla)


def casos_estudio_periodo(
    parametros_base: ParametrosLCG,
    cantidad_muestra: int = CANTIDAD_VALORES,
) -> list[CasoEstudioPeriodo]:
    """Define el generador principal y casos ilustrativos para contrastar períodos."""
    return [
        CasoEstudioPeriodo(
            nombre="lcg_principal",
            descripcion="Parámetros de la guía (Numerical Recipes, período completo 2^32)",
            parametros=parametros_base,
            max_pasos_busqueda=cantidad_muestra,
        ),
        CasoEstudioPeriodo(
            nombre="completo_modulo_pequeno",
            descripcion="Módulo pequeño que cumple Hull-Dobell (período completo = 64)",
            parametros=ParametrosLCG(a=5, c=3, m=64, semilla=1),
            max_pasos_busqueda=200,
        ),
        CasoEstudioPeriodo(
            nombre="sin_incremento_c_cero",
            descripcion="Parámetro inadecuado: c = 0 con m potencia de 2 (período reducido = 16)",
            parametros=ParametrosLCG(a=5, c=0, m=64, semilla=1),
            max_pasos_busqueda=200,
        ),
        CasoEstudioPeriodo(
            nombre="violacion_mcd_y_multiplo4",
            descripcion="Parámetros inadecuados: gcd(c, m) != 1 y 4 no divide a (a-1)",
            parametros=ParametrosLCG(a=2, c=4, m=64, semilla=1),
            max_pasos_busqueda=200,
        ),
        CasoEstudioPeriodo(
            nombre="colapso_a_cero",
            descripcion="Parámetros degenerados: converge rápidamente al punto fijo 0",
            parametros=ParametrosLCG(a=4, c=0, m=64, semilla=3),
            max_pasos_busqueda=200,
        ),
    ]
