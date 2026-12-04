"""Responsabilidad: calcular medidas experimentales y teóricas."""


class Estadisticas:
    """Medidas puntuales y errores relativos de la exponencial."""

    @staticmethod
    def media(datos):
        return datos.mean()

    @staticmethod
    def varianza(datos):
        """Varianza muestral con corrección de Bessel (n - 1)."""
        return datos.var(ddof=1)

    @staticmethod
    def media_teorica(lamb: float) -> float:
        return 1 / lamb

    @staticmethod
    def varianza_teorica(lamb: float) -> float:
        return 1 / lamb ** 2

    @staticmethod
    def error_porcentual(experimental: float, teorico: float) -> float:
        return abs(experimental - teorico) / teorico * 100

    @classmethod
    def comparar(cls, datos, lamb: float) -> dict:
        """Resumen completo de media, varianza y sus errores para lambda."""
        media_exp = cls.media(datos)
        var_exp = cls.varianza(datos)
        media_teo = cls.media_teorica(lamb)
        var_teo = cls.varianza_teorica(lamb)
        return {
            "media_exp": media_exp,
            "varianza_exp": var_exp,
            "media_teo": media_teo,
            "varianza_teo": var_teo,
            "error_media": cls.error_porcentual(media_exp, media_teo),
            "error_varianza": cls.error_porcentual(var_exp, var_teo),
        }
