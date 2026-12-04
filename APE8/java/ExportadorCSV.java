import java.io.File;
import java.io.FileWriter;
import java.io.IOException;
import java.io.PrintWriter;
import java.util.Locale;

/** Responsabilidad: escribir los CSV de resultados. */
public class ExportadorCSV {

    private final String directorio;

    public ExportadorCSV(String directorio) {
        this.directorio = directorio;
        new File(directorio).mkdirs();
    }

    /** Cada fila: lambda, media teórica, media exp., varianza teórica, varianza exp. */
    public void guardarTablaLambdas(double[][] filas) throws IOException {
        File archivo = new File(directorio, Configuracion.ARCHIVO_TABLA_LAMBDAS);
        try (PrintWriter pw = new PrintWriter(new FileWriter(archivo))) {
            pw.println("lambda,media_teorica,media_experimental,varianza_teorica,varianza_experimental");
            for (double[] fila : filas) {
                pw.printf(Locale.US, "%.1f,%.4f,%.4f,%.4f,%.4f%n",
                        fila[0], fila[1], fila[2], fila[3], fila[4]);
            }
        }
    }

    public void guardarMuestra(double[] u, double[] x) throws IOException {
        File archivo = new File(directorio, Configuracion.ARCHIVO_MUESTRA);
        try (PrintWriter pw = new PrintWriter(new FileWriter(archivo))) {
            pw.println("u,x");
            for (int i = 0; i < u.length; i++) {
                pw.printf(Locale.US, "%.6f,%.6f%n", u[i], x[i]);
            }
        }
    }
}
