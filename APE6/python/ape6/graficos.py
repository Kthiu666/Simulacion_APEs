"""Figuras sin interfaz gráfica; siempre se guardan en PNG."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def visualizar(raiz, nombre, valores, chi, ks):
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.7), layout="constrained")
    axes[0].bar(np.arange(len(chi["observadas"])), chi["observadas"], color="#345b85")
    axes[0].axhline(chi["esperada"], color="#b14725", linestyle="--", label=f'E = {chi["esperada"]:g}')
    axes[0].set(xlabel="Intervalo (0 a k−1)", ylabel="Frecuencia", title="Frecuencias observadas")
    axes[0].legend()
    ordenados = np.sort(valores)
    x = np.r_[0, ordenados, 1]
    y = np.r_[0, np.arange(1, len(valores) + 1) / len(valores), 1]
    axes[1].step(x, y, where="post", label="Empírica", color="#345b85")
    axes[1].plot([0, 1], [0, 1], "--", color="#b14725", label="Uniforme F(x)=x")
    axes[1].set(xlabel="u", ylabel="Probabilidad acumulada", title=f'Acumuladas · D = {ks["estadistico"]:.5f}')
    axes[1].legend()
    limite = min(len(valores), 2000)
    axes[2].scatter(valores[:limite - 1], valores[1:limite], s=6, alpha=0.5, color="#345b85")
    axes[2].set(xlabel="uᵢ", ylabel="uᵢ₊₁", xlim=(0, 1), ylim=(0, 1), title="Pares consecutivos (hasta 1999)")
    fig.suptitle(f"{nombre} · n = {len(valores)}")
    fig.savefig(raiz / f"{nombre}_diagnostico.png", dpi=180)
    plt.close(fig)
    # Detalle de la desviación: evita ocultar D cuando las CDF se superponen.
    fig, ax = plt.subplots(figsize=(7, 3), layout="constrained")
    ax.plot(ordenados, np.arange(1, len(valores) + 1) / len(valores) - ordenados, lw=1)
    ax.axhline(0, color="black", lw=0.8)
    ax.set(xlabel="u ordenado", ylabel="Fₙ(u) − u", title=f"Desviación acumulada · {nombre}")
    fig.savefig(raiz / f"{nombre}_desviacion.png", dpi=180)
    plt.close(fig)


def comparar_configuraciones(raiz, muestras):
    """Paneles comunes con escalas identificadas, para comparar los tres casos."""
    fig, axes = plt.subplots(len(muestras), 2, figsize=(8, 8), layout="constrained", squeeze=False)
    for fila, (nombre, valores, chi, ks) in enumerate(muestras):
        ax, cdf = axes[fila]
        ax.bar(np.arange(len(chi["observadas"])), chi["observadas"], color="#345b85")
        ax.axhline(chi["esperada"], color="#b14725", linestyle="--", label="Esperada")
        ax.set(title=nombre, xlabel="Intervalo", ylabel="Frecuencia")
        ax.legend(fontsize=8)
        ordenados = np.sort(valores)
        cdf.step(np.r_[0, ordenados, 1], np.r_[0, np.arange(1, len(valores) + 1) / len(valores), 1],
                 where="post", label="Empírica")
        cdf.plot([0, 1], [0, 1], "--", color="#b14725", label="Uniforme")
        cdf.set(xlabel="u", ylabel="F(u)", title=f"D = {ks['estadistico']:.5f}")
        cdf.legend(fontsize=8)
    fig.savefig(raiz / "comparacion_distribuciones.png", dpi=200)
    plt.close(fig)
    fig, axes = plt.subplots(1, len(muestras), figsize=(8, 2.9), layout="constrained", squeeze=False)
    for ax, (nombre, valores, _, _) in zip(axes[0], muestras):
        limite = min(len(valores), 2000)
        ax.scatter(valores[:limite - 1], valores[1:limite], s=5, alpha=0.4)
        ax.set(title=nombre, xlabel="uᵢ", ylabel="uᵢ₊₁", xlim=(0, 1), ylim=(0, 1))
    fig.savefig(raiz / "comparacion_pares.png", dpi=200)
    plt.close(fig)

