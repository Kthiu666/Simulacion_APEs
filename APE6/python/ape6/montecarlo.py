"""Experimento complementario: N puntos, dos salidas LCG por punto."""
from statistics import median
from time import perf_counter_ns
import math
from .generadores import FabricaGeneradores


def estimar_pi(parametros, n):
    generador = FabricaGeneradores.crear(parametros)
    dentro = 0
    for _ in range(n):
        x = generador.siguiente()
        y = generador.siguiente()
        if x * x + y * y <= 1:
            dentro += 1
    return dentro, 4 * dentro / n


def medir_pi(parametros, n, repeticiones, calentamientos):
    for _ in range(calentamientos):
        estimar_pi(parametros, n)
    tiempos = []
    for _ in range(repeticiones):
        inicio = perf_counter_ns()
        dentro, pi = estimar_pi(parametros, n)
        tiempos.append((perf_counter_ns() - inicio) / 1e6)
    return {"n": n, "dentro": dentro, "pi": pi, "error": abs(pi - math.pi),
            "tiempo_ms": median(tiempos), "tiempos_ms": tiempos}

