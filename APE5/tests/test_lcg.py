"""Pruebas unitarias del dominio LCG y validación de parámetros."""

from __future__ import annotations

from pathlib import Path
import sys
import unittest

_RUTA_PYTHON = str(Path(__file__).resolve().parents[1] / "python")
if _RUTA_PYTHON not in sys.path:
    sys.path.insert(0, _RUTA_PYTHON)

from ape5.config import A_DEFECTO, C_DEFECTO, M_DEFECTO, SEMILLA_PRINCIPAL, parametros_principales
from ape5.domain import GeneradorLCG, ParametrosLCG


class TestGeneradorLCG(unittest.TestCase):
    def test_primeros_estados_calculados_a_mano(self) -> None:
        params = parametros_principales(SEMILLA_PRINCIPAL)
        gen = GeneradorLCG(params)
        sec = gen.generar_secuencia(3)

        x1_esperado = (A_DEFECTO * SEMILLA_PRINCIPAL + C_DEFECTO) % M_DEFECTO
        x2_esperado = (A_DEFECTO * x1_esperado + C_DEFECTO) % M_DEFECTO
        x3_esperado = (A_DEFECTO * x2_esperado + C_DEFECTO) % M_DEFECTO

        self.assertEqual([o.estado for o in sec], [x1_esperado, x2_esperado, x3_esperado])
        self.assertAlmostEqual(sec[0].uniforme, x1_esperado / M_DEFECTO, places=15)
        self.assertEqual([o.indice for o in sec], [1, 2, 3])

    def test_rango_normalizado_en_intervalo_semiabierto(self) -> None:
        gen = GeneradorLCG(parametros_principales())
        sec = gen.generar_secuencia(1000)
        for obs in sec:
            self.assertGreaterEqual(obs.uniforme, 0.0)
            self.assertLess(obs.uniforme, 1.0)

    def test_reproducibilidad_y_reinicio(self) -> None:
        params = parametros_principales(12345)
        gen = GeneradorLCG(params)
        primera = gen.generar_secuencia(50)
        gen.reiniciar()
        segunda = gen.generar_secuencia(50)
        self.assertEqual(primera, segunda)

    def test_cambio_de_semilla_produce_otra_secuencia(self) -> None:
        sec_a = GeneradorLCG(parametros_principales(12345)).generar_secuencia(20)
        sec_b = GeneradorLCG(parametros_principales(54321)).generar_secuencia(20)
        self.assertNotEqual([o.estado for o in sec_a], [o.estado for o in sec_b])

    def test_validacion_parametros_invalidos(self) -> None:
        with self.assertRaises(ValueError):
            ParametrosLCG(a=5, c=3, m=1, semilla=0)
        with self.assertRaises(ValueError):
            ParametrosLCG(a=-1, c=3, m=16, semilla=1)
        with self.assertRaises(ValueError):
            ParametrosLCG(a=5, c=16, m=16, semilla=1)
        with self.assertRaises(ValueError):
            ParametrosLCG(a=5, c=3, m=16, semilla=16)
        with self.assertRaises(ValueError):
            ParametrosLCG(a=10**10, c=1, m=10**10 + 7, semilla=1)

    def test_cantidad_no_positiva_rechazada(self) -> None:
        gen = GeneradorLCG(parametros_principales())
        with self.assertRaises(ValueError):
            gen.generar_secuencia(0)
        with self.assertRaises(ValueError):
            gen.generar_secuencia(-5)


if __name__ == "__main__":
    unittest.main()
