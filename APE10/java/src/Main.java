// Punto de entrada del programa Java: crea el controlador y lo pone a trabajar.
// Se ejecuta desde la raíz del proyecto, porque guarda los archivos en resultados/.
import controlador.Controlador;

public class Main {
    // Lo primero que corre Java
    public static void main(String[] args) {
        new Controlador().ejecutar();
    }
}
