"""Presentación de los resultados en consola (sin lógica de simulación)."""
import pandas as pd

from src.domain.casos import Caso

COLUMNAS_CONTEO = [
    "Candidatos", "Aceptados", "Rechazados",
    "Eficiencia (%)", "Eficiencia teórica (%)", "Error absoluto (pp)",
]
COLUMNAS_ESTADISTICA = [
    "Candidatos", "Media muestra", "Media teórica",
    "Varianza muestra", "Varianza teórica", "p-valor KS",
]


def mostrar_resumen(caso: Caso, tabla: pd.DataFrame) -> None:
    print("=" * 70)
    print(f"ACEPTACIÓN-RECHAZO  |  objetivo {caso.nombre}  |  M = {caso.M:.0f}")
    print("=" * 70)
    print(tabla[COLUMNAS_CONTEO].to_string(index=False))
    print()
    print(tabla[COLUMNAS_ESTADISTICA].to_string(index=False))
