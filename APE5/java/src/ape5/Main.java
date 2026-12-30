package ape5;

import ape5.config.Configuracion;
import ape5.service.ServicioPractica05;

/**
 * Punto de entrada de la implementación Java de la Práctica 05.
 */
public class Main {

    public static void main(String[] args) {
        try {
            Configuracion config = Configuracion.desdeArgumentos(args);
            ServicioPractica05 servicio = new ServicioPractica05();
            servicio.ejecutar(config);
        } catch (Exception ex) {
            System.err.println("Error: " + ex.getMessage());
            System.exit(1);
        }
    }
}
