package model;

import java.util.function.DoubleUnaryOperator;

/** Parámetros de una distribución objetivo y de su propuesta. */
public final class Caso {
    private final String nombre;
    private final DoubleUnaryOperator f;
    private final double m;
    private final String csv;

    public Caso(String nombre, DoubleUnaryOperator f, double m, String csv) {
        this.nombre = nombre;
        this.f = f;
        this.m = m;
        this.csv = csv;
    }

    public String getNombre() {
        return nombre;
    }

    public double aplicarF(double x) {
        return f.applyAsDouble(x);
    }

    public double getM() {
        return m;
    }

    public String getCsv() {
        return csv;
    }
}
