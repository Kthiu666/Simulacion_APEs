package ape5.domain;

import java.math.BigInteger;

/**
 * Parámetros inmutables del Generador Congruencial Lineal:
 * X(n+1) = (a * X(n) + c) mod m.
 */
public record ParametrosLCG(long a, long c, long m, long semilla) {

    private static final long MAX_EXACT_DOUBLE = 1L << 53;

    public ParametrosLCG {
        if (m <= 1) {
            throw new IllegalArgumentException("El módulo m debe ser mayor que 1: " + m);
        }
        if (a < 0 || a >= m) {
            throw new IllegalArgumentException("El multiplicador a debe cumplir 0 <= a < m: " + a);
        }
        if (c < 0 || c >= m) {
            throw new IllegalArgumentException("El incremento c debe cumplir 0 <= c < m: " + c);
        }
        if (semilla < 0 || semilla >= m) {
            throw new IllegalArgumentException("La semilla debe cumplir 0 <= semilla < m: " + semilla);
        }
        if (m > MAX_EXACT_DOUBLE) {
            throw new IllegalArgumentException("El módulo m supera 2^53 y pierde precisión en double.");
        }
        BigInteger maximoIntermedio = BigInteger.valueOf(a)
                .multiply(BigInteger.valueOf(m - 1))
                .add(BigInteger.valueOf(c));
        if (maximoIntermedio.compareTo(BigInteger.valueOf(Long.MAX_VALUE)) > 0) {
            throw new IllegalArgumentException(
                    "Los parámetros a*(m-1)+c desbordan el rango de long (64 bits).");
        }
    }

    public ParametrosLCG conSemilla(long nuevaSemilla) {
        return new ParametrosLCG(a, c, m, nuevaSemilla);
    }
}
