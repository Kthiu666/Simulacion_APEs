"""Adaptador de salida: CSV inspeccionable y JSON sin NaN ni Infinity."""
from pathlib import Path
import json
import pandas as pd


class RepositorioResultados:
    def __init__(self, raiz):
        self.raiz = Path(raiz)
        self.raiz.mkdir(parents=True, exist_ok=True)

    def csv(self, nombre, filas, columnas=None):
        pd.DataFrame(filas, columns=columnas).to_csv(self.raiz / nombre, index=False, float_format="%.17g")

    def json(self, nombre, datos):
        (self.raiz / nombre).write_text(json.dumps(datos, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")

