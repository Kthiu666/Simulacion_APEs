"""Implementación del Generador Congruencial Lineal (LCG)."""

from __future__ import annotations

from dataclasses import dataclass

from .parametros import ParametrosLCG


@dataclass(frozen=True)
class ObservacionLCG:
    """Representa una observación individual de la secuencia generada."""

    indice: int
    estado: int
    uniforme: float


class GeneradorLCG:
    """Generador Congruencial Lineal determinista: X_{n+1} = (a * X_n + c) mod m."""

    def __init__(self, parametros: ParametrosLCG) -> None:
        self._parametros = parametros
        self._estado = parametros.semilla

    @property
    def parametros(self) -> ParametrosLCG:
        return self._parametros

    @property
    def estado_actual(self) -> int:
        return self._estado

    def reiniciar(self) -> None:
        """Restaura el estado interno a la semilla inicial X0."""
        self._estado = self._parametros.semilla

    def siguiente_estado(self) -> int:
        """Avanza la recurrencia un paso y devuelve el nuevo estado X_n."""
        self._estado = (self._parametros.a * self._estado + self._parametros.c) % self._parametros.m
        return self._estado

    def siguiente_uniforme(self) -> float:
        """Avanza un paso y devuelve U_n = X_n / m en [0, 1)."""
        estado = self.siguiente_estado()
        return estado / self._parametros.m

    def generar_secuencia(self, n: int) -> list[ObservacionLCG]:
        """Genera n observaciones desde el estado actual."""
        if n <= 0:
            raise ValueError(f"La cantidad de valores n debe ser positiva (recibido: {n}).")

        m = self._parametros.m
        secuencia: list[ObservacionLCG] = []
        for idx in range(1, n + 1):
            estado = self.siguiente_estado()
            secuencia.append(ObservacionLCG(indice=idx, estado=estado, uniforme=estado / m))
        return secuencia
