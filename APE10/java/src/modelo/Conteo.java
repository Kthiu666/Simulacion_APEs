package modelo;

// Cuenta los candidatos probados y aceptados en la aceptación-rechazo (para la tasa de aceptación).
// Es un objeto porque Java pasa los int por valor: si se pasara un int al método muestrear,
// los cambios se perderían al salir. Con un objeto, el método suma sobre el mismo contador.
public class Conteo {
    public int intentos = 0;
    public int aceptados = 0;
}
