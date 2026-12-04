"""Lógica de muestreo por aceptación-rechazo y construcción de la tabla."""
from typing import Dict, Tuple

import numpy as np
import pandas as pd
from scipy import stats

from config.settings import SEMILLA, TAMANOS
from src.domain.casos import Caso

Muestras = Dict[int, Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]]


def aceptacion_rechazo(
    caso: Caso, n: int, rng: np.random.Generator
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Genera n candidatos X~g=U(0,1). Acepta si U <= f(X)/(M*g(X)).

    Devuelve (aceptados, rechazados, U_aceptados, U_rechazados).
    """
    X = rng.random(n)
    U = rng.random(n)
    R = caso.f(X) / (caso.M * caso.g(X))  # razón de aceptación
    ok = U <= R
    return X[ok], X[~ok], U[ok], U[~ok]


def simular(caso: Caso) -> Tuple[pd.DataFrame, Muestras]:
    """Simula todos los tamaños configurados y devuelve tabla y muestras."""
    et = 100 / caso.M
    filas, guardados = [], {}
    rng = np.random.default_rng(SEMILLA)
    for n in TAMANOS:
        Xa, Xr, Ua, Ur = aceptacion_rechazo(caso, n, rng)
        na, nr = len(Xa), len(Xr)
        e = na / n * 100
        ks = stats.kstest(Xa, caso.cdf)
        filas.append({
            "Candidatos": n, "Aceptados": na, "Rechazados": nr,
            "Eficiencia (%)": round(e, 2), "Eficiencia teórica (%)": round(et, 2),
            "Error absoluto (pp)": round(abs(e - et), 2),
            "Media muestra": round(Xa.mean(), 4), "Media teórica": round(caso.media, 4),
            "Varianza muestra": round(Xa.var(ddof=1), 4), "Varianza teórica": round(caso.var, 4),
            "p-valor KS": round(ks.pvalue, 4),
        })
        guardados[n] = (Xa, Xr, Ua, Ur)
    return pd.DataFrame(filas), guardados
