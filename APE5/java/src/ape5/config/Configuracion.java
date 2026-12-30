package ape5.config;

import ape5.domain.ParametrosLCG;
import java.nio.file.Path;
import java.nio.file.Paths;

/**
 * Parámetros por defecto y parseo de argumentos CLI para la implementación Java.
 */
public record Configuracion(
        ParametrosLCG parametrosPrincipales,
        long semillaAlternativa,
        int cantidad,
        Path dirSalida) {

    public static final long A_DEFECTO = 1664525L;
    public static final long C_DEFECTO = 1013904223L;
    public static final long M_DEFECTO = 4294967296L; // 2^32
    public static final long SEMILLA_PRINCIPAL = 12345L;
    public static final long SEMILLA_ALTERNATIVA = 54321L;
    public static final int CANTIDAD_DEFECTO = 10000;
    public static final int CANTIDAD_DETALLE = 20;

    public static Configuracion desdeArgumentos(String[] args) {
        long a = A_DEFECTO;
        long c = C_DEFECTO;
        long m = M_DEFECTO;
        long semilla = SEMILLA_PRINCIPAL;
        long semillaAlt = SEMILLA_ALTERNATIVA;
        int cantidad = CANTIDAD_DEFECTO;
        Path salida = Paths.get("resultados");

        for (int i = 0; i < args.length; i++) {
            String flag = args[i];
            if ("--help".equals(flag) || "-h".equals(flag)) {
                imprimirAyuda();
                System.exit(0);
            }
            if (i + 1 >= args.length) {
                throw new IllegalArgumentException("Falta el valor para el argumento: " + flag);
            }
            String valor = args[++i];
            switch (flag) {
                case "--a" -> a = Long.parseLong(valor);
                case "--c" -> c = Long.parseLong(valor);
                case "--m" -> m = Long.parseLong(valor);
                case "--semilla" -> semilla = Long.parseLong(valor);
                case "--semilla-alternativa" -> semillaAlt = Long.parseLong(valor);
                case "--cantidad" -> cantidad = Integer.parseInt(valor);
                case "--salida" -> salida = Paths.get(valor);
                default -> throw new IllegalArgumentException("Argumento desconocido: " + flag);
            }
        }

        ParametrosLCG parametros = new ParametrosLCG(a, c, m, semilla);
        // Validar también la semilla alternativa
        parametros.conSemilla(semillaAlt);
        if (cantidad <= 0) {
            throw new IllegalArgumentException("La cantidad debe ser positiva: " + cantidad);
        }

        return new Configuracion(parametros, semillaAlt, cantidad, salida);
    }

    private static void imprimirAyuda() {
        System.out.println("Uso: java -cp java/build ape5.Main [opciones]");
        System.out.println("  --a <long>                    Multiplicador a (defecto: 1664525)");
        System.out.println("  --c <long>                    Incremento c (defecto: 1013904223)");
        System.out.println("  --m <long>                    Módulo m (defecto: 4294967296)");
        System.out.println("  --semilla <long>              Semilla principal X0 (defecto: 12345)");
        System.out.println("  --semilla-alternativa <long>  Semilla alternativa (defecto: 54321)");
        System.out.println("  --cantidad <int>              Cantidad de valores N (defecto: 10000)");
        System.out.println("  --salida <ruta>               Carpeta de salida CSV (defecto: resultados)");
    }
}
