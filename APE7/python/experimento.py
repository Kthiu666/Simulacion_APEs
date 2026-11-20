"""Medición del experimento y exportación de resultados y secuencias."""

import csv
import math
from pathlib import Path
from statistics import median
from time import perf_counter_ns

from generador import GeneradorLCG
from simulacion import contar_dentro


def experimentar(n: int, semilla: int, repeticiones: int) -> tuple[dict, list[dict]]:
    """Dos calentamientos y repeticiones de tiempo con idénticos puntos."""
    for _ in range(2):
        contar_dentro(n, semilla)
    tiempos = []
    conteos = []
    for _ in range(repeticiones):
        inicio = perf_counter_ns()
        conteo = contar_dentro(n, semilla)
        tiempos.append((perf_counter_ns() - inicio) / 1_000_000)
        conteos.append(conteo)
    if len(set(conteos)) != 1:
        raise RuntimeError("La secuencia no es reproducible.")
    pi = 4.0 * conteos[0] / n
    resumen = dict(n=n, semilla=semilla, dentro=conteos[0], pi_estimado=pi,
                   error_absoluto=abs(pi - math.pi), tiempo_ms=median(tiempos),
                   tiempo_min_ms=min(tiempos), tiempo_max_ms=max(tiempos),
                   repeticiones=repeticiones)
    detalle = [dict(n=n, repeticion=i, tiempo_ms=t, dentro=conteos[i-1])
               for i, t in enumerate(tiempos, 1)]
    return resumen, detalle


def guardar_csv(ruta: Path, filas: list[dict]) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with ruta.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=list(filas[0]))
        escritor.writeheader()
        escritor.writerows(filas)


def exportar_secuencia(semilla: int, ruta: Path) -> None:
    generador = GeneradorLCG(semilla)
    filas = []
    for i in range(1, 21):
        u = generador.siguiente()
        filas.append(dict(indice=i, estado=generador.estado, u=u))
    guardar_csv(ruta, filas)
