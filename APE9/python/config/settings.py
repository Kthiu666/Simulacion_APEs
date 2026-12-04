"""Configuración global de la práctica: semilla, tamaños y rutas de salida."""
from pathlib import Path

SEMILLA = 42
TAMANOS = (1000, 5000, 10000)

ROOT = Path(__file__).resolve().parents[2]  # carpeta APE9/
RESULTADOS_DIR = ROOT / "resultados"
