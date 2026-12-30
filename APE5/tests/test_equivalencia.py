"""Pruebas de integración: equivalencia exacta Python vs Java y flujo completo."""

from __future__ import annotations

from pathlib import Path
import sys
import tempfile
import unittest

_RUTA_PYTHON = str(Path(__file__).resolve().parents[1] / "python")
if _RUTA_PYTHON not in sys.path:
    sys.path.insert(0, _RUTA_PYTHON)

from ape5.config import (
    CANTIDAD_VALORES,
    DIR_JAVA_BUILD,
    DIR_JAVA_SRC,
    SEMILLA_ALTERNATIVA,
    SEMILLA_PRINCIPAL,
    parametros_principales,
)
from ape5.services.orquestador import OpcionesEjecucion, ServicioPractica05


class TestEquivalenciaPythonJava(unittest.TestCase):
    def test_equivalencia_exacta_ambas_semillas(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dir_tmp = Path(tmp)
            opciones = OpcionesEjecucion(
                parametros_principales=parametros_principales(SEMILLA_PRINCIPAL),
                semilla_alternativa=SEMILLA_ALTERNATIVA,
                cantidad=CANTIDAD_VALORES,
                incluir_java=True,
                generar_graficas=False,
                dir_resultados=dir_tmp / "resultados",
                dir_graficas=dir_tmp / "graficas",
                dir_java_src=DIR_JAVA_SRC,
                dir_java_build=DIR_JAVA_BUILD,
            )
            resultado = ServicioPractica05().ejecutar(opciones)

            self.assertIsNotNone(resultado.comparacion_principal)
            self.assertIsNotNone(resultado.comparacion_alternativa)

            comp_p = resultado.comparacion_principal
            comp_a = resultado.comparacion_alternativa
            assert comp_p is not None and comp_a is not None

            self.assertTrue(comp_p.es_equivalente)
            self.assertEqual(comp_p.coincidencias_estados, CANTIDAD_VALORES)
            self.assertEqual(comp_p.coincidencias_uniformes, CANTIDAD_VALORES)
            self.assertEqual(comp_p.diferencia_maxima, 0.0)
            self.assertEqual(len(comp_p.primeras_observaciones), 20)

            self.assertTrue(comp_a.es_equivalente)
            self.assertEqual(comp_a.coincidencias_estados, CANTIDAD_VALORES)
            self.assertEqual(comp_a.diferencia_maxima, 0.0)

            # Propiedades estadísticas esperadas para U(0, 1) con N = 10 000
            self.assertAlmostEqual(resultado.comparacion_semillas.estadisticas_a.media, 0.5, delta=0.02)
            self.assertAlmostEqual(
                resultado.comparacion_semillas.estadisticas_a.varianza, 1.0 / 12.0, delta=0.01
            )
            self.assertEqual(resultado.comparacion_semillas.estadisticas_a.estados_unicos, CANTIDAD_VALORES)
            self.assertEqual(resultado.comparacion_semillas.estadisticas_b.estados_unicos, CANTIDAD_VALORES)

            # Verificar que el resumen de texto y CSV clave se hayan creado
            self.assertTrue((dir_tmp / "resultados" / "comparacion_primeras_20_semilla_12345.csv").exists())
            self.assertTrue((dir_tmp / "resultados" / "analisis_periodo.csv").exists())
            self.assertTrue((dir_tmp / "resultados" / "resumen_ejecucion.txt").exists())


if __name__ == "__main__":
    unittest.main()
