package ape6;

/** Strategy: las dos pruebas comparten contrato, sin compartir sus algoritmos. */
public interface PruebaUniformidad {
    ResultadoPrueba evaluar(double[] valores);

    static void validar(double[] valores) {
        if (valores.length == 0) throw new IllegalArgumentException("Muestra vacia");
        for (double x : valores)
            if (!Double.isFinite(x) || x < 0 || x >= 1)
                throw new IllegalArgumentException("Valor fuera de [0,1)");
    }
}
