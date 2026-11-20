package ape6;

/** Actividad 1: actualizar, normalizar y almacenar, sin incluir X0 como salida. */
public final class GeneradorLCG {
    private final ParametrosLCG parametros;
    private long estado;

    public GeneradorLCG(ParametrosLCG parametros) {
        this.parametros = parametros;
        this.estado = parametros.semilla();
    }

    public long estado() { return estado; }

    public double siguiente() {
        estado = (parametros.a() * estado + parametros.c()) % parametros.m();
        return (double) estado / parametros.m();
    }
}
