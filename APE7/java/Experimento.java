import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.Locale;

/** Calentamiento, medición y exportación de los experimentos. */
public final class Experimento {
    // Evita que la JVM descarte el trabajo del calentamiento.
    private static volatile long resultadoCalentamiento;

    private Experimento() {}

    public static void ejecutar(long[] muestras, long semilla, int repeticiones,
                                 Path salida) throws IOException {
        Files.createDirectories(salida);
        for (int i = 0; i < 5; i++) {
            resultadoCalentamiento = SimulacionMonteCarlo.contarDentro(100000, semilla);
        }
        try (BufferedWriter resumen = Files.newBufferedWriter(salida.resolve("java.csv"), StandardCharsets.UTF_8);
             BufferedWriter detalle = Files.newBufferedWriter(salida.resolve("tiempos_java.csv"), StandardCharsets.UTF_8)) {
            resumen.write("n,semilla,dentro,pi_estimado,error_absoluto,tiempo_ms,tiempo_min_ms,tiempo_max_ms,repeticiones\n");
            detalle.write("n,repeticion,tiempo_ms,dentro\n");
            System.out.println("JAVA | Monte Carlo geométrico | semilla = " + semilla);
            System.out.printf("%10s %10s %14s %16s %13s%n", "N", "Dentro", "Pi estimado", "Error absoluto", "Mediana ms");
            for (long n : muestras) {
                for (int i = 0; i < 2; i++) {
                    resultadoCalentamiento = SimulacionMonteCarlo.contarDentro(n, semilla);
                }
                double[] tiempos = new double[repeticiones];
                long dentro = -1;
                for (int i = 0; i < repeticiones; i++) {
                    long inicio = System.nanoTime();
                    long conteo = SimulacionMonteCarlo.contarDentro(n, semilla);
                    tiempos[i] = (System.nanoTime() - inicio) / 1_000_000.0;
                    if (dentro >= 0 && dentro != conteo) {
                        throw new IllegalStateException("La secuencia no es reproducible.");
                    }
                    dentro = conteo;
                    detalle.write(String.format(Locale.ROOT, "%d,%d,%.9f,%d%n", n, i + 1, tiempos[i], dentro));
                }
                Arrays.sort(tiempos);
                double mediana = repeticiones % 2 == 0
                        ? (tiempos[repeticiones / 2 - 1] + tiempos[repeticiones / 2]) / 2.0
                        : tiempos[repeticiones / 2];
                double pi = 4.0 * dentro / n;
                double error = Math.abs(pi - Math.PI);
                resumen.write(String.format(Locale.ROOT, "%d,%d,%d,%.17g,%.17g,%.9f,%.9f,%.9f,%d%n",
                        n, semilla, dentro, pi, error, mediana, tiempos[0], tiempos[repeticiones - 1], repeticiones));
                System.out.printf(Locale.ROOT, "%10d %10d %14.9f %16.9f %13.6f%n", n, dentro, pi, error, mediana);
            }
        }
        try (BufferedWriter archivo = Files.newBufferedWriter(salida.resolve("secuencia_java.csv"), StandardCharsets.UTF_8)) {
            archivo.write("indice,estado,u\n");
            GeneradorLCG generador = new GeneradorLCG(semilla);
            for (int i = 1; i <= 20; i++) {
                double u = generador.siguiente();
                archivo.write(String.format(Locale.ROOT, "%d,%d,%.17g%n", i, generador.getEstado(), u));
            }
        }
    }
}
