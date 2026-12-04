package modelo;

// Función gamma Γ(x), que necesitan la densidad Beta y la constante M de la Gamma (Actividad 1).
// Java no trae una función gamma (Python sí: math.gamma), así que se calcula aquí con su definición.
public class Funciones {

    // Devuelve Γ(x) para x >= 1. Para enteros Γ(n) = (n - 1)!, por ejemplo Γ(5) = 4! = 24.
    // Definición: Γ(x) = integral de 0 a infinito de t^(x-1) · e^(-t) dt.
    // La integral se aproxima sumando rectángulos de ancho dt, con la altura tomada en el punto medio.
    // Se corta en t = 60 porque ahí e^(-60) ya es casi 0 y lo que falta no se nota (sirve hasta x = 20,
    // que es el tope que pone Parametros.validar).
    public static double gamma(double x) {
        double dt = 0.001;
        int pasos = 60000;                          // 60 / dt rectángulos
        double suma = 0.0;
        // El contador es un int y t se calcula desde él: si se fuera sumando dt a t,
        // el error de redondeo de cada suma se iría acumulando
        for (int i = 0; i < pasos; i++) {
            double t = (i + 0.5) * dt;              // punto medio del rectángulo i
            suma += Math.pow(t, x - 1) * Math.exp(-t);
        }
        return suma * dt;                           // altura total por el ancho de cada rectángulo
    }
}
