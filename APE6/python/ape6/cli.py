"""Interfaz de consola; opciones y errores comprensibles."""
import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path


def main():
    os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "ape6-matplotlib"))
    from .experimento import ejecutar_experimento, RAIZ
    parser = argparse.ArgumentParser(description="LCG, Chi-cuadrado y KS en Python y Java.")
    parser.add_argument("--config", type=Path, default=RAIZ / "configuraciones.json")
    parser.add_argument("--salida", type=Path, default=RAIZ / "resultados")
    parser.add_argument("--sin-pi", action="store_true", help="Omite el complemento Monte Carlo y sus tiempos.")
    args = parser.parse_args()
    try:
        ejecutar_experimento(args.config, args.salida, not args.sin_pi)
    except (ValueError, KeyError, OSError, RuntimeError, subprocess.CalledProcessError) as error:
        detalle = getattr(error, "stderr", "") or str(error)
        print(f"Error: {detalle}", file=sys.stderr)
        raise SystemExit(1) from error

