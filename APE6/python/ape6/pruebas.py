"""Strategy: estadísticos calculados paso a paso; SciPy solo evalúa sus colas."""
from abc import ABC, abstractmethod
import math
from scipy.stats import chi2, kstwobign


def decision(p, alpha):
    return "No se rechaza H0" if p >= alpha else "Se rechaza H0"


def validar_muestra(valores):
    if len(valores) == 0 or any(not math.isfinite(x) or not 0 <= x < 1 for x in valores):
        raise ValueError("La muestra debe ser no vacía y contener valores finitos en [0,1).")


class PruebaUniformidad(ABC):
    @abstractmethod
    def evaluar(self, valores, alpha):
        """Devuelve resultados y el desarrollo numérico del estadístico."""


class ChiCuadrado(PruebaUniformidad):
    def __init__(self, intervalos=10):
        self.intervalos = intervalos

    def evaluar(self, valores, alpha=0.05):
        validar_muestra(valores)
        k = self.intervalos
        if type(k) is not int or k < 2 or len(valores) / k < 5:
            raise ValueError("Se requiere k >= 2 y n/k >= 5.")
        observadas = [0] * k
        for x in valores:
            observadas[min(int(x * k), k - 1)] += 1
        esperada = len(valores) / k
        contribuciones = []
        estadistico = 0.0
        for observada in observadas:
            aporte = (observada - esperada) ** 2 / esperada
            contribuciones.append(aporte)
            estadistico += aporte
        gl = k - 1  # U(0,1) está especificada; no se estiman parámetros.
        p = float(chi2.sf(estadistico, gl))
        return {"prueba": "chi2", "estadistico": estadistico, "p": p,
                "decision": decision(p, alpha), "gl": gl,
                "observadas": observadas, "esperada": esperada,
                "contribuciones": contribuciones}


class KolmogorovSmirnov(PruebaUniformidad):
    def evaluar(self, valores, alpha=0.05):
        validar_muestra(valores)
        ordenados = sorted(valores)
        n = len(ordenados)
        d_mas = d_menos = 0.0
        detalle = []
        for i, x in enumerate(ordenados, start=1):
            positiva = i / n - x
            negativa = x - (i - 1) / n
            detalle.append((i, x, i / n, (i - 1) / n, positiva, negativa))
            d_mas = max(d_mas, positiva)
            d_menos = max(d_menos, negativa)
        d = max(d_mas, d_menos)
        # Misma aproximación explícita que kstest(method='asymp') y Java.
        p = float(kstwobign.sf(math.sqrt(n) * d))
        return {"prueba": "ks", "estadistico": d, "p": p,
                "decision": decision(p, alpha), "d_mas": d_mas, "d_menos": d_menos,
                "metodo_p": "asintotico bilateral", "detalle": detalle}

