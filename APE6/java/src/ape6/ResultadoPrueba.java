package ape6;

public record ResultadoPrueba(String prueba, double estadistico, double p,
                              double dMas, double dMenos, int gl) {
    public String decision(double alpha) {
        return p >= alpha ? "No se rechaza H0" : "Se rechaza H0";
    }
}
