package ape6;

public final class ChiCuadrado implements PruebaUniformidad {
    private final int k;
    public ChiCuadrado(int k) {
        if (k < 2) throw new IllegalArgumentException("k debe ser >= 2");
        this.k = k;
    }

    public int[] frecuencias(double[] valores) {
        PruebaUniformidad.validar(valores);
        int[] observadas = new int[k];
        for (double x : valores) observadas[Math.min((int) (x * k), k - 1)]++;
        return observadas;
    }

    public ResultadoPrueba evaluar(double[] valores) {
        if (valores.length / (double) k < 5) throw new IllegalArgumentException("n/k debe ser >= 5");
        int[] observadas = frecuencias(valores);
        double esperada = valores.length / (double) k, estadistico = 0;
        for (int observada : observadas) estadistico += Math.pow(observada - esperada, 2) / esperada;
        return new ResultadoPrueba("chi2", estadistico, Distribuciones.chiCola(estadistico, k - 1), 0, 0, k - 1);
    }
}
