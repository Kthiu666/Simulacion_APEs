package ape6;

/** Colas numéricas sin dependencias externas. Contrastadas con SciPy en Python. */
public final class Distribuciones {
    private Distribuciones() {}

    private static double logGamma(double x) {
        double[] coef = {676.5203681218851, -1259.1392167224028, 771.32342877765313,
            -176.61502916214059, 12.507343278686905, -0.13857109526572012,
            9.9843695780195716e-6, 1.5056327351493116e-7};
        double z = x - 1;
        double sum = 0.99999999999980993;
        for (int i = 0; i < coef.length; i++) sum += coef[i] / (z + i + 1);
        double t = z + 7.5;
        return 0.5 * Math.log(2 * Math.PI) + (z + 0.5) * Math.log(t) - t + Math.log(sum);
    }

    public static double chiCola(double estadistico, int gl) {
        if (estadistico == 0) return 1;
        double a = gl / 2.0, x = estadistico / 2;
        double factor = Math.exp(-x + a * Math.log(x) - logGamma(a));
        if (x < a + 1) {
            double term = 1 / a, sum = term;
            for (int i = 1; i < 100000; i++) {
                term *= x / (a + i);
                sum += term;
                if (Math.abs(term) < Math.abs(sum) * 1e-15) return limitar(1 - sum * factor);
            }
        } else {
            double tiny = 1e-300, b = x + 1 - a, c = 1 / tiny, d = 1 / b, h = d;
            for (int i = 1; i < 100000; i++) {
                double an = -i * (i - a);
                b += 2;
                d = an * d + b; if (Math.abs(d) < tiny) d = tiny;
                c = b + an / c; if (Math.abs(c) < tiny) c = tiny;
                d = 1 / d;
                double delta = d * c;
                h *= delta;
                if (Math.abs(delta - 1) < 1e-15) return limitar(h * factor);
            }
        }
        throw new ArithmeticException("Gamma no convergio");
    }

    public static double ksCola(double z) {
        if (z <= 0) return 1;
        if (z < 1.18) {
            double sum = 0;
            for (int j = 1; j < 10000; j++) {
                double term = Math.exp(-Math.pow(2 * j - 1, 2) * Math.PI * Math.PI / (8 * z * z));
                sum += term;
                if (term < 1e-16) break;
            }
            return limitar(1 - Math.sqrt(2 * Math.PI) / z * sum);
        }
        double sum = 0;
        for (int j = 1; j < 10000; j++) {
            double term = 2 * Math.exp(-2 * j * j * z * z);
            sum += j % 2 == 1 ? term : -term;
            if (term < 1e-16) break;
        }
        return limitar(sum);
    }

    private static double limitar(double x) { return Math.max(0, Math.min(1, x)); }
}
