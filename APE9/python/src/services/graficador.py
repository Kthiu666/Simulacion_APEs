"""Generación de las gráficas PNG de la práctica."""
from typing import Dict, Tuple

import matplotlib
matplotlib.use("Agg")  # quita esta línea para ver ventanas interactivas
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from config.settings import RESULTADOS_DIR, TAMANOS
from src.domain.casos import Caso
from src.services.simulador import Muestras


def graficar_distribucion(caso: Caso, guardados: Muestras) -> None:
    """Histograma de aceptados y dispersión aceptados/rechazados para un caso."""
    xs = np.linspace(0, 1, 400)

    # (a) Curva objetivo + histograma de aceptados, para cada N
    fig, axs = plt.subplots(1, len(TAMANOS), figsize=(15, 4), sharey=True)
    for ax, n in zip(axs, TAMANOS):
        Xa = guardados[n][0]
        ax.hist(Xa, bins=25, density=True, edgecolor="black", alpha=0.6, label="Histograma aceptados")
        ax.plot(xs, caso.f(xs), "r-", lw=2, label="f(x) teórica")
        ax.set_title(f"N = {n}  (aceptados: {len(Xa)})")
        ax.set_xlabel("x")
    axs[0].set_ylabel("Densidad")
    axs[0].legend(fontsize=8)
    fig.suptitle(f"Histograma vs. curva teórica — {caso.nombre}")
    fig.tight_layout()
    fig.savefig(RESULTADOS_DIR / f"histograma_{caso.archivo}.png", dpi=150)
    plt.close(fig)

    # (b) Dispersión aceptados / rechazados en el plano (X, U*M*g(X)) con N=1000
    n = TAMANOS[0]
    Xa, Xr, Ua, Ur = guardados[n]
    plt.figure(figsize=(7, 5))
    plt.scatter(Xr, Ur * caso.M, s=10, c="tab:red", alpha=0.6, label=f"Rechazados ({len(Xr)})")
    plt.scatter(Xa, Ua * caso.M, s=10, c="tab:green", alpha=0.6, label=f"Aceptados ({len(Xa)})")
    plt.plot(xs, caso.f(xs), "k-", lw=2, label="f(x)")
    plt.axhline(caso.M, color="gray", ls="--", label=f"M·g(x) = {caso.M:.0f}")
    plt.title(f"Candidatos aceptados y rechazados — {caso.nombre} (N={n})")
    plt.xlabel("x (candidato)")
    plt.ylabel("u · M · g(x)")
    plt.legend(loc="upper left", fontsize=8)
    plt.tight_layout()
    plt.savefig(RESULTADOS_DIR / f"aceptados_rechazados_{caso.archivo}.png", dpi=150)
    plt.close()


def graficar_eficiencia(resultados: Dict[str, Tuple[pd.DataFrame, Muestras]]) -> None:
    """Compara la eficiencia experimental con la teórica para todos los casos."""
    plt.figure(figsize=(7, 4))
    for nombre, (tabla, _) in resultados.items():
        plt.plot(tabla["Candidatos"], tabla["Eficiencia (%)"], "o-", label=f"Experimental {nombre}")
        plt.axhline(tabla["Eficiencia teórica (%)"].iloc[0], ls="--", color="gray")
    plt.xscale("log")
    plt.xlabel("Número de candidatos (N)")
    plt.ylabel("Eficiencia (%)")
    plt.title("Eficiencia experimental vs. teórica (líneas punteadas)")
    plt.legend(fontsize=8)
    plt.tight_layout()
    plt.savefig(RESULTADOS_DIR / "eficiencia_vs_N.png", dpi=150)
    plt.close()
