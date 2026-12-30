"""Capa de dominio: parámetros y generador congruencial lineal."""

from .lcg import GeneradorLCG, ObservacionLCG
from .parametros import ParametrosLCG

__all__ = ["GeneradorLCG", "ObservacionLCG", "ParametrosLCG"]
