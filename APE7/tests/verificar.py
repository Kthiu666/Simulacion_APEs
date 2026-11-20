"""Pruebas del modelo, vector conocido del LCG y equivalencia entre lenguajes."""

import csv
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "python"))
from generador import GeneradorLCG  # noqa: E402
from simulacion import contar_dentro  # noqa: E402


class Verificacion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporal = tempfile.TemporaryDirectory()
        cls.ruta = Path(cls.temporal.name)
        fuentes = [str(ruta) for ruta in sorted((RAIZ / "java").glob("*.java"))]
        subprocess.run(["javac", "-encoding", "UTF-8", "-d", str(cls.ruta), *fuentes],
                       check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):
        cls.temporal.cleanup()

    def test_vector_conocido(self):
        generador = GeneradorLCG(0)
        # Valores de referencia de la recurrencia, sin usar random de Python.
        for esperado in (1013904223, 1196435762, 3519870697, 2868466484, 1649599747):
            u = generador.siguiente()
            self.assertEqual(generador.estado, esperado)
            self.assertEqual(u, esperado / 2**32)
            self.assertTrue(0 <= u < 1)

    def test_modelo_y_validacion(self):
        self.assertEqual(contar_dentro(1, 0), 1)  # Primer punto: (-0.528, -0.443).
        # Resultados anteriores a la separación: comprueban que el modelo no cambió.
        for n, esperado in ((1000, 789), (10000, 7820), (100000, 78414), (1000000, 785888)):
            with self.subTest(n=n):
                self.assertEqual(contar_dentro(n, 2026), esperado)
        with self.assertRaises(ValueError):
            contar_dentro(0, 2026)
        for semilla in (-1, 2**32):
            with self.assertRaises(ValueError):
                GeneradorLCG(semilla)

    def test_equivalencia_con_semillas_limite(self):
        for semilla in (0, 2026, 2**32 - 1):
            with self.subTest(semilla=semilla):
                destino = self.ruta / str(semilla)
                subprocess.run(["java", "-cp", str(self.ruta), "Main",
                                "--semilla", str(semilla), "--muestras", "1", "2", "10", "1000",
                                "--repeticiones", "2", "--salida", str(destino)],
                               check=True, capture_output=True, text=True)
                with (destino / "java.csv").open() as archivo:
                    for fila in csv.DictReader(archivo):
                        n = int(fila["n"])
                        dentro = contar_dentro(n, semilla)
                        self.assertEqual(dentro, int(fila["dentro"]))
                        self.assertEqual(float(fila["pi_estimado"]), 4 * dentro / n)
                        self.assertEqual(float(fila["error_absoluto"]), abs(4 * dentro / n - math.pi))
                generador = GeneradorLCG(semilla)
                with (destino / "secuencia_java.csv").open() as archivo:
                    for fila in csv.DictReader(archivo):
                        self.assertEqual(generador.siguiente(), float(fila["u"]))
                        self.assertEqual(generador.estado, int(fila["estado"]))

    def test_cli_rechaza_entradas_invalidas(self):
        comandos = [[sys.executable, str(RAIZ / "python/main.py")],
                    ["java", "-cp", str(self.ruta), "Main"]]
        for comando in comandos:
            for opciones in (["--semilla", "-1"], ["--semilla", str(2**32)],
                             ["--muestras", "0"], ["--repeticiones", "0"],
                             ["--muestras", "10", "10"], ["--muestras"], ["--semilla"]):
                with self.subTest(comando=comando[0], opciones=opciones):
                    proceso = subprocess.run(comando + opciones, capture_output=True, text=True)
                    self.assertNotEqual(proceso.returncode, 0)
                    self.assertNotIn("Traceback", proceso.stderr)
                    self.assertNotIn("Exception in thread", proceso.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
