import java.io.IOException;

/** Orquestador del caso de uso: coordina las clases sin duplicar responsabilidades. */
public class ServicioPractica08 {

    private final ReporteConsola consola = new ReporteConsola();
    private final GeneradorUniformes generador =
            new GeneradorUniformes(Configuracion.SEMILLA);
    private final ExportadorCSV exportador =
            new ExportadorCSV(Configuracion.DIRECTORIO_RESULTADOS);

    public void ejecutar() throws IOException {
        // 1. Uniformes
        consola.separador("1. UNIFORMES U(0,1)", true);
        double[] u = generador.generar(Configuracion.N);
        consola.uniformes(Estadisticas.media(u), Estadisticas.varianza(u));
        HistogramaTexto.mostrar(u, 10, 0, 1);

        // 2. Transformada inversa
        double lambda = Configuracion.LAMBDA;
        double[] x = TransformadaInversa.exponencial(u, lambda);
        consola.separador("2. TRANSFORMADA INVERSA (lambda=" + lambda + ")", false);
        consola.transformada(x);

        // 3. Histograma exponencial
        consola.separador("3. HISTOGRAMA EXPONENCIAL", false);
        HistogramaTexto.mostrar(x, 15, 0, 15);

        // 4. Medidas estadísticas
        consola.separador("4. MEDIDAS ESTADÍSTICAS", false);
        consola.medidas(Estadisticas.media(x), Estadisticas.varianza(x),
                Estadisticas.mediaTeorica(lambda), Estadisticas.varianzaTeorica(lambda));

        // 5. Diferentes valores de lambda
        consola.separador("5. DIFERENTES LAMBDA", false);
        double[][] filas = new double[Configuracion.TASAS.length][5];
        for (int i = 0; i < Configuracion.TASAS.length; i++) {
            double tasa = Configuracion.TASAS[i];
            double[] muestra = TransformadaInversa.exponencial(u, tasa);
            filas[i][0] = tasa;
            filas[i][1] = Estadisticas.mediaTeorica(tasa);
            filas[i][2] = Estadisticas.media(muestra);
            filas[i][3] = Estadisticas.varianzaTeorica(tasa);
            filas[i][4] = Estadisticas.varianza(muestra);
        }
        exportador.guardarTablaLambdas(filas);
        consola.tablaLambdas(filas);
        exportador.guardarMuestra(u, x);
        consola.finalMensaje(Configuracion.DIRECTORIO_RESULTADOS);
    }
}
