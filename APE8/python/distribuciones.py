"""Responsabilidad: transformar uniformes en la distribución deseada."""
import numpy as np


class TransformadaInversa:
    """Implementa X = F⁻¹(U) para la distribución exponencial."""

    @staticmethod
    def validar_lambda(lamb: float) -> None:
        if lamb <= 0:
            raise ValueError("lambda debe ser mayor que cero")

    @classmethod
    def exponencial(cls, u, lamb: float):
        """X = -ln(1 - U) / lambda, con lambda > 0."""
        cls.validar_lambda(lamb)
        return -np.log(1.0 - u) / lamb
