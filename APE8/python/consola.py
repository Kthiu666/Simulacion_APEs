"""Responsabilidad: presentar la información en la consola."""
import pandas as pd


class ReporteConsola:
    """Formato de salida; no calcula ni genera datos."""

    @staticmethod
    def separador(titulo: str, primero: bool = False) -> None:
        if not primero:
            print()
        print("=" * 60)
        print(titulo)
        print("=" * 60)

    @staticmethod
    def uniformes(media: float, varianza: float, n: int) -> None:
        print(f"N = {n}")
        print(f"Media experimental    : {media:.5f}  (teórica 0.5)")
        print(f"Varianza experimental : {varianza:.5f}  (teórica {1/12:.5f})")

    @staticmethod
    def transformada(u, x, lamb: float, cantidad: int) -> None:
        print(f"Primeros {cantidad} valores de X:")
        for i, valor in enumerate(x[:cantidad], 1):
            print(f"  X[{i:2d}] = {valor:.5f}   (U = {u[i-1]:.5f})")
        print(f"Cantidad de datos generados: {len(x)}")

    @staticmethod
    def grafica_guardada(nombre: str) -> None:
        print(f"Gráfica guardada: {nombre}")

    @staticmethod
    def estadisticas(comparacion: dict) -> None:
        print(f"Media    experimental: {comparacion['media_exp']:.5f} | "
              f"teórica: {comparacion['media_teo']:.5f} | "
              f"error: {comparacion['error_media']:.3f} %")
        print(f"Varianza experimental: {comparacion['varianza_exp']:.5f} | "
              f"teórica: {comparacion['varianza_teo']:.5f} | "
              f"error: {comparacion['error_varianza']:.3f} %")

    @staticmethod
    def tabla_lambdas(filas: list) -> None:
        print(pd.DataFrame(filas).to_string(index=False))

    @staticmethod
    def final(directorio: str) -> None:
        print(f"\nListo. Resultados en: {directorio}")
