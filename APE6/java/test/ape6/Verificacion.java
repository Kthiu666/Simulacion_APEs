package ape6;

/** Vectores conocidos y exportación de una malla para contrastar colas con SciPy. */
public final class Verificacion {
    public static void main(String[] args) {
        GeneradorLCG g = new GeneradorLCG(new ParametrosLCG(42, 1664525, 1013904223, 4294967296L));
        long[] esperado = {1083814273L, 378494188L, 2479403867L, 955863294L, 1613448261L};
        for (long estado : esperado) {
            g.siguiente();
            if (g.estado() != estado) throw new AssertionError("Vector LCG incorrecto");
        }
        for (int gl : new int[]{1, 2, 9, 50})
            for (double x : new double[]{0, 0.1, 8, 16.919, 50, 100, 1000})
                System.out.println("chi2," + x + "," + gl + "," + Distribuciones.chiCola(x, gl));
        for (double z : new double[]{0, 0.1, 0.5, 1, 1.18, 1.5, 3, 10})
            System.out.println("ks," + z + ",0," + Distribuciones.ksCola(z));
    }
}
