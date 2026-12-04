/** Responsabilidad: transformar uniformes en exponenciales mediante F⁻¹. */
public final class TransformadaInversa {

    private TransformadaInversa() {
    }

    /** X = -ln(1 - U) / lambda; valida que lambda > 0. */
    public static double[] exponencial(double[] u, double lambda) {
        if (lambda <= 0) {
            throw new IllegalArgumentException("lambda debe ser > 0");
        }
        double[] x = new double[u.length];
        for (int i = 0; i < u.length; i++) {
            x[i] = -Math.log(1 - u[i]) / lambda;
        }
        return x;
    }
}
