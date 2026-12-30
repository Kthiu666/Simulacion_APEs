package ape5.domain;

/**
 * Representa una observación generada: índice n, estado X(n) y valor normalizado U(n).
 */
public record ObservacionLCG(int indice, long estado, double uniforme) {
}
