/** Modelo geométrico: conteo de puntos dentro del círculo unitario. */
public final class SimulacionMonteCarlo {
    private SimulacionMonteCarlo() {}

    public static long contarDentro(long n, long semilla) {
        if (n <= 0) {
            throw new IllegalArgumentException("El número de puntos debe ser positivo.");
        }
        GeneradorLCG generador = new GeneradorLCG(semilla);
        long dentro = 0;
        for (long i = 0; i < n; i++) {
            double x = 2.0 * generador.siguiente() - 1.0;
            double y = 2.0 * generador.siguiente() - 1.0;
            if (x * x + y * y <= 1.0) {
                dentro++;
            }
        }
        return dentro;
    }
}
