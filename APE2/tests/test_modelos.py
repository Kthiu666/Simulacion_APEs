"""Pruebas unitarias de los modelos de crecimiento poblacional (APE 2).

Ejecutar desde APE2/:  python -m unittest discover -s tests -v
"""

from pathlib import Path
import math
import sys
import unittest

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from modelos import (  # noqa: E402
    estimar_r,
    modelo_continuo_euler,
    modelo_deterministico,
    modelo_discreto,
    modelo_estocastico,
)

DATOS = [1000, 1100, 1250, 1400, 1600, 1850, 2100]
TIEMPO = np.arange(len(DATOS))


class TestModelos(unittest.TestCase):
    def test_estimar_r(self) -> None:
        self.assertAlmostEqual(estimar_r(DATOS), math.log(2.1) / 6, places=10)

    def test_deterministico_extremos(self) -> None:
        r = estimar_r(DATOS)
        t, p = modelo_deterministico(1000, r, TIEMPO)
        self.assertAlmostEqual(p[0], 1000.0)
        self.assertAlmostEqual(p[-1], 2100.0, places=6)
        self.assertEqual(t[-1], 6)

    def test_discreto_formula_cerrada(self) -> None:
        r = 0.1
        _, p = modelo_discreto(1000, r, TIEMPO)
        esperado = 1000 * (1 + r) ** np.arange(len(TIEMPO))
        np.testing.assert_allclose(p, esperado)

    def test_estocastico_reproducible_y_no_negativo(self) -> None:
        _, a = modelo_estocastico(1000, 0.12, 30, TIEMPO, seed=42)
        _, b = modelo_estocastico(1000, 0.12, 30, TIEMPO, seed=42)
        np.testing.assert_array_equal(a, b)
        _, c = modelo_estocastico(10, -0.9, 500, TIEMPO, seed=1)
        self.assertTrue(np.all(c >= 0))

    def test_euler_converge_al_reducir_dt(self) -> None:
        r = estimar_r(DATOS)
        exacto = 1000 * math.exp(r * 6)
        _, p1 = modelo_continuo_euler(1000, r, TIEMPO, 1.0)
        _, p2 = modelo_continuo_euler(1000, r, TIEMPO, 0.05)
        self.assertLess(abs(p2[-1] - exacto), abs(p1[-1] - exacto))

    def test_euler_dt_invalido(self) -> None:
        with self.assertRaises(ValueError):
            modelo_continuo_euler(1000, 0.1, TIEMPO, 0)


if __name__ == "__main__":
    unittest.main()
