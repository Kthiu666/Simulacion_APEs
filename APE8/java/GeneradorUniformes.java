import java.util.Random;

/** Responsabilidad: entregar números uniformes U(0,1) con semilla controlada. */
public class GeneradorUniformes {

    private final Random rnd;

    public GeneradorUniformes(long semilla) {
        this.rnd = new Random(semilla);
    }

    public double[] generar(int n) {
        double[] u = new double[n];
        for (int i = 0; i < n; i++) {
            u[i] = rnd.nextDouble();
        }
        return u;
    }
}
