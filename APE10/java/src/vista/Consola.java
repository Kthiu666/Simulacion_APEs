package vista;

import modelo.Distribucion;
import modelo.Muestra;

import java.util.List;
import java.util.Locale;

// Todo lo que el programa Java escribe en la terminal (tablas de las Actividades 2 y 4).
// Locale.US hace que los decimales salgan con punto y no con coma, igual que en Python.
public class Consola {

    // Imprime el título y los valores generales
    public void mostrarInicio(int n, long semilla, int intervalos) {
        System.out.println("=== Análisis y generación de distribuciones de probabilidad (Java) ===");
        System.out.println("Muestras por distribución = " + n + "   Semilla = " + semilla
                + "   Intervalos del histograma = " + intervalos);
        System.out.println();
    }

    // Imprime la tabla de medias, varianzas y desviaciones teóricas y experimentales
    public void mostrarMedidas(List<Muestra> muestras) {
        System.out.println("Medidas estadísticas (T = teórica, E = experimental):");
        System.out.println(String.format("%-13s%10s%10s%10s%10s%10s%10s", "Distribución",
                "Media T", "Media E", "Var. T", "Var. E", "Desv. T", "Desv. E"));
        for (Muestra m : muestras) {
            Distribucion d = m.distribucion;
            System.out.println(String.format(Locale.US, "%-13s%10.4f%10.4f%10.4f%10.4f%10.4f%10.4f", d.nombre,
                    d.mediaTeorica(), m.media, d.varianzaTeorica(), m.varianza,
                    d.desviacionTeorica(), m.desviacion));
        }
        System.out.println();
    }

    // Imprime la eficiencia de las distribuciones que usan aceptación-rechazo (las demás se saltan)
    public void mostrarAceptacion(List<Muestra> muestras) {
        System.out.println("Tasas de aceptación (distribuciones que usan aceptación-rechazo):");
        System.out.println(String.format("%-13s%11s%11s%14s%11s%12s", "Distribución", "Candidatos",
                "Aceptados", "Eficiencia %", "Teórica %", "Diferencia"));
        for (Muestra m : muestras) {
            if (m.conteo.intentos == 0) {
                continue;
            }
            double teorica = m.distribucion.eficienciaTeorica();
            System.out.println(String.format(Locale.US, "%-13s%11d%11d%14.2f%11.2f%+12.2f",
                    m.distribucion.nombre, m.conteo.intentos, m.conteo.aceptados, m.eficiencia(), teorica,
                    m.eficiencia() - teorica));
        }
        System.out.println();
    }

    // Imprime un mensaje suelto
    public void mostrarMensaje(String texto) {
        System.out.println(texto);
    }
}
