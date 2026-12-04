import java.util.Locale;

/** Responsabilidad: dar formato a la salida; no calcula ni genera datos. */
public class ReporteConsola {

    public void separador(String titulo, boolean primero) {
        System.out.println((primero ? "" : "\n") + "=== " + titulo + " ===");
    }

    public void uniformes(double media, double varianza) {
        System.out.printf(Locale.US,
                "Media: %.5f (teórica 0.5)%nVarianza: %.5f (teórica %.5f)%n",
                media, varianza, 1.0 / 12);
    }

    public void transformada(double[] x) {
        for (int i = 0; i < 10; i++) {
            System.out.printf(Locale.US, "X[%2d] = %.5f%n", i + 1, x[i]);
        }
        System.out.println("Cantidad de datos generados: " + x.length);
    }

    public void medidas(double mediaExp, double varExp, double mediaTeo, double varTeo) {
        System.out.printf(Locale.US,
                "Media    exp=%.5f teo=%.5f error=%.3f%%%n",
                mediaExp, mediaTeo, Estadisticas.errorPorcentual(mediaExp, mediaTeo));
        System.out.printf(Locale.US,
                "Varianza exp=%.5f teo=%.5f error=%.3f%%%n",
                varExp, varTeo, Estadisticas.errorPorcentual(varExp, varTeo));
    }

    /** Cada fila contiene: lambda, media teórica, media exp., varianza teórica, varianza exp. */
    public void tablaLambdas(double[][] filas) {
        System.out.printf(Locale.US, "%-8s %-12s %-18s %-12s %-18s%n",
                "lambda", "media_teo", "media_exp", "var_teo", "var_exp");
        for (double[] fila : filas) {
            System.out.printf(Locale.US, "%-8.1f %-12.4f %-18.4f %-12.4f %-18.4f%n",
                    fila[0], fila[1], fila[2], fila[3], fila[4]);
        }
    }

    public void finalMensaje(String directorio) {
        System.out.println("\nArchivos CSV guardados en " + directorio);
    }
}
