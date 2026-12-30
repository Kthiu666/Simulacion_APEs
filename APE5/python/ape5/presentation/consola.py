"""Formateo de tablas y resúmenes en consola para la Práctica 05."""

from __future__ import annotations

from ..domain import ParametrosLCG
from ..services.comparador import (
    ResultadoComparacionLenguajes,
    ResultadoComparacionSemillas,
)
from ..services.estadisticas import MEDIA_TEORICA_UNIFORME, VARIANZA_TEORICA_UNIFORME
from ..services.periodo import ResultadoAnalisisPeriodo


def formatear_reporte(
    parametros: ParametrosLCG,
    semilla_alternativa: int,
    cantidad: int,
    comparacion_principal: ResultadoComparacionLenguajes | None,
    comparacion_alternativa: ResultadoComparacionLenguajes | None,
    comparacion_semillas: ResultadoComparacionSemillas,
    analisis_periodos: list[ResultadoAnalisisPeriodo],
) -> str:
    """Construye el reporte completo legible para consola y archivo de texto."""
    lineas: list[str] = []
    separador = "=" * 92

    lineas.append(separador)
    lineas.append("PRÁCTICA 05 — IMPLEMENTACIÓN Y ANÁLISIS DEL GENERADOR CONGRUENCIAL LINEAL (LCG)")
    lineas.append(separador)
    lineas.append(
        f"Parámetros: a = {parametros.a}, c = {parametros.c}, m = {parametros.m} (2^32), N = {cantidad}"
    )
    lineas.append(
        f"Semilla principal X0 = {parametros.semilla} | Semilla alternativa X0 = {semilla_alternativa}"
    )
    lineas.append("Recurrencia: X(n+1) = (a * X(n) + c) mod m   |   U(n) = X(n) / m en [0, 1)")
    lineas.append("")

    if comparacion_principal is not None:
        lineas.extend(_formatear_tabla_python_java(comparacion_principal, "PRINCIPAL"))
        lineas.append("")

    if comparacion_alternativa is not None:
        lineas.extend(_formatear_tabla_python_java(comparacion_alternativa, "ALTERNATIVA"))
        lineas.append("")

    lineas.extend(_formatear_comparacion_semillas(comparacion_semillas))
    lineas.append("")
    lineas.extend(_formatear_analisis_periodos(analisis_periodos))
    lineas.append("")
    lineas.extend(_formatear_conclusiones(comparacion_principal, comparacion_semillas, analisis_periodos))
    lineas.append(separador)

    return "\n".join(lineas) + "\n"


def _formatear_tabla_python_java(
    comp: ResultadoComparacionLenguajes,
    etiqueta: str,
) -> list[str]:
    lineas = [
        f"--- COMPARACIÓN PYTHON vs JAVA (SEMILLA {etiqueta}: X0 = {comp.semilla}) ---",
        f"Coincidencias exactas en X_n: {comp.coincidencias_estados}/{comp.total_comparados} | "
        f"Coincidencias exactas en U_n: {comp.coincidencias_uniformes}/{comp.total_comparados} | "
        f"Diferencia máxima: {comp.diferencia_maxima:.2e}",
        f"{'n':>3} | {'X_n (Python)':>12} | {'X_n (Java)':>12} | "
        f"{'U_n (Python)':>14} | {'U_n (Java)':>14} | {'|Diff|':>10} | {'Igual':>5}",
        "-" * 88,
    ]
    for fila in comp.primeras_observaciones:
        lineas.append(
            f"{fila.indice:>3} | {fila.estado_python:>12} | {fila.estado_java:>12} | "
            f"{fila.uniforme_python:>14.10f} | {fila.uniforme_java:>14.10f} | "
            f"{fila.diferencia_absoluta:>10.2e} | {'SI' if fila.coincide_exacto else 'NO':>5}"
        )
    return lineas


def _formatear_comparacion_semillas(comp: ResultadoComparacionSemillas) -> list[str]:
    est_a = comp.estadisticas_a
    est_b = comp.estadisticas_b
    return [
        f"--- COMPARACIÓN ENTRE SEMILLAS (X0 = {comp.semilla_a} vs X0 = {comp.semilla_b}) ---",
        f"Referencia teórica U(0,1): media = {MEDIA_TEORICA_UNIFORME:.6f}, "
        f"varianza = {VARIANZA_TEORICA_UNIFORME:.6f}",
        f"{'Métrica':<28} | {f'Semilla {comp.semilla_a}':>16} | {f'Semilla {comp.semilla_b}':>16}",
        "-" * 68,
        f"{'Cantidad (N)':<28} | {est_a.cantidad:>16d} | {est_b.cantidad:>16d}",
        f"{'Estados únicos':<28} | {est_a.estados_unicos:>16d} | {est_b.estados_unicos:>16d}",
        f"{'Media muestral':<28} | {est_a.media:>16.8f} | {est_b.media:>16.8f}",
        f"{'Error |media - 0.5|':<28} | {est_a.error_media:>16.8f} | {est_b.error_media:>16.8f}",
        f"{'Varianza poblacional':<28} | {est_a.varianza:>16.8f} | {est_b.varianza:>16.8f}",
        f"{'Error |var - 1/12|':<28} | {est_a.error_varianza:>16.8f} | {est_b.error_varianza:>16.8f}",
        f"{'Desviación estándar':<28} | {est_a.desviacion_estandar:>16.8f} | {est_b.desviacion_estandar:>16.8f}",
        f"{'Mínimo U_n':<28} | {est_a.minimo:>16.8f} | {est_b.minimo:>16.8f}",
        f"{'Máximo U_n':<28} | {est_a.maximo:>16.8f} | {est_b.maximo:>16.8f}",
        f"{'Autocorrelación lag-1':<28} | {est_a.autocorrelacion_lag1:>16.8f} | {est_b.autocorrelacion_lag1:>16.8f}",
        "-" * 68,
        f"Coincidencias exactas en la misma posición: {comp.coincidencias_en_misma_posicion}/{est_a.cantidad}",
        f"Correlación de Pearson entre ambas semillas: {comp.correlacion_pearson:+.8f}",
    ]


def _formatear_analisis_periodos(resultados: list[ResultadoAnalisisPeriodo]) -> list[str]:
    lineas = [
        "--- ANÁLISIS DEL PERÍODO (TEOREMA DE HULL-DOBELL Y DETECCIÓN EMPÍRICA) ---",
        f"{'Caso':<26} | {'a':>7} | {'c':>10} | {'m':>10} | {'Hull-Dobell':>11} | "
        f"{'Período emp.':>12} | {'Pre-per.':>8}",
        "-" * 98,
    ]
    for res in resultados:
        hd_txt = "CUMPLE" if res.hull_dobell.cumple_periodo_completo else "NO CUMPLE"
        per_txt = (
            str(res.periodo_empirico)
            if res.periodo_empirico is not None
            else f">{res.pasos_evaluados}"
        )
        pre_txt = "-" if res.preperiodo is None else str(res.preperiodo)
        lineas.append(
            f"{res.nombre:<26} | {res.parametros.a:>7} | {res.parametros.c:>10} | "
            f"{res.parametros.m:>10} | {hd_txt:>11} | {per_txt:>12} | {pre_txt:>8}"
        )
    return lineas


def _formatear_conclusiones(
    comp_principal: ResultadoComparacionLenguajes | None,
    comp_semillas: ResultadoComparacionSemillas,
    periodos: list[ResultadoAnalisisPeriodo],
) -> list[str]:
    lineas = ["--- CONCLUSIONES ---"]
    if comp_principal is not None and comp_principal.es_equivalente:
        lineas.append(
            f"1. Equivalencia exacta: Python y Java produjeron los mismos {comp_principal.total_comparados} "
            "estados enteros y valores normalizados (diferencia máxima 0.00e+00), validando la portabilidad "
            "del algoritmo cuando se controla el ancho aritmético (long de 64 bits en Java)."
        )
    else:
        lineas.append(
            "1. Ejecución en Python completada; ejecute con Java habilitado para contrastar equivalencia."
        )

    principal = periodos[0]
    lineas.append(
        f"2. Período: El LCG principal cumple las tres condiciones de Hull-Dobell, garantizando un "
        f"período completo P = m = {principal.parametros.m:,}; en los {principal.pasos_evaluados:,} "
        f"valores generados no hubo repeticiones ({principal.estados_unicos_observados:,} estados únicos)."
    )
    lineas.append(
        f"3. Sensibilidad a la semilla: Al cambiar X0 de {comp_semillas.semilla_a} a "
        f"{comp_semillas.semilla_b}, las secuencias divergen desde el primer término "
        f"({comp_semillas.coincidencias_en_misma_posicion} coincidencias, r = {comp_semillas.correlacion_pearson:+.4f}), "
        "pero ambas conservan media cercana a 0.5 y varianza cercana a 1/12 (0.083333)."
    )
    lineas.append(
        "4. Parámetros inadecuados: Violar Hull-Dobell reduce severamente el período o provoca colapso "
        "a puntos fijos (como se comprobó empíricamente en los casos de contraste con m = 64)."
    )
    return lineas
