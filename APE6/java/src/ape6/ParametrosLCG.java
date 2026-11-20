package ape6;

import java.math.BigInteger;

public record ParametrosLCG(long semilla, long a, long c, long m) {
    public ParametrosLCG {
        if (m < 2 || m > (1L << 53) || semilla < 0 || semilla >= m || a < 0 || a >= m || c < 0 || c >= m)
            throw new IllegalArgumentException("Se requiere 2 <= m <= 2^53 y 0 <= semilla,a,c < m");
        BigInteger maximo = BigInteger.valueOf(a).multiply(BigInteger.valueOf(m - 1)).add(BigInteger.valueOf(c));
        if (maximo.compareTo(BigInteger.valueOf(Long.MAX_VALUE)) > 0)
            throw new IllegalArgumentException("La recurrencia excede long");
    }
}
