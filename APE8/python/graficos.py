"""Responsabilidad: construir y guardar las evidencias gráficas."""
import os

import matplotlib
matplotlib.use("Agg")  # funciona sin pantalla
import matplotlib.pyplot as plt
import numpy as np


class Graficador:
    """Centraliza la creación de histogramas y curvas teóricas."""

    def __init__(self, directorio: str):
        self._directorio = directorio
        os.makedirs(directorio, exist_ok=True)

    def _ruta(self, nombre: str) -> str:
        return os.path.join(self._directorio, nombre)

    def histograma_uniformes(self, u, nombre: str) -> None:
        plt.figure(figsize=(7, 4))
        plt.hist(u, bins=20, density=True, edgecolor="black", alpha=0.7,
                 label="Muestra U")
        plt.axhline(1.0, color="red", lw=2, label="f(u)=1 teórica")
        plt.title("Histograma de 10 000 uniformes U(0,1)")
        plt.xlabel("u")
        plt.ylabel("Densidad")
        plt.legend()
        plt.tight_layout()
        plt.savefig(self._ruta(nombre), dpi=150)
        plt.close()

    def histograma_vs_teorica(self, x, lamb: float, nombre: str) -> None:
        xs = np.linspace(0, x.max(), 500)
        fs = lamb * np.exp(-lamb * xs)
        plt.figure(figsize=(8, 4.5))
        plt.hist(x, bins=50, density=True, edgecolor="black", alpha=0.6,
                 label="Muestra (Transformada Inversa)")
        plt.plot(xs, fs, "r-", lw=2,
                 label=fr"f(x)=$\lambda e^{{-\lambda x}}$, $\lambda$={lamb}")
        plt.title("Distribución exponencial: muestra vs. teoría")
        plt.xlabel("x")
        plt.ylabel("Densidad")
        plt.legend()
        plt.tight_layout()
        plt.savefig(self._ruta(nombre), dpi=150)
        plt.close()

    def comparacion_lambdas(self, muestras: dict, tasas, nombre: str) -> None:
        """muestras: diccionario lambda -> vector X ya generado."""
        fig, ax = plt.subplots(figsize=(8, 4.5))
        xmax = 8
        xs = np.linspace(0, xmax, 500)
        for lamb in tasas:
            ax.hist(muestras[lamb], bins=60, range=(0, xmax), density=True,
                    alpha=0.4, label=fr"Muestra $\lambda$={lamb}")
            ax.plot(xs, lamb * np.exp(-lamb * xs), lw=2,
                    label=fr"Teórica $\lambda$={lamb}")
        ax.set_ylim(0, 2.2)
        ax.set_title(r"Distribución exponencial para distintos valores de $\lambda$")
        ax.set_xlabel("x")
        ax.set_ylabel("Densidad")
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(self._ruta(nombre), dpi=150)
        plt.close(fig)
