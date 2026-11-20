package ape6;

public final class MonteCarlo {
    private MonteCarlo() {}
    public static long contarDentro(ParametrosLCG parametros, int n) {
        GeneradorLCG generador = new GeneradorLCG(parametros);
        long dentro = 0;
        for (int i = 0; i < n; i++) {
            double x = generador.siguiente(), y = generador.siguiente();
            if (x * x + y * y <= 1) dentro++;
        }
        return dentro;
    }
}
