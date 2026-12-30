"""Punto de entrada CLI para la Práctica 05 (LCG en Python y Java)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ape5.config import (
    A_DEFECTO,
    C_DEFECTO,
    CANTIDAD_VALORES,
    DIR_GRAFICAS,
    DIR_RESULTADOS,
    M_DEFECTO,
    SEMILLA_ALTERNATIVA,
    SEMILLA_PRINCIPAL,
)
from ape5.domain import ParametrosLCG
from ape5.services.orquestador import OpcionesEjecucion, ServicioPractica05


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="APE 5 — Implementación y análisis del Generador Congruencial Lineal en Python y Java."
    )
    parser.add_argument("--a", type=int, default=A_DEFECTO, help="Multiplicador a (defecto: 1664525)")
    parser.add_argument("--c", type=int, default=C_DEFECTO, help="Incremento c (defecto: 1013904223)")
    parser.add_argument("--m", type=int, default=M_DEFECTO, help="Módulo m (defecto: 2^32)")
    parser.add_argument(
        "--semilla",
        type=int,
        default=SEMILLA_PRINCIPAL,
        help="Semilla principal X0 (defecto: 12345)",
    )
    parser.add_argument(
        "--semilla-alternativa",
        type=int,
        default=SEMILLA_ALTERNATIVA,
        help="Semilla alternativa X0 para comparación (defecto: 54321)",
    )
    parser.add_argument(
        "--cantidad",
        type=int,
        default=CANTIDAD_VALORES,
        help="Cantidad de valores a generar (defecto: 10000)",
    )
    parser.add_argument(
        "--solo-python",
        action="store_true",
        help="Ejecuta solo Python sin compilar ni invocar Java",
    )
    parser.add_argument(
        "--sin-graficas",
        action="store_true",
        help="Omite la generación de gráficas PNG",
    )
    parser.add_argument(
        "--salida",
        type=Path,
        default=DIR_RESULTADOS,
        help="Carpeta de salida para CSV y resumen de texto",
    )
    parser.add_argument(
        "--graficas",
        type=Path,
        default=DIR_GRAFICAS,
        help="Carpeta de salida para las figuras PNG",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = construir_parser().parse_args(argv)
    try:
        parametros = ParametrosLCG(a=args.a, c=args.c, m=args.m, semilla=args.semilla)
        if args.semilla_alternativa == args.semilla:
            raise ValueError("La semilla alternativa debe ser distinta de la semilla principal.")
        parametros.con_semilla(args.semilla_alternativa)

        opciones = OpcionesEjecucion(
            parametros_principales=parametros,
            semilla_alternativa=args.semilla_alternativa,
            cantidad=args.cantidad,
            incluir_java=not args.solo_python,
            generar_graficas=not args.sin_graficas,
            dir_resultados=args.salida,
            dir_graficas=args.graficas,
        )
        resultado = ServicioPractica05().ejecutar(opciones)
    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(resultado.reporte_texto, end="")
    print(f"Archivos generados ({len(resultado.archivos_generados)}):")
    for archivo in resultado.archivos_generados:
        print(f"  - {archivo}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
