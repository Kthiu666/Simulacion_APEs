/** Generador LCG de 32 bits con la misma recurrencia que Python. */
public final class GeneradorLCG {
    public static final long MODULO = 1L << 32;
    private static final long MULTIPLICADOR = 1664525L;
    private static final long INCREMENTO = 1013904223L;
    private long estado;

    public GeneradorLCG(long semilla) {
        if (semilla < 0 || semilla >= MODULO) {
            throw new IllegalArgumentException("Semilla fuera del rango de 32 bits.");
        }
        estado = semilla;
    }

    public double siguiente() {
        // El producto máximo cabe en long; la máscara equivale a módulo 2^32.
        estado = (MULTIPLICADOR * estado + INCREMENTO) & 0xFFFFFFFFL;
        return (double) estado / MODULO;
    }

    /** Estado entero para verificar la secuencia exportada. */
    public long getEstado() {
        return estado;
    }
}
