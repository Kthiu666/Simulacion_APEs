package ape5.service;

import ape5.domain.ParametrosLCG;
import java.util.ArrayList;
import java.util.List;

/**
 * Verifica las condiciones del teorema de Hull-Dobell para período completo P = m.
 */
public class AnalisisHullDobell {

    public record ResultadoHullDobell(
            boolean incrementoNoNulo,
            boolean mcdEsUno,
            boolean divisiblePorPrimosDeM,
            boolean divisiblePorCuatroSiAplica,
            boolean cumplePeriodoCompleto) {
    }

    public ResultadoHullDobell verificar(ParametrosLCG p) {
        boolean incrementoNoNulo = p.c() != 0;
        boolean mcdUno = mcd(p.c(), p.m()) == 1L;
        List<Long> primos = factoresPrimos(p.m());

        boolean divPrimos = true;
        for (long primo : primos) {
            if ((p.a() - 1) % primo != 0) {
                divPrimos = false;
                break;
            }
        }
        boolean divCuatro = (p.m() % 4 != 0) || ((p.a() - 1) % 4 == 0);
        boolean cumple = incrementoNoNulo && mcdUno && divPrimos && divCuatro;

        return new ResultadoHullDobell(incrementoNoNulo, mcdUno, divPrimos, divCuatro, cumple);
    }

    private static long mcd(long x, long y) {
        long a = Math.abs(x);
        long b = Math.abs(y);
        while (b != 0) {
            long resto = a % b;
            a = b;
            b = resto;
        }
        return a;
    }

    private static List<Long> factoresPrimos(long n) {
        List<Long> factores = new ArrayList<>();
        long resto = n;
        long d = 2;
        while (d * d <= resto) {
            if (resto % d == 0) {
                factores.add(d);
                while (resto % d == 0) {
                    resto /= d;
                }
            }
            d += (d == 2) ? 1 : 2;
        }
        if (resto > 1) {
            factores.add(resto);
        }
        return factores;
    }
}
