package config;

import java.nio.file.Path;
import java.nio.file.Paths;

/** Parámetros globales de la simulación. */
public final class Configuracion {
    public static final long SEMILLA = 42L;
    public static final int[] TAMANOS = {1000, 5000, 10000};
    public static final Path RESULTADOS = Paths.get("..", "resultados");

    private Configuracion() {
    }
}
