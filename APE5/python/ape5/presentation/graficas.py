"""Generación de gráficas PNG de la secuencia LCG, semillas y períodos."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

from ..config import CasoEstudioPeriodo
from ..domain import GeneradorLCG, ObservacionLCG
from ..services.comparador import ResultadoComparacionSemillas
from ..services.periodo import ResultadoAnalisisPeriodo


class GeneradorGraficas:
    """Construye y guarda las figuras diagnósticas solicitadas en la práctica."""

    def __init__(self, dir_graficas: Path) -> None:
        self._dir = dir_graficas
        self._dir.mkdir(parents=True, exist_ok=True)
        plt.rcParams.update(
            {
                "figure.dpi": 140,
                "axes.grid": True,
                "grid.alpha": 0.3,
                "axes.spines.top": False,
                "axes.spines.right": False,
            }
        )

    def graficar_secuencia(
        self,
        secuencia: list[ObservacionLCG],
        semilla: int,
    ) -> Path:
        """Grafica los primeros 200 términos y la secuencia completa de N valores."""
        indices = np.array([obs.indice for obs in secuencia])
        valores = np.array([obs.uniforme for obs in secuencia])
        limite = min(200, len(secuencia))

        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7.2))

        ax1.plot(indices[:limite], valores[:limite], color="#1f5a99", linewidth=1.0, marker="o", markersize=2.6)
        ax1.axhline(0.5, color="#c0392b", linestyle="--", linewidth=1.1, label="Media teórica (0.5)")
        ax1.set_title(f"Secuencia LCG (semilla = {semilla}) — Primeros {limite} valores normalizados")
        ax1.set_xlabel("Índice n")
        ax1.set_ylabel("U(n)")
        ax1.set_ylim(-0.02, 1.05)
        ax1.legend(loc="upper right")

        ax2.scatter(indices, valores, s=2.2, alpha=0.45, color="#2e7d6b", edgecolors="none")
        ax2.axhline(0.5, color="#c0392b", linestyle="--", linewidth=1.1)
        ax2.set_title(f"Secuencia completa de {len(secuencia):,} valores U(n) en [0, 1)")
        ax2.set_xlabel("Índice n")
        ax2.set_ylabel("U(n)")
        ax2.set_ylim(-0.02, 1.05)

        fig.tight_layout()
        ruta = self._dir / f"secuencia_lcg_{semilla}.png"
        fig.savefig(ruta, bbox_inches="tight")
        plt.close(fig)
        return ruta

    def graficar_distribucion_y_pares(
        self,
        secuencia: list[ObservacionLCG],
        semilla: int,
    ) -> Path:
        """Grafica histograma de densidad U(0,1) y dispersión de pares (U_n, U_{n+1})."""
        valores = np.array([obs.uniforme for obs in secuencia])
        pares_limite = min(3000, len(valores) - 1)

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))

        ax1.hist(
            valores,
            bins=20,
            range=(0.0, 1.0),
            density=True,
            color="#3b82b6",
            edgecolor="white",
            alpha=0.85,
            label="Histograma empírico",
        )
        ax1.axhline(1.0, color="#c0392b", linestyle="--", linewidth=1.5, label="Densidad teórica f(u) = 1")
        ax1.axvline(valores.mean(), color="#1e8449", linestyle=":", linewidth=1.5, label=f"Media = {valores.mean():.4f}")
        ax1.set_title(f"Distribución empírica (N = {len(valores):,}, semilla = {semilla})")
        ax1.set_xlabel("U(n)")
        ax1.set_ylabel("Densidad")
        ax1.set_ylim(0, 1.35)
        ax1.legend(loc="lower center")

        ax2.scatter(
            valores[:pares_limite],
            valores[1 : pares_limite + 1],
            s=5,
            alpha=0.4,
            color="#6c5ce7",
            edgecolors="none",
        )
        ax2.set_title(f"Pares consecutivos (U(n), U(n+1)) — {pares_limite:,} pares")
        ax2.set_xlabel("U(n)")
        ax2.set_ylabel("U(n+1)")
        ax2.set_xlim(0.0, 1.0)
        ax2.set_ylim(0.0, 1.0)
        ax2.set_aspect("equal", adjustable="box")

        fig.tight_layout()
        ruta = self._dir / f"distribucion_y_pares_{semilla}.png"
        fig.savefig(ruta, bbox_inches="tight")
        plt.close(fig)
        return ruta

    def graficar_comparacion_semillas(
        self,
        secuencia_a: list[ObservacionLCG],
        secuencia_b: list[ObservacionLCG],
        comparacion: ResultadoComparacionSemillas,
    ) -> Path:
        """Contrasta las trayectorias iniciales y distribuciones de dos semillas distintas."""
        vals_a = np.array([obs.uniforme for obs in secuencia_a])
        vals_b = np.array([obs.uniforme for obs in secuencia_b])
        limite = min(60, len(vals_a))
        indices = np.arange(1, limite + 1)

        fig = plt.figure(figsize=(11.5, 7.2))
        gs = fig.add_gridspec(2, 2, height_ratios=[1.1, 1.0])

        ax_top = fig.add_subplot(gs[0, :])
        ax_top.plot(
            indices,
            vals_a[:limite],
            color="#1f5a99",
            marker="o",
            markersize=3.5,
            linewidth=1.2,
            label=f"Semilla {comparacion.semilla_a}",
        )
        ax_top.plot(
            indices,
            vals_b[:limite],
            color="#d95f02",
            marker="s",
            markersize=3.2,
            linewidth=1.2,
            linestyle="--",
            label=f"Semilla {comparacion.semilla_b}",
        )
        ax_top.set_title(
            f"Divergencia entre semillas ({comparacion.semilla_a} vs {comparacion.semilla_b}) — "
            f"Primeros {limite} términos (r = {comparacion.correlacion_pearson:+.4f})"
        )
        ax_top.set_xlabel("Índice n")
        ax_top.set_ylabel("U(n)")
        ax_top.set_ylim(-0.02, 1.08)
        ax_top.legend(loc="upper right")

        ax_bl = fig.add_subplot(gs[1, 0])
        ax_bl.hist(vals_a, bins=20, range=(0, 1), density=True, color="#1f5a99", edgecolor="white", alpha=0.8)
        ax_bl.axhline(1.0, color="#c0392b", linestyle="--", linewidth=1.2)
        ax_bl.set_title(
            f"Semilla {comparacion.semilla_a} (μ={comparacion.estadisticas_a.media:.4f}, "
            f"σ²={comparacion.estadisticas_a.varianza:.4f})"
        )
        ax_bl.set_xlabel("U(n)")
        ax_bl.set_ylabel("Densidad")
        ax_bl.set_ylim(0, 1.35)

        ax_br = fig.add_subplot(gs[1, 1])
        ax_br.hist(vals_b, bins=20, range=(0, 1), density=True, color="#d95f02", edgecolor="white", alpha=0.8)
        ax_br.axhline(1.0, color="#c0392b", linestyle="--", linewidth=1.2)
        ax_br.set_title(
            f"Semilla {comparacion.semilla_b} (μ={comparacion.estadisticas_b.media:.4f}, "
            f"σ²={comparacion.estadisticas_b.varianza:.4f})"
        )
        ax_br.set_xlabel("U(n)")
        ax_br.set_ylabel("Densidad")
        ax_br.set_ylim(0, 1.35)

        fig.tight_layout()
        ruta = self._dir / "comparacion_semillas.png"
        fig.savefig(ruta, bbox_inches="tight")
        plt.close(fig)
        return ruta

    def graficar_analisis_periodos(
        self,
        casos: list[CasoEstudioPeriodo],
        resultados: list[ResultadoAnalisisPeriodo],
    ) -> Path:
        """Muestra cómo parámetros adecuados vs inadecuados afectan el período con m = 64."""
        pares_contraste = [
            (caso, res) for caso, res in zip(casos, resultados) if caso.nombre != "lcg_principal"
        ][:4]

        fig, ejes = plt.subplots(2, 2, figsize=(11.5, 7.2))
        colores = ["#1f7a5c", "#d9822b", "#c0392b", "#6c3483"]

        for ax, (caso, res), color in zip(ejes.flat, pares_contraste, colores):
            generador = GeneradorLCG(caso.parametros)
            pasos = 80
            sec = generador.generar_secuencia(pasos)
            xs = [obs.indice for obs in sec]
            ys = [obs.estado for obs in sec]

            ax.plot(xs, ys, color=color, linewidth=1.2, marker="o", markersize=2.8)
            estado_hd = "Hull-Dobell: SÍ" if res.hull_dobell.cumple_periodo_completo else "Hull-Dobell: NO"
            ax.set_title(
                f"a={caso.parametros.a}, c={caso.parametros.c}, m={caso.parametros.m}, X0={caso.parametros.semilla}\n"
                f"{estado_hd} | Período empírico = {res.periodo_empirico}, pre-período = {res.preperiodo}",
                fontsize=9.5,
            )
            ax.set_xlabel("Paso n")
            ax.set_ylabel("Estado X(n)")
            ax.set_ylim(-2, caso.parametros.m + 2)

        fig.suptitle(
            "Impacto de los parámetros en el período del LCG (casos de contraste con m = 64)",
            fontsize=12,
            fontweight="bold",
        )
        fig.tight_layout(rect=(0, 0, 1, 0.96))
        ruta = self._dir / "analisis_periodo_parametros.png"
        fig.savefig(ruta, bbox_inches="tight")
        plt.close(fig)
        return ruta
