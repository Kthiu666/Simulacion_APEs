"""Suite de pruebas automatizadas de la Práctica 05."""

from pathlib import Path
import sys

_RUTA_PYTHON = str(Path(__file__).resolve().parents[1] / "python")
if _RUTA_PYTHON not in sys.path:
    sys.path.insert(0, _RUTA_PYTHON)
