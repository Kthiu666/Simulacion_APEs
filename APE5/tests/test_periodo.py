"""Pruebas unitarias para el teorema de Hull-Dobell y detección de períodos."""

from __future__ import annotations

from pathlib import Path
import sys
import unittest

_RUTA_PYTHON = str(Path(__file__).resolve().parents[1] / "python")
if _RUTA_PYTHON not in sys.path:
    sys.path.insert(0, _RUTA_PYTHON)

from ape5.config import CasoEstudioPeriodo, parametros_principales
from ape5.domain import ParametrosLCG
from ape5.services.periodo import analizar_periodo, factores_primos_unicos, verificar_hull_dobell


class TestAnalisisPeriodo(unittest.TestCase):
    def test_factores_primos_unicos(self) -> None:
        self.assertEqual(factores_primos_unicos(2**32), (2,))
        self.assertEqual(factores_primos_unicos(360), (2, 3, 5))
        self.assertEqual(factores_primos_unicos(97), (97,))

    def test_hull_dobell_lcg_principal(self) -> None:
        hd = verificar_hull_dobell(parametros_principales())
        self.assertTrue(hd.incremento_no_nulo)
        self.assertTrue(hd.mcd_c_m_es_uno)
        self.assertTrue(hd.a_menos_1_divisible_por_primos_de_m)
        self.assertTrue(hd.a_menos_1_divisible_por_4_si_m_es_multiplo_de_4)
        self.assertTrue(hd.cumple_periodo_completo)

    def test_periodo_completo_modulo_pequeno(self) -> None:
        caso = CasoEstudioPeriodo(
            nombre="completo_64",
            descripcion="Cumple Hull-Dobell",
            parametros=ParametrosLCG(a=5, c=3, m=64, semilla=1),
            max_pasos_busqueda=200,
        )
        res = analizar_periodo(caso)
        self.assertTrue(res.hull_dobell.cumple_periodo_completo)
        self.assertTrue(res.ciclo_detectado)
        self.assertEqual(res.preperiodo, 0)
        self.assertEqual(res.periodo_empirico, 64)
        self.assertEqual(res.periodo_teorico_garantizado, 64)

    def test_periodo_reducido_cuando_c_es_cero(self) -> None:
        caso = CasoEstudioPeriodo(
            nombre="multiplicativo_64",
            descripcion="c = 0 reduce el período máximo a m/4 = 16",
            parametros=ParametrosLCG(a=5, c=0, m=64, semilla=1),
            max_pasos_busqueda=200,
        )
        res = analizar_periodo(caso)
        self.assertFalse(res.hull_dobell.cumple_periodo_completo)
        self.assertTrue(res.ciclo_detectado)
        self.assertEqual(res.periodo_empirico, 16)
        self.assertEqual(res.preperiodo, 0)

    def test_colapso_a_punto_fijo(self) -> None:
        caso = CasoEstudioPeriodo(
            nombre="colapso",
            descripcion="Colapsa al estado 0",
            parametros=ParametrosLCG(a=4, c=0, m=64, semilla=3),
            max_pasos_busqueda=50,
        )
        res = analizar_periodo(caso)
        self.assertFalse(res.hull_dobell.cumple_periodo_completo)
        self.assertTrue(res.ciclo_detectado)
        self.assertEqual(res.periodo_empirico, 1)
        self.assertEqual(res.estado_repetido, 0)


if __name__ == "__main__":
    unittest.main()
