"""Entrada por consola para estimar pi con Monte Carlo en Python."""

import argparse
from pathlib import Path

from experimento import experimentar, guardar_csv, exportar_secuencia
from generador import MODULO
from simulacion import contar_dentro

MUESTRAS = (1000, 10000, 100000, 1000000)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--semilla", type=int, default=2026)
    parser.add_argument("--muestras", type=int, nargs="+", default=MUESTRAS)
    parser.add_argument("--repeticiones", type=int, default=7)
    parser.add_argument("--salida", type=Path, default=Path("resultados"))
    args = parser.parse_args()
    if not 0 <= args.semilla < MODULO:
        parser.error("La semilla debe estar entre 0 y 4294967295.")
    if args.repeticiones < 1 or any(n < 1 for n in args.muestras):
        parser.error("Las muestras y las repeticiones deben ser positivas.")
    if len(set(args.muestras)) != len(args.muestras):
        parser.error("Los tamaños de muestra no deben repetirse.")
    resumenes, detalles = [], []
    # También se aplica en Java, para reducir el efecto inicial de la JVM/JIT.
    for _ in range(5):
        contar_dentro(100000, args.semilla)
    print("PYTHON | Monte Carlo geométrico | semilla =", args.semilla)
    print(f"{'N':>10} {'Dentro':>10} {'Pi estimado':>14} {'Error absoluto':>16} {'Mediana ms':>13}")
    for n in args.muestras:
        resumen, detalle = experimentar(n, args.semilla, args.repeticiones)
        resumenes.append(resumen)
        detalles.extend(detalle)
        print(f"{n:10d} {resumen['dentro']:10d} {resumen['pi_estimado']:14.9f} "
              f"{resumen['error_absoluto']:16.9f} {resumen['tiempo_ms']:13.6f}")
    guardar_csv(args.salida / "python.csv", resumenes)
    guardar_csv(args.salida / "tiempos_python.csv", detalles)
    exportar_secuencia(args.semilla, args.salida / "secuencia_python.csv")


if __name__ == "__main__":
    main()
