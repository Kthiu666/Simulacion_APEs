/** Parámetros y rutas de la práctica. Un solo lugar para configurar el experimento. */
public final class Configuracion {

    public static final int N = 10_000;
    public static final long SEMILLA = 42L;
    public static final double LAMBDA = 0.5;
    public static final double[] TASAS = {0.5, 1.0, 2.0};

    public static final String DIRECTORIO_RESULTADOS = "../resultados";
    public static final String ARCHIVO_TABLA_LAMBDAS = "java_tabla_lambdas.csv";
    public static final String ARCHIVO_MUESTRA = "java_muestra_exponencial.csv";

    private Configuracion() {
    }
}
