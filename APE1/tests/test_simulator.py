"""Pruebas unitarias del modelo meteorológico (APE 1).

Ejecutar desde APE1/:  python -m unittest discover -s tests -v
"""

from pathlib import Path
import sys
import unittest

RAIZ = Path(__file__).resolve().parents[1]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from src.domain.entities import WeatherData  # noqa: E402
from src.services.simulator import RainSimulatorService  # noqa: E402
from src.strategies.rain_model import AdjustedRainModelStrategy, BaseRainModelStrategy  # noqa: E402
from src.strategies.temperature import LinearInterpolationTemperatureStrategy  # noqa: E402

DATASET = [
    WeatherData("06:00", 65, 40, 14),
    WeatherData("08:00", 70, 50, 16),
    WeatherData("10:00", 68, 45, 18),
    WeatherData("12:00", 60, 30, 22),
    WeatherData("14:00", 75, 70, 20),
    WeatherData("16:00", 85, 85, 18),
    WeatherData("18:00", 92, 95, 16),
    WeatherData("20:00", 88, 90, 17),
    WeatherData("22:00", 80, 75, 15),
]


class TestFactorTemperatura(unittest.TestCase):
    def setUp(self) -> None:
        self.estrategia = LinearInterpolationTemperatureStrategy()

    def test_valores_tabulados(self) -> None:
        for temp, esperado in [(14, 0.80), (16, 0.70), (18, 0.60), (20, 0.50), (22, 0.40)]:
            self.assertAlmostEqual(self.estrategia.calculate_tf(temp), esperado, places=4)

    def test_interpolacion_no_tabulados(self) -> None:
        self.assertAlmostEqual(self.estrategia.calculate_tf(15), 0.75, places=4)
        self.assertAlmostEqual(self.estrategia.calculate_tf(17), 0.65, places=4)

    def test_limites(self) -> None:
        self.assertEqual(self.estrategia.calculate_tf(5), 1.00)
        self.assertEqual(self.estrategia.calculate_tf(35), 0.10)


class TestModelos(unittest.TestCase):
    def test_normalizacion(self) -> None:
        dato = WeatherData("06:00", 65, 40, 14)
        self.assertAlmostEqual(dato.H, 0.65)
        self.assertAlmostEqual(dato.N, 0.40)

    def test_modelo_base_fila_06h(self) -> None:
        indice = BaseRainModelStrategy().calculate_index(DATASET[0], 0.80)
        self.assertAlmostEqual(indice, 0.6050, places=4)

    def test_modelo_ajustado_fila_18h(self) -> None:
        indice = AdjustedRainModelStrategy().calculate_index(DATASET[6], 0.70)
        self.assertAlmostEqual(indice, 0.9754, places=4)


class TestSimulador(unittest.TestCase):
    def _simular(self, modelo):
        servicio = RainSimulatorService(LinearInterpolationTemperatureStrategy(), modelo)
        return servicio.run_simulation(DATASET)

    def test_indices_modelo_base(self) -> None:
        esperados = [0.6050, 0.6400, 0.5950, 0.4700, 0.6850, 0.8000, 0.8850, 0.8400, 0.7750]
        obtenidos = [r.index for r in self._simular(BaseRainModelStrategy())]
        for o, e in zip(obtenidos, esperados):
            self.assertAlmostEqual(o, e, places=4)

    def test_categorias_modelo_base(self) -> None:
        categorias = [r.category for r in self._simular(BaseRainModelStrategy())]
        self.assertEqual(
            categorias,
            [
                "Lluvia probable", "Lluvia probable", "Baja posibilidad", "Baja posibilidad",
                "Lluvia probable", "Lluvia", "Lluvia", "Lluvia", "Lluvia",
            ],
        )

    def test_modelo_ajustado_eleva_indice_con_alta_humedad(self) -> None:
        base = self._simular(BaseRainModelStrategy())
        ajustado = self._simular(AdjustedRainModelStrategy())
        for b, a in zip(base, ajustado):
            if b.data.H >= 0.75 and b.data.N >= 0.70:
                self.assertGreater(a.index, b.index)

    def test_clasificacion_por_umbrales(self) -> None:
        servicio = RainSimulatorService(
            LinearInterpolationTemperatureStrategy(), BaseRainModelStrategy()
        )
        self.assertEqual(servicio._classify_index(0.39), "Sin lluvia")
        self.assertEqual(servicio._classify_index(0.40), "Baja posibilidad")
        self.assertEqual(servicio._classify_index(0.60), "Lluvia probable")
        self.assertEqual(servicio._classify_index(0.75), "Lluvia")


if __name__ == "__main__":
    unittest.main()
