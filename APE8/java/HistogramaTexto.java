import java.util.Locale;

/** Responsabilidad: dibujar densidades empíricas en la consola. */
public final class HistogramaTexto {

    private HistogramaTexto() {
    }

    public static void mostrar(double[] datos, int bins, double min, double max) {
        int[] conteo = new int[bins];
        double ancho = (max - min) / bins;
        int maximo = 1;
        for (double valor : datos) {
            int b = (int) ((valor - min) / ancho);
            if (b >= 0 && b < bins) {
                conteo[b]++;
                maximo = Math.max(maximo, conteo[b]);
            }
        }
        for (int i = 0; i < bins; i++) {
            double densidad = conteo[i] / (datos.length * ancho);
            int barras = (int) Math.round(40.0 * conteo[i] / maximo);
            System.out.printf(Locale.US, "[%5.2f,%5.2f) %-40s %.4f%n",
                    min + i * ancho, min + (i + 1) * ancho, "#".repeat(barras), densidad);
        }
    }
}
