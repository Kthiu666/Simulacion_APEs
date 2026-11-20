"""Verificación matemática e integración; ejecutar con unittest (sin pytest)."""
import csv
import io
import math
from pathlib import Path
import subprocess
import unittest
import numpy as np
from scipy.stats import chisquare, chi2, kstest, kstwobign
from ape6.generadores import FabricaGeneradores
from ape6.modelos import ParametrosLCG, validar_diseno
from ape6.pruebas import ChiCuadrado, KolmogorovSmirnov, decision
from ape6.experimento import compilar_java, cargar_configuracion, RAIZ
from ape6.montecarlo import estimar_pi


class PruebasMatematicas(unittest.TestCase):
    def test_vector_lcg_conocido_y_reinicio(self):
        p = ParametrosLCG("referencia", 42, 1664525, 1013904223, 2**32)
        estados, u = FabricaGeneradores.crear(p).generar(5)
        self.assertEqual(estados, [1083814273, 378494188, 2479403867, 955863294, 1613448261])
        self.assertEqual(u, [x / p.m for x in estados])
        self.assertEqual(estados, FabricaGeneradores.crear(p).generar(5)[0])

    def test_chi_fronteras_y_frecuencias(self):
        valores = [i / 10 for i in range(10)] * 10
        r = ChiCuadrado().evaluar(valores)
        self.assertEqual(r["observadas"], [10] * 10)
        self.assertEqual(r["estadistico"], 0)
        self.assertEqual(r["p"], 1)
        self.assertEqual(r["gl"], 9)

    def test_ks_ambos_lados_del_salto(self):
        r = KolmogorovSmirnov().evaluar([0.2])
        self.assertAlmostEqual(r["d_mas"], 0.8)
        self.assertAlmostEqual(r["d_menos"], 0.2)
        r = KolmogorovSmirnov().evaluar([0.0] * 50)
        self.assertEqual(r["estadistico"], 1)

    def test_contraste_scipy_en_todas_las_configuraciones(self):
        config, parametros = cargar_configuracion(RAIZ / "configuraciones.json")
        for p in parametros:
            with self.subTest(configuracion=p.nombre):
                _, valores = FabricaGeneradores.crear(p).generar(config["n"])
                chi = ChiCuadrado().evaluar(valores)
                ref_chi = chisquare(chi["observadas"])
                self.assertAlmostEqual(chi["estadistico"], ref_chi.statistic, places=10)
                self.assertAlmostEqual(chi["p"], ref_chi.pvalue, places=12)
                ks = KolmogorovSmirnov().evaluar(valores)
                ref_ks = kstest(valores, "uniform", method="asymp")
                self.assertAlmostEqual(ks["estadistico"], ref_ks.statistic, places=14)
                self.assertAlmostEqual(ks["p"], ref_ks.pvalue, places=12)

    def test_limitaciones_ciclo_uniforme_pero_dependiente(self):
        p = ParametrosLCG("ciclo", 0, 1, 1, 100)
        estados, u = FabricaGeneradores.crear(p).generar(10000)
        self.assertEqual(len(set(estados)), 100)
        self.assertEqual(u[:100], u[100:200])
        self.assertEqual(ChiCuadrado().evaluar(u)["estadistico"], 0)
        self.assertGreater(KolmogorovSmirnov().evaluar(u)["p"], 0.05)

    def test_entradas_invalidas(self):
        for muestra in ([], [-0.1] * 50, [1.0] * 50, [math.nan] * 50, [math.inf] * 50):
            with self.assertRaises(ValueError): ChiCuadrado().evaluar(muestra)
            with self.assertRaises(ValueError): KolmogorovSmirnov().evaluar(muestra)
        with self.assertRaises(ValueError): validar_diseno(10, 10, 0.05)
        with self.assertRaises(ValueError): validar_diseno(100, 10, math.nan)
        with self.assertRaises(ValueError): ParametrosLCG("mal", 0, 2**40, 1, 2**50)
        with self.assertRaises(ValueError): ParametrosLCG("mal", 100, 1, 1, 100)
        self.assertEqual(decision(0.05, 0.05), "No se rechaza H0")

    def test_pi_vector_manual(self):
        p = ParametrosLCG("manual", 0, 1, 1, 4)
        # Pares (.25,.5),(.75,0),(.25,.5),(.75,0): todos dentro.
        self.assertEqual(estimar_pi(p, 4), (4, 4.0))

    def test_java_vectores_y_colas_numericas(self):
        build = compilar_java()
        subprocess.run(["javac", "--release", "17", "-cp", str(build), "-d", str(build),
                        str(RAIZ / "java/test/ape6/Verificacion.java")], check=True)
        texto = subprocess.run(["java", "-cp", str(build), "ape6.Verificacion"], check=True, text=True, capture_output=True).stdout
        for prueba, x, gl, p in csv.reader(io.StringIO(texto)):
            ref = chi2.sf(float(x), int(gl)) if prueba == "chi2" else kstwobign.sf(float(x))
            self.assertTrue(math.isclose(float(p), ref, rel_tol=1e-10, abs_tol=1e-13), (prueba, x, gl, p, ref))


if __name__ == "__main__":
    unittest.main()
