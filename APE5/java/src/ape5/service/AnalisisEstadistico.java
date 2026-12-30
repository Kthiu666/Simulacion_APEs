package ape5.service;

import ape5.domain.ObservacionLCG;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

/**
 * Calcula medidas estadísticas descriptivas para una secuencia LCG normalizada.
 */
public class AnalisisEstadistico {

    public record ResumenEstadistico(
            int cantidad,
            int estadosUnicos,
            double media,
            double varianza,
            double desviacionEstandar,
            double minimo,
            double maximo) {
    }

    public ResumenEstadistico calcular(List<ObservacionLCG> secuencia) {
        if (secuencia.isEmpty()) {
            throw new IllegalArgumentException("La secuencia no puede estar vacía.");
        }
        int n = secuencia.size();
        Set<Long> unicos = new HashSet<>(n);
        double suma = 0.0;
        double minimo = Double.POSITIVE_INFINITY;
        double maximo = Double.NEGATIVE_INFINITY;

        for (ObservacionLCG obs : secuencia) {
            unicos.add(obs.estado());
            double u = obs.uniforme();
            suma += u;
            if (u < minimo) {
                minimo = u;
            }
            if (u > maximo) {
                maximo = u;
            }
        }

        double media = suma / n;
        double sumaCuadrados = 0.0;
        for (ObservacionLCG obs : secuencia) {
            double diff = obs.uniforme() - media;
            sumaCuadrados += diff * diff;
        }
        double varianza = sumaCuadrados / n;
        double desviacion = Math.sqrt(varianza);

        return new ResumenEstadistico(n, unicos.size(), media, varianza, desviacion, minimo, maximo);
    }
}
