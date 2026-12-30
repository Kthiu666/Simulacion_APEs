package ape5.domain;

import java.util.ArrayList;
import java.util.List;

/**
 * Implementación del Generador Congruencial Lineal (LCG) equivalente a Python.
 */
public class GeneradorLCG {

    private final ParametrosLCG parametros;
    private long estado;

    public GeneradorLCG(ParametrosLCG parametros) {
        this.parametros = parametros;
        this.estado = parametros.semilla();
    }

    public ParametrosLCG getParametros() {
        return parametros;
    }

    public long getEstadoActual() {
        return estado;
    }

    public void reiniciar() {
        this.estado = parametros.semilla();
    }

    public long siguienteEstado() {
        this.estado = (parametros.a() * this.estado + parametros.c()) % parametros.m();
        return this.estado;
    }

    public double siguienteUniforme() {
        long nuevoEstado = siguienteEstado();
        return (double) nuevoEstado / (double) parametros.m();
    }

    public List<ObservacionLCG> generarSecuencia(int cantidad) {
        if (cantidad <= 0) {
            throw new IllegalArgumentException("La cantidad de valores debe ser positiva: " + cantidad);
        }
        List<ObservacionLCG> secuencia = new ArrayList<>(cantidad);
        double moduloDouble = (double) parametros.m();
        for (int idx = 1; idx <= cantidad; idx++) {
            long nuevoEstado = siguienteEstado();
            double uniforme = (double) nuevoEstado / moduloDouble;
            secuencia.add(new ObservacionLCG(idx, nuevoEstado, uniforme));
        }
        return secuencia;
    }
}
