/** Responsabilidad: calcular medidas experimentales, teóricas y errores. */
public final class Estadisticas {

    private Estadisticas() {
    }

    public static double media(double[] datos) {
        double suma = 0;
        for (double valor : datos) {
            suma += valor;
        }
        return suma / datos.length;
    }

    /** Varianza muestral con corrección de Bessel (n - 1). */
    public static double varianza(double[] datos) {
        double m = media(datos);
        double suma = 0;
        for (double valor : datos) {
            suma += (valor - m) * (valor - m);
        }
        return suma / (datos.length - 1);
    }

    public static double mediaTeorica(double lambda) {
        return 1 / lambda;
    }

    public static double varianzaTeorica(double lambda) {
        return 1 / (lambda * lambda);
    }

    public static double errorPorcentual(double experimental, double teorico) {
        return Math.abs(experimental - teorico) / teorico * 100;
    }
}
