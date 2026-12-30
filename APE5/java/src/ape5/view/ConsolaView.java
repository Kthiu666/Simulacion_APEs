package ape5.view;

import ape5.config.Configuracion;
import ape5.domain.ObservacionLCG;
import ape5.domain.ParametrosLCG;
import ape5.service.AnalisisEstadistico.ResumenEstadistico;
import ape5.service.AnalisisHullDobell.ResultadoHullDobell;
import java.nio.file.Path;
import java.util.List;
import java.util.Locale;

/**
 * Presentación en consola de los resultados generados en Java.
 */
public class ConsolaView {

    public void mostrarEncabezado(ParametrosLCG p, long semillaAlternativa, int cantidad) {
        System.out.println("========================================================================");
        System.out.println("APE 5 — GENERADOR CONGRUENCIAL LINEAL (IMPLEMENTACIÓN JAVA)");
        System.out.println("========================================================================");
        System.out.printf(
                Locale.US,
                "Parámetros: a=%d, c=%d, m=%d, N=%d | Semilla principal=%d | Alternativa=%d%n%n",
                p.a(),
                p.c(),
                p.m(),
                cantidad,
                p.semilla(),
                semillaAlternativa);
    }

    public void mostrarPrimerasObservaciones(long semilla, List<ObservacionLCG> secuencia) {
        int limite = Math.min(Configuracion.CANTIDAD_DETALLE, secuencia.size());
        System.out.printf(Locale.US, "--- Primeras %d observaciones (Java, semilla = %d) ---%n", limite, semilla);
        System.out.printf(Locale.US, "%3s | %12s | %14s%n", "n", "X_n", "U_n");
        System.out.println("------------------------------------");
        for (int i = 0; i < limite; i++) {
            ObservacionLCG obs = secuencia.get(i);
            System.out.printf(Locale.US, "%3d | %12d | %14.10f%n", obs.indice(), obs.estado(), obs.uniforme());
        }
        System.out.println();
    }

    public void mostrarResumen(
            long semilla,
            ResumenEstadistico estadistico,
            ResultadoHullDobell hullDobell,
            Path rutaCsv) {
        System.out.printf(Locale.US, "Resumen semilla %d (Java):%n", semilla);
        System.out.printf(
                Locale.US,
                "  N=%d | Únicos=%d | Media=%.8f | Varianza=%.8f | Desv=%.8f | Min=%.8f | Max=%.8f%n",
                estadistico.cantidad(),
                estadistico.estadosUnicos(),
                estadistico.media(),
                estadistico.varianza(),
                estadistico.desviacionEstandar(),
                estadistico.minimo(),
                estadistico.maximo());
        System.out.printf(
                Locale.US,
                "  Hull-Dobell: %s (c!=0:%s, mcd(c,m)=1:%s, primos:%s, div4:%s)%n",
                hullDobell.cumplePeriodoCompleto() ? "CUMPLE (P = m)" : "NO CUMPLE",
                hullDobell.incrementoNoNulo(),
                hullDobell.mcdEsUno(),
                hullDobell.divisiblePorPrimosDeM(),
                hullDobell.divisiblePorCuatroSiAplica());
        System.out.println("  CSV guardado en: " + rutaCsv.toAbsolutePath());
        System.out.println();
    }
}
