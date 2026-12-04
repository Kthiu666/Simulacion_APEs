"""Configuración central de la práctica 08.

Aquí viven los parámetros y las rutas; ningún otro módulo debe repetirlos.
"""
from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Configuracion:
    """Valores experimentales y nombres de archivos de salida."""

    n: int = 10_000
    semilla: int = 42
    lamb: float = 0.5
    tasas: tuple[float, ...] = (0.5, 1.0, 2.0)
    cantidad_primero: int = 10

    directorio_resultados: str = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "resultados")
    )
    histograma_uniforme: str = "1_histograma_uniforme.png"
    histograma_vs_teorica: str = "3_histograma_vs_teorica.png"
    comparacion_lambdas: str = "5_comparacion_lambdas.png"
    comparacion_estadisticas_csv: str = "4_comparacion_estadisticas.csv"
    tabla_lambdas_csv: str = "5_tabla_lambdas.csv"
