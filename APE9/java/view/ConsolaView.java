package view;

import model.Caso;
import model.Resultado;

import java.util.List;
import java.util.Locale;

/** Muestra los resultados por consola. */
public class ConsolaView {
    public void mostrar(Caso caso, List<Resultado> resultados) {
        double et = 100.0 / caso.getM();
        System.out.println("=== " + caso.getNombre() + "  (M = " + (int) caso.getM()
                + ", eficiencia teórica = " + String.format(Locale.US, "%.2f", et) + "%) ===");
        System.out.printf(Locale.US, "%-12s %-10s %-11s %-12s %-10s%n",
                "Candidatos", "Aceptados", "Rechazados", "Eficiencia%", "Media");
        for (Resultado r : resultados) {
            System.out.printf(Locale.US, "%-12d %-10d %-11d %-12.2f %-10.4f%n",
                    r.getCandidatos(), r.getAceptados(), r.getRechazados(),
                    r.getEficiencia(), r.getMedia());
        }
        System.out.println();
    }

    public void mostrarMensajeFinal(String mensaje) {
        System.out.println(mensaje);
    }
}
