package modelo;

import static modelo.Parametros.*;

// Las nueve distribuciones: cómo se genera cada una y sus valores teóricos.
// Cubre la Actividad 1 (generar) y la parte teórica de la Actividad 2 (media, varianza, eficiencia 1/M).
// Todas usan los números uniformes U del generador congruencial (GeneradorLCG).
public enum Distribucion {

    UNIFORME("uniforme", "Uniforme", false),
    BETA("beta", "Beta", false),
    ERLANG("erlang", "Erlang", false),
    TRIANGULAR("triangular", "Triangular", false),
    EXPONENCIAL("exponencial", "Exponencial", false),
    GAMMA("gamma", "Gamma", false),
    POISSON("poisson", "Poisson", true),
    JOHNSON("johnson", "Johnson SU", false),
    NORMAL("normal", "Normal", false);

    public final String clave;          // nombre corto para el CSV
    public final String nombre;         // nombre para mostrar
    public final boolean discreta;      // solo la Poisson es discreta

    // Constantes de la aceptación-rechazo. B_BETA va primero porque COTA_BETA la usa.
    // B = Γ(alfa)·Γ(beta) / Γ(alfa + beta) hace que el área bajo la densidad Beta sea 1.
    private static final double B_BETA = Funciones.gamma(BETA_ALFA) * Funciones.gamma(BETA_BETA)
            / Funciones.gamma(BETA_ALFA + BETA_BETA);
    private static final double MODA_BETA = (BETA_ALFA - 1) / (BETA_ALFA + BETA_BETA - 2);
    private static final double COTA_BETA = densidadBeta(MODA_BETA);               // M = f(moda)
    private static final double PICO_TRIANGULAR = 2 / (TRIANGULAR_B - TRIANGULAR_A);  // M · g(x)
    private static final double COTA_GAMMA = Math.pow(GAMMA_FORMA, GAMMA_FORMA) * Math.exp(-(GAMMA_FORMA - 1))
            / Funciones.gamma(GAMMA_FORMA);                                        // M de la Gamma

    // Guarda la clave, el nombre y si es discreta
    Distribucion(String clave, String nombre, boolean discreta) {
        this.clave = clave;
        this.nombre = nombre;
        this.discreta = discreta;
    }

    // ---------------------------------------------------------------- ayudas para generar

    // Devuelve un valor de la exponencial de tasa 1 con la Transformada Inversa: X = -ln(1 - U).
    // Se usa 1 - U porque U puede salir 0 exactamente y ln(0) no existe; 1 - U nunca es 0.
    private static double exponencialEstandar(GeneradorLCG gen) {
        return -Math.log(1 - gen.siguiente());
    }

    // Devuelve un valor de la normal estándar Z con aceptación-rechazo.
    //   Objetivo: |Z|, con f(x) = raíz(2/π) · e^(-x²/2) para x >= 0.
    //   Candidato: X exponencial de tasa 1, g(x) = e^(-x).
    //   f(x) / g(x) es mayor en x = 1, así que M = raíz(2e/π).
    //   Regla: U <= f(x) / (M · g(x)), que al simplificar queda U <= e^(-(x - 1)² / 2).
    //   Eficiencia teórica: 1/M = 76,02 %. Al final se le pone signo + o - al azar.
    private static double normalEstandar(GeneradorLCG gen, Conteo conteo) {
        while (true) {
            double x = exponencialEstandar(gen);                 // candidato X ~ Exp(1)
            double u = gen.siguiente();                          // uniforme para decidir
            conteo.intentos++;
            if (u <= Math.exp(-(x - 1) * (x - 1) / 2)) {         // regla simplificada
                conteo.aceptados++;
                return gen.siguiente() < 0.5 ? -x : x;           // un tercer uniforme da el signo
            }
        }
    }

    // Densidad Beta: x^(alfa-1) · (1-x)^(beta-1) / B dentro de (0, 1), y 0 fuera
    private static double densidadBeta(double x) {
        if (x <= 0 || x >= 1) {
            return 0.0;
        }
        return Math.pow(x, BETA_ALFA - 1) * Math.pow(1 - x, BETA_BETA - 1) / B_BETA;
    }

    // Densidad triangular: recta que sube antes de c y recta que baja después de c
    private static double densidadTriangular(double x) {
        double a = TRIANGULAR_A, c = TRIANGULAR_C, b = TRIANGULAR_B;
        if (x < a || x > b) {
            return 0.0;
        }
        if (x < c) {
            return 2 * (x - a) / ((b - a) * (c - a));
        }
        return 2 * (b - x) / ((b - a) * (b - c));
    }

    // ---------------------------------------------------------------- generar un valor

    // Devuelve un valor de esta distribución. Las explicaciones de cada método están en
    // python/modelo/distribucion.py; aquí se repiten los mismos pasos en el mismo orden.
    public double muestrear(GeneradorLCG gen, Conteo conteo) {
        switch (this) {
            case UNIFORME:
                // Método directo: a + (b - a)·U va de a a b
                return UNIFORME_A + (UNIFORME_B - UNIFORME_A) * gen.siguiente();
            case BETA:
                // Aceptación-rechazo: candidato uniforme en (0, 1), g(x) = 1, M = f(moda).
                // Regla U <= f(x) / M. Eficiencia 1/M.
                while (true) {
                    double x = gen.siguiente();                  // candidato
                    double u = gen.siguiente();                  // uniforme para decidir
                    conteo.intentos++;
                    if (u <= densidadBeta(x) / COTA_BETA) {
                        conteo.aceptados++;
                        return x;
                    }
                }
            case ERLANG: {
                // Suma de k exponenciales de tasa 1, dividida al final entre la tasa
                double suma = 0.0;
                for (int i = 0; i < ERLANG_K; i++) {
                    suma += exponencialEstandar(gen);
                }
                return suma / ERLANG_TASA;
            }
            case TRIANGULAR:
                // Aceptación-rechazo: candidato uniforme en (a, b), g(x) = 1/(b - a), M = 2.
                // Regla U <= f(x) / (M · g(x)) = f(x) / pico. Eficiencia 1/M = 50 %.
                while (true) {
                    double x = TRIANGULAR_A + (TRIANGULAR_B - TRIANGULAR_A) * gen.siguiente();
                    double u = gen.siguiente();
                    conteo.intentos++;
                    if (u <= densidadTriangular(x) / PICO_TRIANGULAR) {
                        conteo.aceptados++;
                        return x;
                    }
                }
            case EXPONENCIAL:
                // Transformada Inversa: -ln(1 - U) / tasa
                return exponencialEstandar(gen) / EXPONENCIAL_TASA;
            case GAMMA:
                // Aceptación-rechazo para Gamma(forma, 1): candidato exponencial con media = forma.
                // f/g es mayor en x = forma; M = forma^forma · e^(-(forma - 1)) / Γ(forma).
                // Regla simplificada: U <= (x/forma)^(forma-1) · e^(-(x - forma)(1 - 1/forma)).
                while (true) {
                    double x = GAMMA_FORMA * exponencialEstandar(gen);     // candidato con media = forma
                    double u = gen.siguiente();
                    conteo.intentos++;
                    double razon = Math.pow(x / GAMMA_FORMA, GAMMA_FORMA - 1)
                            * Math.exp(-(x - GAMMA_FORMA) * (1 - 1 / GAMMA_FORMA));
                    if (u <= razon) {
                        conteo.aceptados++;
                        return GAMMA_ESCALA * x;                           // se pasa a la escala pedida
                    }
                }
            case POISSON: {
                // Transformada Inversa discreta: se suman P(X = 0), P(X = 1), ... hasta pasar a U
                double u = gen.siguiente();
                int k = 0;
                double probabilidad = Math.exp(-POISSON_LAMBDA);           // P(X = 0)
                double acumulada = probabilidad;
                // Tope k < 100000 por seguridad: por redondeo la suma podría quedarse un poquito
                // debajo de 1 y, con U muy cercano a 1, el ciclo no terminaría
                while (u > acumulada && k < 100000) {
                    k++;
                    probabilidad *= POISSON_LAMBDA / k;                    // P(k) = P(k-1) · lambda / k
                    acumulada += probabilidad;
                }
                return (double) k;
            }
            case JOHNSON:
                // Se transforma una normal estándar: X = xi + lambda · sinh((Z - gamma) / delta)
                return JOHNSON_XI + JOHNSON_LAMBDA
                        * Math.sinh((normalEstandar(gen, conteo) - JOHNSON_GAMMA) / JOHNSON_DELTA);
            default:
                // NORMAL: X = mu + sigma · Z
                return NORMAL_MU + NORMAL_SIGMA * normalEstandar(gen, conteo);
        }
    }

    // ---------------------------------------------------------------- valores teóricos

    // Devuelve la media teórica con la fórmula de cada distribución
    public double mediaTeorica() {
        switch (this) {
            case UNIFORME:
                return (UNIFORME_A + UNIFORME_B) / 2;
            case BETA:
                return BETA_ALFA / (BETA_ALFA + BETA_BETA);
            case ERLANG:
                return ERLANG_K / ERLANG_TASA;
            case TRIANGULAR:
                return (TRIANGULAR_A + TRIANGULAR_B + TRIANGULAR_C) / 3;
            case EXPONENCIAL:
                return 1 / EXPONENCIAL_TASA;
            case GAMMA:
                return GAMMA_FORMA * GAMMA_ESCALA;
            case POISSON:
                return POISSON_LAMBDA;
            case JOHNSON:
                return JOHNSON_XI - JOHNSON_LAMBDA * Math.exp(1 / (2 * JOHNSON_DELTA * JOHNSON_DELTA))
                        * Math.sinh(JOHNSON_GAMMA / JOHNSON_DELTA);
            default:
                return NORMAL_MU;
        }
    }

    // Devuelve la varianza teórica con la fórmula de cada distribución
    public double varianzaTeorica() {
        switch (this) {
            case UNIFORME:
                return Math.pow(UNIFORME_B - UNIFORME_A, 2) / 12;
            case BETA:
                return BETA_ALFA * BETA_BETA
                        / (Math.pow(BETA_ALFA + BETA_BETA, 2) * (BETA_ALFA + BETA_BETA + 1));
            case ERLANG:
                return ERLANG_K / (ERLANG_TASA * ERLANG_TASA);
            case TRIANGULAR: {
                double a = TRIANGULAR_A, b = TRIANGULAR_B, c = TRIANGULAR_C;
                return (a * a + b * b + c * c - a * b - a * c - b * c) / 18;
            }
            case EXPONENCIAL:
                return 1 / (EXPONENCIAL_TASA * EXPONENCIAL_TASA);
            case GAMMA:
                return GAMMA_FORMA * GAMMA_ESCALA * GAMMA_ESCALA;
            case POISSON:
                return POISSON_LAMBDA;
            case JOHNSON: {
                double w = Math.exp(1 / (JOHNSON_DELTA * JOHNSON_DELTA));
                return JOHNSON_LAMBDA * JOHNSON_LAMBDA / 2 * (w - 1)
                        * (w * Math.cosh(2 * JOHNSON_GAMMA / JOHNSON_DELTA) + 1);
            }
            default:
                return NORMAL_SIGMA * NORMAL_SIGMA;
        }
    }

    // Devuelve la desviación estándar teórica: la raíz de la varianza
    public double desviacionTeorica() {
        return Math.sqrt(varianzaTeorica());
    }

    // Devuelve la eficiencia teórica 1/M en %, o NaN si la distribución no usa aceptación-rechazo
    public double eficienciaTeorica() {
        switch (this) {
            case BETA:
                return 100 / COTA_BETA;
            case TRIANGULAR:
                return 50.0;
            case GAMMA:
                return 100 / COTA_GAMMA;
            case JOHNSON:
            case NORMAL:
                return 100 / Math.sqrt(2 * Math.E / Math.PI);       // Johnson usa la misma normal
            default:
                return Double.NaN;
        }
    }
}
