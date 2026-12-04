"""Orquestación de la práctica: coordina los módulos sin duplicar lógica."""
from config import Configuracion
from consola import ReporteConsola
from distribuciones import TransformadaInversa
from estadistica import Estadisticas
from generador import GeneradorUniformes
from graficos import Graficador
from persistencia import ExportadorCSV


class ServicioPractica08:
    """Caso de uso completo: generar, transformar, medir, graficar y guardar."""

    def __init__(self, configuracion: Configuracion):
        self._cfg = configuracion
        self._generador = GeneradorUniformes(configuracion.semilla)
        self._transformada = TransformadaInversa()
        self._estadisticas = Estadisticas()
        self._graficos = Graficador(configuracion.directorio_resultados)
        self._csv = ExportadorCSV(configuracion.directorio_resultados)
        self._consola = ReporteConsola()

    def _fila_lambda(self, lamb: float, x) -> dict:
        return {
            "lambda": lamb,
            "media_teorica": self._estadisticas.media_teorica(lamb),
            "media_experimental": round(self._estadisticas.media(x), 4),
            "varianza_teorica": self._estadisticas.varianza_teorica(lamb),
            "varianza_experimental": round(self._estadisticas.varianza(x), 4),
        }

    def ejecutar(self) -> None:
        cfg = self._cfg

        # 1. Uniformes
        self._consola.separador("1. GENERACIÓN DE UNIFORMES U(0,1)", primero=True)
        u = self._generador.generar(cfg.n)
        media_u = self._estadisticas.media(u)
        varianza_u = self._estadisticas.varianza(u)
        self._consola.uniformes(media_u, varianza_u, cfg.n)
        self._graficos.histograma_uniformes(u, cfg.histograma_uniforme)

        # 2. Transformada inversa
        self._consola.separador(f"2. TRANSFORMADA INVERSA (lambda = {cfg.lamb})")
        x = self._transformada.exponencial(u, cfg.lamb)
        self._consola.transformada(u, x, cfg.lamb, cfg.cantidad_primero)

        # 3. Muestra versus densidad teórica
        self._consola.separador("3. HISTOGRAMA vs DENSIDAD TEÓRICA")
        self._graficos.histograma_vs_teorica(x, cfg.lamb, cfg.histograma_vs_teorica)
        self._consola.grafica_guardada(cfg.histograma_vs_teorica)

        # 4. Medidas estadísticas
        self._consola.separador("4. COMPARACIÓN DE MEDIDAS ESTADÍSTICAS")
        comparacion = self._estadisticas.comparar(x, cfg.lamb)
        self._consola.estadisticas(comparacion)
        self._csv.guardar_comparacion(comparacion, cfg.comparacion_estadisticas_csv)

        # 5. Experimentación con varias tasas
        self._consola.separador("5. EXPERIMENTACIÓN CON DIFERENTES VALORES DE LAMBDA")
        muestras = {lamb: self._transformada.exponencial(u, lamb) for lamb in cfg.tasas}
        filas = [self._fila_lambda(lamb, muestras[lamb]) for lamb in cfg.tasas]
        self._graficos.comparacion_lambdas(muestras, cfg.tasas, cfg.comparacion_lambdas)
        self._csv.guardar_tabla_lambdas(filas, cfg.tabla_lambdas_csv)
        self._consola.tabla_lambdas(filas)
        self._consola.final(cfg.directorio_resultados)
