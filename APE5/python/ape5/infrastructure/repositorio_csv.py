"""Persistencia en CSV y texto plano para secuencias, comparaciones y análisis."""

from __future__ import annotations

import csv
from pathlib import Path

from ..domain import ObservacionLCG
from ..services.comparador import (
    ResultadoComparacionLenguajes,
    ResultadoComparacionSemillas,
)
from ..services.periodo import ResultadoAnalisisPeriodo


class RepositorioResultados:
    """Gestiona la lectura y escritura de los archivos de salida en disco."""

    def __init__(self, dir_resultados: Path) -> None:
        self._dir = dir_resultados
        self._dir.mkdir(parents=True, exist_ok=True)

    @property
    def dir_resultados(self) -> Path:
        return self._dir

    def ruta_secuencia(self, lenguaje: str, semilla: int) -> Path:
        return self._dir / f"secuencia_{lenguaje}_semilla_{semilla}.csv"

    def guardar_secuencia(
        self,
        lenguaje: str,
        semilla: int,
        secuencia: list[ObservacionLCG],
    ) -> Path:
        ruta = self.ruta_secuencia(lenguaje, semilla)
        with ruta.open("w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["n", "X_n", "U_n"])
            for obs in secuencia:
                escritor.writerow([obs.indice, obs.estado, repr(obs.uniforme)])
        return ruta

    def leer_secuencia(self, ruta: Path) -> list[ObservacionLCG]:
        secuencia: list[ObservacionLCG] = []
        with ruta.open("r", newline="", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                secuencia.append(
                    ObservacionLCG(
                        indice=int(fila["n"]),
                        estado=int(fila["X_n"]),
                        uniforme=float(fila["U_n"]),
                    )
                )
        return secuencia

    def guardar_comparacion_primeras(
        self,
        comparacion: ResultadoComparacionLenguajes,
    ) -> Path:
        cantidad = len(comparacion.primeras_observaciones)
        ruta = self._dir / f"comparacion_primeras_{cantidad}_semilla_{comparacion.semilla}.csv"
        with ruta.open("w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(
                [
                    "n",
                    "X_python",
                    "X_java",
                    "U_python",
                    "U_java",
                    "diferencia_absoluta",
                    "coincide_exacto",
                ]
            )
            for fila in comparacion.primeras_observaciones:
                escritor.writerow(
                    [
                        fila.indice,
                        fila.estado_python,
                        fila.estado_java,
                        repr(fila.uniforme_python),
                        repr(fila.uniforme_java),
                        repr(fila.diferencia_absoluta),
                        "SI" if fila.coincide_exacto else "NO",
                    ]
                )
        return ruta

    def guardar_comparacion_semillas(
        self,
        comparacion: ResultadoComparacionSemillas,
    ) -> Path:
        ruta = self._dir / "comparacion_semillas.csv"
        with ruta.open("w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(
                [
                    "semilla",
                    "n",
                    "estados_unicos",
                    "media",
                    "error_media",
                    "varianza",
                    "error_varianza",
                    "desviacion_estandar",
                    "minimo",
                    "maximo",
                    "autocorrelacion_lag1",
                ]
            )
            for semilla, est in (
                (comparacion.semilla_a, comparacion.estadisticas_a),
                (comparacion.semilla_b, comparacion.estadisticas_b),
            ):
                escritor.writerow(
                    [
                        semilla,
                        est.cantidad,
                        est.estados_unicos,
                        f"{est.media:.10f}",
                        f"{est.error_media:.10f}",
                        f"{est.varianza:.10f}",
                        f"{est.error_varianza:.10f}",
                        f"{est.desviacion_estandar:.10f}",
                        f"{est.minimo:.10f}",
                        f"{est.maximo:.10f}",
                        f"{est.autocorrelacion_lag1:.10f}",
                    ]
                )
        return ruta

    def guardar_analisis_periodo(
        self,
        resultados: list[ResultadoAnalisisPeriodo],
    ) -> Path:
        ruta = self._dir / "analisis_periodo.csv"
        with ruta.open("w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(
                [
                    "caso",
                    "a",
                    "c",
                    "m",
                    "semilla",
                    "c_no_nulo",
                    "mcd_c_m_uno",
                    "div_primos_m",
                    "div_cuatro",
                    "cumple_hull_dobell",
                    "periodo_teorico_garantizado",
                    "pasos_evaluados",
                    "estados_unicos_observados",
                    "ciclo_detectado",
                    "preperiodo",
                    "periodo_empirico",
                    "estado_repetido",
                    "descripcion",
                ]
            )
            for res in resultados:
                hd = res.hull_dobell
                escritor.writerow(
                    [
                        res.nombre,
                        res.parametros.a,
                        res.parametros.c,
                        res.parametros.m,
                        res.parametros.semilla,
                        "SI" if hd.incremento_no_nulo else "NO",
                        "SI" if hd.mcd_c_m_es_uno else "NO",
                        "SI" if hd.a_menos_1_divisible_por_primos_de_m else "NO",
                        "SI" if hd.a_menos_1_divisible_por_4_si_m_es_multiplo_de_4 else "NO",
                        "SI" if hd.cumple_periodo_completo else "NO",
                        "" if res.periodo_teorico_garantizado is None else res.periodo_teorico_garantizado,
                        res.pasos_evaluados,
                        res.estados_unicos_observados,
                        "SI" if res.ciclo_detectado else "NO",
                        "" if res.preperiodo is None else res.preperiodo,
                        "" if res.periodo_empirico is None else res.periodo_empirico,
                        "" if res.estado_repetido is None else res.estado_repetido,
                        res.descripcion,
                    ]
                )
        return ruta

    def guardar_resumen_texto(self, contenido: str) -> Path:
        ruta = self._dir / "resumen_ejecucion.txt"
        ruta.write_text(contenido, encoding="utf-8")
        return ruta
