package ape6;
import java.util.Arrays;

public final class KolmogorovSmirnov implements PruebaUniformidad {
    public ResultadoPrueba evaluar(double[] valores) {
        PruebaUniformidad.validar(valores);
        double[] ordenados = valores.clone();
        Arrays.sort(ordenados);
        int n = ordenados.length;
        double dMas = 0, dMenos = 0;
        for (int j = 0; j < n; j++) {
            int i = j + 1;
            dMas = Math.max(dMas, (double) i / n - ordenados[j]);
            dMenos = Math.max(dMenos, ordenados[j] - (double) (i - 1) / n);
        }
        double d = Math.max(dMas, dMenos);
        return new ResultadoPrueba("ks", d, Distribuciones.ksCola(Math.sqrt(n) * d), dMas, dMenos, 0);
    }
}
