"""Análisis teórico (teorema de Hull-Dobell) y empírico del período de un LCG."""

from __future__ import annotations

import math
from dataclasses import dataclass

from ..config import CasoEstudioPeriodo
from ..domain import GeneradorLCG, ParametrosLCG


@dataclass(frozen=True)
class VerificacionHullDobell:
    """Resultado de comprobar las tres condiciones del teorema de Hull-Dobell."""

    incremento_no_nulo: bool
    mcd_c_m_es_uno: bool
    a_menos_1_divisible_por_primos_de_m: bool
    a_menos_1_divisible_por_4_si_m_es_multiplo_de_4: bool
    factores_primos_m: tuple[int, ...]

    @property
    def cumple_periodo_completo(self) -> bool:
        return (
            self.incremento_no_nulo
            and self.mcd_c_m_es_uno
            and self.a_menos_1_divisible_por_primos_de_m
            and self.a_menos_1_divisible_por_4_si_m_es_multiplo_de_4
        )


@dataclass(frozen=True)
class ResultadoAnalisisPeriodo:
    """Síntesis teórica y empírica del período para un conjunto de parámetros LCG."""

    nombre: str
    descripcion: str
    parametros: ParametrosLCG
    hull_dobell: VerificacionHullDobell
    pasos_evaluados: int
    estados_unicos_observados: int
    ciclo_detectado: bool
    preperiodo: int | None
    periodo_empirico: int | None
    estado_repetido: int | None
    periodo_teorico_garantizado: int | None


def factores_primos_unicos(n: int) -> tuple[int, ...]:
    """Devuelve los factores primos distintos de un entero positivo n > 1."""
    if n <= 1:
        return ()
    factores: list[int] = []
    resto = n
    divisor = 2
    while divisor * divisor <= resto:
        if resto % divisor == 0:
            factores.append(divisor)
            while resto % divisor == 0:
                resto //= divisor
        divisor += 1 if divisor == 2 else 2
    if resto > 1:
        factores.append(resto)
    return tuple(factores)


def verificar_hull_dobell(parametros: ParametrosLCG) -> VerificacionHullDobell:
    """Evalúa las condiciones de Hull-Dobell para período completo P = m."""
    primos = factores_primos_unicos(parametros.m)
    incremento_no_nulo = parametros.c != 0
    mcd_uno = math.gcd(parametros.c, parametros.m) == 1
    div_primos = all((parametros.a - 1) % p == 0 for p in primos)
    div_cuatro = True if parametros.m % 4 != 0 else ((parametros.a - 1) % 4 == 0)

    return VerificacionHullDobell(
        incremento_no_nulo=incremento_no_nulo,
        mcd_c_m_es_uno=mcd_uno,
        a_menos_1_divisible_por_primos_de_m=div_primos,
        a_menos_1_divisible_por_4_si_m_es_multiplo_de_4=div_cuatro,
        factores_primos_m=primos,
    )


def analizar_periodo(caso: CasoEstudioPeriodo) -> ResultadoAnalisisPeriodo:
    """Combina verificación de Hull-Dobell con detección empírica de ciclos."""
    hd = verificar_hull_dobell(caso.parametros)
    generador = GeneradorLCG(caso.parametros)

    vistos: dict[int, int] = {caso.parametros.semilla: 0}
    ciclo_detectado = False
    preperiodo: int | None = None
    periodo_empirico: int | None = None
    estado_repetido: int | None = None

    pasos_ejecutados = 0
    for paso in range(1, caso.max_pasos_busqueda + 1):
        pasos_ejecutados = paso
        estado = generador.siguiente_estado()
        if estado in vistos:
            ciclo_detectado = True
            preperiodo = vistos[estado]
            periodo_empirico = paso - vistos[estado]
            estado_repetido = estado
            break
        vistos[estado] = paso

    # Estados únicos entre los generados (excluyendo X0 si no volvió a aparecer aún)
    estados_generados_unicos = len(vistos) if ciclo_detectado else len(vistos) - 1
    periodo_teorico = caso.parametros.m if hd.cumple_periodo_completo else None

    return ResultadoAnalisisPeriodo(
        nombre=caso.nombre,
        descripcion=caso.descripcion,
        parametros=caso.parametros,
        hull_dobell=hd,
        pasos_evaluados=pasos_ejecutados,
        estados_unicos_observados=estados_generados_unicos,
        ciclo_detectado=ciclo_detectado,
        preperiodo=preperiodo,
        periodo_empirico=periodo_empirico,
        estado_repetido=estado_repetido,
        periodo_teorico_garantizado=periodo_teorico,
    )
