package controlador;

import modelo.Distribucion;
import modelo.GeneradorLCG;
import modelo.Histograma;
import modelo.Muestra;
import modelo.Parametros;
import vista.ArchivoCsv;
import vista.Consola;

import java.io.IOException;
import java.util.ArrayList;
import java.util.List;

// Controlador: hace los pasos de la guía en orden (revisar, generar, mostrar, guardar).
// Cubre las Actividades 1 y 2 en Java; los valores están en modelo/Parametros.java.
public class Controlador {

    private static final String CARPETA_RESULTADOS = "resultados";

    // Ejecuta toda la parte Java, paso por paso
    public void ejecutar() {
        Consola consola = new Consola();

        // 0. Revisar los parámetros: si alguno no sirve, se dice cuál y el programa termina
        List<String> problemas = Parametros.validar();
        if (!problemas.isEmpty()) {
            for (String problema : problemas) {
                consola.mostrarMensaje("Parámetro no válido -> " + problema);
            }
            return;
        }
        consola.mostrarInicio(Parametros.N, Parametros.SEMILLA, Parametros.INTERVALOS);

        // Actividades 1 y 2: generar N datos de cada distribución y calcular sus medidas.
        // Las dos listas van en el mismo orden que las distribuciones.
        List<Muestra> muestras = new ArrayList<>();
        List<Histograma> histogramas = new ArrayList<>();
        for (Distribucion d : Distribucion.values()) {
            // Generador nuevo con la misma semilla para cada distribución: así cada una se puede repetir
            // sola y da lo mismo que en Python
            GeneradorLCG generador = new GeneradorLCG(Parametros.LCG_A, Parametros.LCG_C, Parametros.LCG_M,
                    Parametros.SEMILLA);
            Muestra muestra = new Muestra(d, Parametros.N, generador);
            muestras.add(muestra);
            histogramas.add(Histograma.de(muestra, Parametros.INTERVALOS));
        }
        consola.mostrarMedidas(muestras);
        consola.mostrarAceptacion(muestras);

        // Guardar los dos CSV que después lee Python para comparar.
        // Java obliga a decidir qué hacer si no se puede escribir el archivo: se avisa.
        ArchivoCsv archivo = new ArchivoCsv();
        try {
            archivo.guardarMedidas(CARPETA_RESULTADOS + "/medidas_java.csv", muestras);
            archivo.guardarHistogramas(CARPETA_RESULTADOS + "/histogramas_java.csv", muestras, histogramas);
            consola.mostrarMensaje("Resultados guardados en la carpeta resultados/.");
        } catch (IOException error) {
            consola.mostrarMensaje("No se pudieron guardar los CSV: " + error.getMessage());
        }
    }
}
