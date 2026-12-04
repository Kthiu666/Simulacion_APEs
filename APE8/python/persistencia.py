"""Responsabilidad: persistir tablas CSV de resultados."""
import os

import pandas as pd


class ExportadorCSV:
    """Escribe los archivos CSV en el directorio de resultados."""

    def __init__(self, directorio: str):
        self._directorio = directorio
        os.makedirs(directorio, exist_ok=True)

    def guardar_comparacion(self, comparacion: dict, nombre: str) -> None:
        pd.DataFrame({
            "medida": ["media", "varianza"],
            "experimental": [comparacion["media_exp"], comparacion["varianza_exp"]],
            "teorica": [comparacion["media_teo"], comparacion["varianza_teo"]],
            "error_porcentual": [comparacion["error_media"],
                                 comparacion["error_varianza"]],
        }).to_csv(os.path.join(self._directorio, nombre), index=False)

    def guardar_tabla_lambdas(self, filas: list, nombre: str) -> None:
        pd.DataFrame(filas).to_csv(os.path.join(self._directorio, nombre), index=False)
