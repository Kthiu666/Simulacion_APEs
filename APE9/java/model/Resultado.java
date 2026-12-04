package model;

/** Estadísticas de una corrida para un tamaño de muestra. */
public final class Resultado {
    private final int candidatos;
    private final int aceptados;
    private final int rechazados;
    private final double eficiencia;
    private final double media;
    private final double eficienciaTeorica;

    public Resultado(int candidatos, int aceptados, int rechazados, double eficiencia,
                     double media, double eficienciaTeorica) {
        this.candidatos = candidatos;
        this.aceptados = aceptados;
        this.rechazados = rechazados;
        this.eficiencia = eficiencia;
        this.media = media;
        this.eficienciaTeorica = eficienciaTeorica;
    }

    public int getCandidatos() {
        return candidatos;
    }

    public int getAceptados() {
        return aceptados;
    }

    public int getRechazados() {
        return rechazados;
    }

    public double getEficiencia() {
        return eficiencia;
    }

    public double getMedia() {
        return media;
    }

    public double getEficienciaTeorica() {
        return eficienciaTeorica;
    }
}
