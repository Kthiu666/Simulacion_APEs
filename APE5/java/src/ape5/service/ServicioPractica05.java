package ape5.service;

import ape5.config.Configuracion;
import ape5.domain.GeneradorLCG;
import ape5.domain.ObservacionLCG;
import ape5.domain.ParametrosLCG;
import ape5.infrastructure.RepositorioCsv;
import ape5.service.AnalisisEstadistico.ResumenEstadistico;
import ape5.service.AnalisisHullDobell.ResultadoHullDobell;
import ape5.view.ConsolaView;
import java.io.IOException;
import java.nio.file.Path;
import java.util.List;

/**
 * Orquestador de la ejecución del LCG en Java para ambas semillas.
 */
public class ServicioPractica05 {

    private final AnalisisEstadistico analisisEstadistico = new AnalisisEstadistico();
    private final AnalisisHullDobell analisisHullDobell = new AnalisisHullDobell();
    private final ConsolaView consolaView = new ConsolaView();

    public void ejecutar(Configuracion config) throws IOException {
        ParametrosLCG principal = config.parametrosPrincipales();
        ParametrosLCG alternativa = principal.conSemilla(config.semillaAlternativa());
        RepositorioCsv repositorio = new RepositorioCsv(config.dirSalida());

        consolaView.mostrarEncabezado(principal, alternativa.semilla(), config.cantidad());

        procesarSemilla(principal, config.cantidad(), repositorio);
        procesarSemilla(alternativa, config.cantidad(), repositorio);
    }

    private void procesarSemilla(
            ParametrosLCG parametros,
            int cantidad,
            RepositorioCsv repositorio) throws IOException {
        GeneradorLCG generador = new GeneradorLCG(parametros);
        List<ObservacionLCG> secuencia = generador.generarSecuencia(cantidad);
        ResumenEstadistico estadistico = analisisEstadistico.calcular(secuencia);
        ResultadoHullDobell hullDobell = analisisHullDobell.verificar(parametros);
        Path rutaCsv = repositorio.guardarSecuencia(parametros.semilla(), secuencia);

        consolaView.mostrarPrimerasObservaciones(parametros.semilla(), secuencia);
        consolaView.mostrarResumen(parametros.semilla(), estadistico, hullDobell, rutaCsv);
    }
}
