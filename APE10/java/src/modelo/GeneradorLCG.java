package modelo;

// Generador congruencial lineal (LCG): de aquí salen todos los números aleatorios del programa Java.
// Es la base de la Actividad 1. Fórmula: X(n+1) = (a · X(n) + c) mod m, y el uniforme es X(n+1) / m.
public class GeneradorLCG {

    // Se usa long y no int porque a · x llega a unos 7·10^15 y un int solo llega a unos 2·10^9
    private final long a;       // multiplicador
    private final long c;       // incremento
    private final long m;       // módulo: X siempre queda entre 0 y m - 1
    private long x;             // valor actual; al inicio es la semilla

    // Guarda las tres constantes y la semilla
    public GeneradorLCG(long a, long c, long m, long semilla) {
        this.a = a;
        this.c = c;
        this.m = m;
        this.x = semilla;
    }

    // Devuelve el siguiente número uniforme entre 0 y 1 (puede salir 0, pero nunca 1)
    public double siguiente() {
        // Nuevo X con la fórmula; el resto de dividir entre m lo deja entre 0 y m - 1
        x = (a * x + c) % m;
        // El (double) es necesario: long / long en Java es división entera y daría siempre 0
        return (double) x / m;
    }
}
