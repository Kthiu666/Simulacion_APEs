import config.Configuracion;
import model.Caso;
import model.Resultado;
import service.RepositorioCsv;
import service.Simulador;
import view.ConsolaView;

import java.io.IOException;
import java.util.List;

/**
 * Práctica 09 - Simulación: Aceptación-Rechazo de Von Neumann (Java).
 * Punto de entrada: solo orquesta las responsabilidades (modelo, simulación,
 * persistencia y vista).
 * Compilar: javac Main.java    Ejecutar: java Main
 * (o con JDK 11+: java Main.java)
 */
public class Main {
    public static void main(String[] args) throws IOException {
        List<Caso> casos = List.of(
                new Caso("Principal: f(x)=2x", x -> 2 * x, 2.0, "java_tabla_principal.csv"),
                new Caso("Complementaria: f(x)=3x^2", x -> 3 * x * x, 3.0, "java_tabla_complementaria.csv")
        );

        RepositorioCsv repositorio = new RepositorioCsv();
        repositorio.crearDirectorio();
        Simulador simulador = new Simulador();
        ConsolaView vista = new ConsolaView();

        for (Caso caso : casos) {
            List<Resultado> resultados = simulador.simular(caso);
            vista.mostrar(caso, resultados);
            repositorio.guardar(caso, resultados);
        }
        vista.mostrarMensajeFinal("CSV guardados en " + Configuracion.RESULTADOS);
    }
}
