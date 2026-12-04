package modelo;

import java.util.ArrayList;
import java.util.List;

// Aquí están todos los valores que se pueden cambiar en el programa Java (Actividad 1: parámetros y semilla).
// Tienen que ser iguales a los de python/modelo/parametros.py; allí está la justificación de cada uno.
public class Parametros {

    // ---------------------------------------------------------------- Ejecución
    public static final int N = 10000;                  // datos por distribución (la guía pide 10 000)
    public static final long SEMILLA = 12345;           // semilla fija: siempre salen los mismos resultados
    public static final int INTERVALOS = 40;            // barras del histograma de las continuas
    // Constantes del generador congruencial: X(n+1) = (LCG_A · X(n) + LCG_C) mod LCG_M
    public static final long LCG_A = 1664525L;
    public static final long LCG_C = 1013904223L;
    public static final long LCG_M = 4294967296L;       // 2^32

    // ---------------------------------------------------------------- Las nueve distribuciones
    public static final double UNIFORME_A = 2.0, UNIFORME_B = 6.0;
    public static final double BETA_ALFA = 2.0, BETA_BETA = 5.0;        // mayores que 1, suma <= 20
    public static final int ERLANG_K = 3;                               // de 1 a 20
    public static final double ERLANG_TASA = 0.5;
    public static final double TRIANGULAR_A = 1.0, TRIANGULAR_C = 3.0, TRIANGULAR_B = 8.0;
    public static final double EXPONENCIAL_TASA = 0.2;
    public static final double GAMMA_FORMA = 2.5, GAMMA_ESCALA = 2.0;   // forma de 1 a 20
    public static final double POISSON_LAMBDA = 4.0;
    public static final double JOHNSON_GAMMA = -1.0, JOHNSON_DELTA = 2.0;
    public static final double JOHNSON_XI = 0.0, JOHNSON_LAMBDA = 1.0;
    public static final double NORMAL_MU = 50.0, NORMAL_SIGMA = 10.0;

    // Revisa los valores de arriba y devuelve la lista de problemas (vacía si todo está bien)
    public static List<String> validar() {
        List<String> errores = new ArrayList<>();
        // Más de 2 millones de datos ya ocupa demasiada memoria
        if (!(N >= 1 && N <= 2000000)) {
            errores.add("N debe ser un entero entre 1 y 2000000 (ahora es " + N + ").");
        }
        // La semilla es el primer X del generador, así que tiene que estar entre 0 y LCG_M - 1
        if (!(SEMILLA >= 0 && SEMILLA < LCG_M)) {
            errores.add("SEMILLA debe ser un entero entre 0 y LCG_M - 1 (ahora es " + SEMILLA + ").");
        }
        if (!(LCG_A >= 1)) {
            errores.add("LCG_A debe ser un entero mayor o igual que 1 (ahora es " + LCG_A + ").");
        }
        if (!(LCG_C >= 0)) {
            errores.add("LCG_C debe ser un entero mayor o igual que 0 (ahora es " + LCG_C + ").");
        }
        if (!(LCG_M >= 2)) {
            errores.add("LCG_M debe ser un entero mayor o igual que 2 (ahora es " + LCG_M + ").");
        }
        // a·x + c se guarda en un long (máximo 2^63 - 1) y x siempre es menor que m.
        // Pedir a·m + c < 2^63 se escribe así para no desbordar el long al hacer la misma revisión.
        if (LCG_M >= 2 && LCG_A > (Long.MAX_VALUE - LCG_C) / LCG_M) {
            errores.add("LCG_A · LCG_M + LCG_C debe ser menor que 2^63 (si no, el long se desborda).");
        }
        if (!(INTERVALOS >= 1 && INTERVALOS <= 1000)) {
            errores.add("INTERVALOS debe ser un entero entre 1 y 1000 (ahora es " + INTERVALOS + ").");
        }
        // Reglas de las nueve distribuciones.
        // El tope de 20 en Beta, Erlang y Gamma es porque con valores más grandes las potencias y la función
        // gamma dan números enormes, y Funciones.gamma (que se integra hasta t = 60) deja de ser exacta.
        if (!(UNIFORME_A < UNIFORME_B)) {
            errores.add("Uniforme: se necesita a < b.");
        }
        if (!(BETA_ALFA > 1 && BETA_BETA > 1 && BETA_ALFA + BETA_BETA <= 20)) {
            errores.add("Beta: alfa y beta deben ser mayores que 1 y sumar 20 como máximo.");
        }
        if (!(ERLANG_K >= 1 && ERLANG_K <= 20 && ERLANG_TASA > 0)) {
            errores.add("Erlang: k debe ser un entero entre 1 y 20 y la tasa mayor que 0.");
        }
        if (!(TRIANGULAR_A < TRIANGULAR_C && TRIANGULAR_C < TRIANGULAR_B)) {
            errores.add("Triangular: se necesita a < c < b.");
        }
        if (!(EXPONENCIAL_TASA > 0)) {
            errores.add("Exponencial: la tasa debe ser mayor que 0.");
        }
        if (!(GAMMA_FORMA >= 1 && GAMMA_FORMA <= 20 && GAMMA_ESCALA > 0)) {
            errores.add("Gamma: la forma debe estar entre 1 y 20 y la escala ser mayor que 0.");
        }
        // Con lambda mayor que 745, e^(-lambda) se redondea a 0 y la Poisson ya no se puede generar así
        if (!(POISSON_LAMBDA > 0 && POISSON_LAMBDA <= 500)) {
            errores.add("Poisson: lambda debe estar entre 0 y 500.");
        }
        if (!(JOHNSON_DELTA > 0 && JOHNSON_LAMBDA > 0)) {
            errores.add("Johnson: delta y lambda deben ser mayores que 0.");
        }
        if (!(NORMAL_SIGMA > 0)) {
            errores.add("Normal: sigma debe ser mayor que 0.");
        }
        return errores;
    }
}
