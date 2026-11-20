"""Recurrencia explícita de la actividad 1; no usa random ni numpy.random."""
from .modelos import ParametrosLCG


class GeneradorLCG:
    def __init__(self, parametros: ParametrosLCG):
        self.parametros = parametros
        self.estado = parametros.semilla

    def siguiente(self) -> float:
        p = self.parametros
        self.estado = (p.a * self.estado + p.c) % p.m
        return self.estado / p.m

    def generar(self, n: int):
        if type(n) is not int or n < 1:
            raise ValueError("n debe ser un entero positivo.")
        estados, valores = [], []
        for _ in range(n):
            valores.append(self.siguiente())
            estados.append(self.estado)
        return estados, valores


class FabricaGeneradores:
    """Simple Factory: centraliza la creación sin compartir estado entre corridas."""
    @staticmethod
    def crear(parametros: ParametrosLCG) -> GeneradorLCG:
        return GeneradorLCG(parametros)

