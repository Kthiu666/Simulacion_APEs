"""PUNTO DE ENTRADA de la práctica 08 - Simulación.

Generación de variables aleatorias mediante la Transformada Inversa.
Ejecutar:  python main.py

Este archivo SOLO inicia el programa: la lógica vive en los módulos por
responsabilidad y la coordinación en servicio.py.
"""
from config import Configuracion
from servicio import ServicioPractica08


def main() -> None:
    """Inicia el caso de uso completo (generar, transformar, medir, graficar, guardar)."""
    ServicioPractica08(Configuracion()).ejecutar()


if __name__ == "__main__":
    main()
