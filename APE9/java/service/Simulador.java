package service;

import config.Configuracion;
import model.Caso;
import model.Resultado;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;

/** Genera las muestras por aceptación-rechazo y calcula las estadísticas. */
public class Simulador {
    public List<Resultado> simular(Caso caso) {
        Random rnd = new Random(Configuracion.SEMILLA);
        double eficienciaTeorica = 100.0 / caso.getM();
        List<Resultado> resultados = new ArrayList<>();

        for (int n : Configuracion.TAMANOS) {
            int na = 0, nr = 0;
            double suma = 0;
            for (int i = 0; i < n; i++) {
                double x = rnd.nextDouble();            // candidato ~ g = U(0,1)
                double u = rnd.nextDouble();
                double r = caso.aplicarF(x) / caso.getM();  // f(x)/(M*g(x)), g=1
                if (u <= r) {
                    na++;
                    suma += x;
                } else {
                    nr++;
                }
            }
            resultados.add(new Resultado(n, na, nr, 100.0 * na / n, suma / na, eficienciaTeorica));
        }
        return resultados;
    }
}
