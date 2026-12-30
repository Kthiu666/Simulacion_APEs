"""Servicio de aplicación que coordina el flujo completo de la Práctica 05."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from ..config import (
    CANTIDAD_COMPARACION_INICIAL,
    DIR_GRAFICAS,
    DIR_JAVA_BUILD,
    DIR_JAVA_SRC,
    DIR_RESULTADOS,
    casos_estudio_periodo,
)
from ..domain import GeneradorLCG, ParametrosLCG
from ..infrastructure.repositorio_csv import RepositorioResultados
from ..presentation.consola import formatear_reporte
from .comparador import (
    ResultadoComparacionLenguajes,
    ResultadoComparacionSemillas,
    comparar_python_java,
    comparar_semillas,
)
from .periodo import ResultadoAnalisisPeriodo, analizar_periodo
from .puente_java import compilar_java, ejecutar_java


@dataclass(frozen=True)
class OpcionesEjecucion:
    """Parámetros de ejecución para el flujo de la práctica."""

    parametros_principales: ParametrosLCG
    semilla_alternativa: int
    cantidad: int
    incluir_java: bool = True
    generar_graficas: bool = True
    dir_resultados: Path = DIR_RESULTADOS
    dir_graficas: Path = DIR_GRAFICAS
    dir_java_src: Path = DIR_JAVA_SRC
    dir_java_build: Path = DIR_JAVA_BUILD


@dataclass(frozen=True)
class ResultadoPractica05:
    """Resumen consolidado de todos los resultados y archivos generados."""

    reporte_texto: str
    comparacion_principal: ResultadoComparacionLenguajes | None
    comparacion_alternativa: ResultadoComparacionLenguajes | None
    comparacion_semillas: ResultadoComparacionSemillas
    analisis_periodos: list[ResultadoAnalisisPeriodo]
    archivos_generados: list[Path]


class ServicioPractica05:
    """Orquesta generación, Java, comparaciones, período, CSV y gráficas."""

    def ejecutar(self, opciones: OpcionesEjecucion) -> ResultadoPractica05:
        repositorio = RepositorioResultados(opciones.dir_resultados)
        archivos: list[Path] = []

        # 1. Generar 10 000 valores en Python (semilla principal y alternativa)
        param_principal = opciones.parametros_principales
        param_alternativo = param_principal.con_semilla(opciones.semilla_alternativa)

        sec_py_principal = GeneradorLCG(param_principal).generar_secuencia(opciones.cantidad)
        sec_py_alternativa = GeneradorLCG(param_alternativo).generar_secuencia(opciones.cantidad)

        archivos.append(
            repositorio.guardar_secuencia("python", param_principal.semilla, sec_py_principal)
        )
        archivos.append(
            repositorio.guardar_secuencia("python", param_alternativo.semilla, sec_py_alternativa)
        )

        # 2. Compilar y ejecutar Java con los mismos parámetros y comparar
        comp_principal: ResultadoComparacionLenguajes | None = None
        comp_alternativa: ResultadoComparacionLenguajes | None = None

        if opciones.incluir_java:
            compilar_java(opciones.dir_java_src, opciones.dir_java_build)
            ejecutar_java(
                dir_build=opciones.dir_java_build,
                parametros=param_principal,
                semilla_alternativa=param_alternativo.semilla,
                cantidad=opciones.cantidad,
                dir_salida=opciones.dir_resultados,
            )

            ruta_java_principal = repositorio.ruta_secuencia("java", param_principal.semilla)
            ruta_java_alternativa = repositorio.ruta_secuencia("java", param_alternativo.semilla)
            archivos.extend([ruta_java_principal, ruta_java_alternativa])

            sec_java_principal = repositorio.leer_secuencia(ruta_java_principal)
            sec_java_alternativa = repositorio.leer_secuencia(ruta_java_alternativa)

            comp_principal = comparar_python_java(
                semilla=param_principal.semilla,
                secuencia_python=sec_py_principal,
                secuencia_java=sec_java_principal,
                cantidad_detalle=CANTIDAD_COMPARACION_INICIAL,
            )
            comp_alternativa = comparar_python_java(
                semilla=param_alternativo.semilla,
                secuencia_python=sec_py_alternativa,
                secuencia_java=sec_java_alternativa,
                cantidad_detalle=CANTIDAD_COMPARACION_INICIAL,
            )
            archivos.append(repositorio.guardar_comparacion_primeras(comp_principal))
            archivos.append(repositorio.guardar_comparacion_primeras(comp_alternativa))

        # 3. Comparar semillas (principal vs alternativa)
        comp_semillas = comparar_semillas(
            semilla_a=param_principal.semilla,
            secuencia_a=sec_py_principal,
            semilla_b=param_alternativo.semilla,
            secuencia_b=sec_py_alternativa,
        )
        archivos.append(repositorio.guardar_comparacion_semillas(comp_semillas))

        # 4. Analizar período (teórico por Hull-Dobell + empírico en escenarios de contraste)
        casos = casos_estudio_periodo(param_principal, cantidad_muestra=opciones.cantidad)
        analisis_periodos = [analizar_periodo(caso) for caso in casos]
        archivos.append(repositorio.guardar_analisis_periodo(analisis_periodos))

        # 5. Graficar secuencia, distribución/pares, semillas y períodos
        if opciones.generar_graficas:
            from ..presentation.graficas import GeneradorGraficas

            graficador = GeneradorGraficas(opciones.dir_graficas)
            archivos.append(
                graficador.graficar_secuencia(sec_py_principal, param_principal.semilla)
            )
            archivos.append(
                graficador.graficar_distribucion_y_pares(
                    sec_py_principal, param_principal.semilla
                )
            )
            archivos.append(
                graficador.graficar_comparacion_semillas(
                    sec_py_principal, sec_py_alternativa, comp_semillas
                )
            )
            archivos.append(graficador.graficar_analisis_periodos(casos, analisis_periodos))

        # 6. Formatear y guardar reporte de ejecución
        reporte = formatear_reporte(
            parametros=param_principal,
            semilla_alternativa=param_alternativo.semilla,
            cantidad=opciones.cantidad,
            comparacion_principal=comp_principal,
            comparacion_alternativa=comp_alternativa,
            comparacion_semillas=comp_semillas,
            analisis_periodos=analisis_periodos,
        )
        archivos.append(repositorio.guardar_resumen_texto(reporte))

        return ResultadoPractica05(
            reporte_texto=reporte,
            comparacion_principal=comp_principal,
            comparacion_alternativa=comp_alternativa,
            comparacion_semillas=comp_semillas,
            analisis_periodos=analisis_periodos,
            archivos_generados=archivos,
        )
