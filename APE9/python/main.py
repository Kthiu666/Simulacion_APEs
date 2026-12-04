"""Punto de entrada: orquesta simulación, consola, CSV y gráficas."""
from config.settings import RESULTADOS_DIR
from src.domain.casos import CASOS
from src.services.almacenamiento import guardar_tabla
from src.services.graficador import graficar_distribucion, graficar_eficiencia
from src.services.simulador import simular
from src.views.consola import mostrar_resumen


def main() -> None:
    RESULTADOS_DIR.mkdir(parents=True, exist_ok=True)
    resultados = {}
    for caso in CASOS.values():
        tabla, muestras = simular(caso)
        mostrar_resumen(caso, tabla)
        guardar_tabla(tabla, caso)
        graficar_distribucion(caso, muestras)
        resultados[caso.nombre] = (tabla, muestras)
        print()

    graficar_eficiencia(resultados)
    print(f"Listo. Resultados en: {RESULTADOS_DIR.resolve()}")


if __name__ == "__main__":
    main()
