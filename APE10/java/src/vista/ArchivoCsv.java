package vista;

import modelo.Histograma;
import modelo.Muestra;

import java.io.File;
import java.io.IOException;
import java.io.PrintWriter;
import java.util.List;
import java.util.Locale;

// Guarda los resultados de Java en CSV, con el mismo formato que Python (Actividades 2 y 3).
// Locale.US hace que el decimal sea punto: con coma (como en español) se mezclaría con el separador del CSV.
public class ArchivoCsv {

    // Crea la carpeta si no existe y abre el archivo para escribir en UTF-8
    private PrintWriter abrir(String ruta) throws IOException {
        File archivo = new File(ruta);
        if (archivo.getParentFile() != null) {
            archivo.getParentFile().mkdirs();
        }
        return new PrintWriter(archivo, "UTF-8");
    }

    // Guarda una fila por distribución: n, candidatos, aceptados, media, varianza y desviación (12 decimales)
    public void guardarMedidas(String ruta, List<Muestra> muestras) throws IOException {
        try (PrintWriter escritor = abrir(ruta)) {          // el try cierra el archivo al terminar
            escritor.println("distribucion,n,intentos,aceptados,media,varianza,desviacion");
            for (Muestra m : muestras) {
                escritor.println(String.format(Locale.US, "%s,%d,%d,%d,%.12f,%.12f,%.12f",
                        m.distribucion.clave, m.datos.length, m.conteo.intentos, m.conteo.aceptados,
                        m.media, m.varianza, m.desviacion));
            }
        }
    }

    // Guarda una fila por intervalo de cada histograma: número, borde inferior, borde superior y frecuencia
    public void guardarHistogramas(String ruta, List<Muestra> muestras, List<Histograma> histogramas)
            throws IOException {
        try (PrintWriter escritor = abrir(ruta)) {
            escritor.println("distribucion,intervalo,limite_inferior,limite_superior,frecuencia");
            for (int j = 0; j < muestras.size(); j++) {     // las dos listas van en el mismo orden
                Histograma h = histogramas.get(j);
                for (int i = 0; i < h.frecuencias.length; i++) {
                    escritor.println(String.format(Locale.US, "%s,%d,%.12f,%.12f,%d",
                            muestras.get(j).distribucion.clave, i + 1, h.limites[i], h.limites[i + 1],
                            h.frecuencias[i]));
                }
            }
        }
    }
}
