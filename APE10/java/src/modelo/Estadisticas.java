package modelo;

// Media y varianza experimentales de una lista de datos (Actividad 2).
public class Estadisticas {

    // Devuelve la media: la suma de los datos dividida entre cuántos son
    public static double media(double[] datos) {
        double suma = 0;
        for (double x : datos) {
            suma += x;
        }
        return suma / datos.length;
    }

    // Devuelve la varianza poblacional: el promedio de (x - media)², dividiendo entre N y no entre N - 1
    public static double varianza(double[] datos) {
        double m = media(datos);                // primero la media, una sola vez
        double suma = 0;
        for (double x : datos) {
            suma += (x - m) * (x - m);
        }
        return suma / datos.length;
    }
}
