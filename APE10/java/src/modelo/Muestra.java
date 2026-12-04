package modelo;

// Una muestra de una distribución con sus medidas experimentales.
// Cubre la Actividad 1 (generar N datos) y la Actividad 2 (media, varianza y desviación).
public class Muestra {

    public final Distribucion distribucion;
    public final double[] datos;
    public final Conteo conteo;
    public final double media;
    public final double varianza;
    public final double desviacion;

    // Genera n datos de la distribución con el generador recibido y calcula sus medidas
    public Muestra(Distribucion distribucion, int n, GeneradorLCG generador) {
        this.distribucion = distribucion;
        this.conteo = new Conteo();                 // aquí se cuentan los intentos de aceptación-rechazo
        this.datos = new double[n];
        for (int i = 0; i < n; i++) {
            datos[i] = distribucion.muestrear(generador, conteo);
        }
        this.media = Estadisticas.media(datos);
        this.varianza = Estadisticas.varianza(datos);
        this.desviacion = Math.sqrt(varianza);      // la desviación es la raíz de la varianza
    }

    // Devuelve aceptados / candidatos · 100, o NaN si la distribución no usa aceptación-rechazo.
    // El (double) evita la división entera, que daría 0.
    public double eficiencia() {
        return conteo.intentos > 0 ? (double) conteo.aceptados / conteo.intentos * 100 : Double.NaN;
    }
}
