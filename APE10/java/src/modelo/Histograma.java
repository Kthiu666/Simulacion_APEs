package modelo;

// Histograma: cuenta cuántos datos caen en cada intervalo (todos del mismo ancho).
// Cubre la Actividad 3: de aquí sale el archivo histogramas_java.csv.
public class Histograma {

    public final double[] limites;      // bordes de los intervalos (intervalos + 1 valores)
    public final int[] frecuencias;     // cuántos datos hay en cada intervalo

    // Cuenta los datos en 'intervalos' partes iguales entre minimo y maximo
    public Histograma(double[] datos, int intervalos, double minimo, double maximo) {
        double ancho = (maximo - minimo) / intervalos;
        frecuencias = new int[intervalos];              // Java lo llena con ceros
        for (double x : datos) {
            if (x >= minimo && x <= maximo) {
                // Cuántos anchos completos hay desde el mínimo hasta x: ese es el número del intervalo.
                // El (int) corta los decimales. El máximo daría justo 'intervalos', que ya no existe;
                // el Math.min lo mete en el último intervalo.
                int i = Math.min((int) ((x - minimo) / ancho), intervalos - 1);
                frecuencias[i]++;
            }
        }
        limites = new double[intervalos + 1];
        for (int i = 0; i <= intervalos; i++) {
            limites[i] = minimo + i * ancho;
        }
    }

    // Devuelve el histograma de una muestra. Las continuas usan 'intervalos' partes entre el mínimo y el
    // máximo de los datos; la Poisson lleva un intervalo de ancho 1 centrado en cada entero.
    public static Histograma de(Muestra muestra, int intervalos) {
        double minimo = Double.MAX_VALUE, maximo = -Double.MAX_VALUE;
        for (double x : muestra.datos) {
            minimo = Math.min(minimo, x);
            maximo = Math.max(maximo, x);
        }
        if (muestra.distribucion.discreta) {
            int mayor = (int) maximo;                   // el k más grande que salió
            return new Histograma(muestra.datos, mayor + 1, -0.5, mayor + 0.5);
        }
        // Si todos los datos fueran iguales el ancho sería 0 y se dividiría entre 0
        if (maximo == minimo) {
            maximo = minimo + 1;
        }
        return new Histograma(muestra.datos, intervalos, minimo, maximo);
    }
}
