"""Persistencia de las tablas de resultados en archivos CSV."""
from pathlib import Path

import pandas as pd

from config.settings import RESULTADOS_DIR
from src.domain.casos import Caso


def ruta_tabla(caso: Caso) -> Path:
    return RESULTADOS_DIR / f"tabla_{caso.archivo}.csv"


def guardar_tabla(tabla: pd.DataFrame, caso: Caso) -> Path:
    destino = ruta_tabla(caso)
    tabla.to_csv(destino, index=False)
    return destino
