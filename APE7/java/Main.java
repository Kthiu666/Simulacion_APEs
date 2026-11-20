import java.io.IOException;
import java.nio.file.Path;
import java.util.HashSet;

/** Punto de entrada por consola y validación de parámetros. */
public final class Main {
    private Main() {}

    public static void main(String[] args) {
        long semilla = 2026;
        long[] muestras = {1000, 10000, 100000, 1000000};
        int repeticiones = 7;
        Path salida = Path.of("resultados");
        try {
            for (int i = 0; i < args.length; i++) {
                switch (args[i]) {
                    case "--semilla" -> semilla = Long.parseLong(args[++i]);
                    case "--repeticiones" -> repeticiones = Integer.parseInt(args[++i]);
                    case "--salida" -> salida = Path.of(args[++i]);
                    case "--muestras" -> {
                        int inicio = i + 1;
                        while (i + 1 < args.length && !args[i + 1].startsWith("--")) i++;
                        if (i < inicio) throw new IllegalArgumentException("Faltan muestras.");
                        muestras = new long[i - inicio + 1];
                        for (int j = 0; j < muestras.length; j++) muestras[j] = Long.parseLong(args[inicio + j]);
                    }
                    case "--help" -> {
                        System.out.println("java -cp build Main [--semilla 2026] [--muestras 1000 10000 100000 1000000]"
                                + " [--repeticiones 7] [--salida resultados]");
                        return;
                    }
                    default -> throw new IllegalArgumentException("Opción desconocida: " + args[i]);
                }
            }
            if (semilla < 0 || semilla >= GeneradorLCG.MODULO || repeticiones < 1) {
                throw new IllegalArgumentException("Semilla fuera de rango o repeticiones no positivas.");
            }
            HashSet<Long> vistos = new HashSet<>();
            for (long n : muestras) {
                if (n < 1 || !vistos.add(n)) throw new IllegalArgumentException("Muestras positivas y sin duplicados.");
            }
            Experimento.ejecutar(muestras, semilla, repeticiones, salida);
        } catch (IllegalArgumentException | IndexOutOfBoundsException | IOException e) {
            System.err.println("Error: " + e.getMessage() + " Consulte --help.");
            System.exit(1);
        }
    }
}
