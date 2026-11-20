package ape6;

import java.io.BufferedWriter;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;

/** Adaptador CLI y exportación. Solo se cronometra generación y conteo de puntos. */
public final class Main {
    private Main() {}
    private static volatile long resultadoVisible;

    public static void main(String[] args) throws Exception {
        if (args.length != 12)
            throw new IllegalArgumentException("Uso: n k alpha semilla a c m salida tamanos_pi repeticiones calentamientos modo");
        int n = Integer.parseInt(args[0]), k = Integer.parseInt(args[1]);
        double alpha = Double.parseDouble(args[2]);
        if (n < 1 || k < 2 || n / (double) k < 5 || !Double.isFinite(alpha) || alpha <= 0 || alpha >= 1)
            throw new IllegalArgumentException("Diseno invalido");
        ParametrosLCG parametros = new ParametrosLCG(Long.parseLong(args[3]), Long.parseLong(args[4]),
            Long.parseLong(args[5]), Long.parseLong(args[6]));
        Path salida = Path.of(args[7]);
        Files.createDirectories(salida);
        int repeticiones = Integer.parseInt(args[9]), calentamientos = Integer.parseInt(args[10]);
        if (repeticiones < 1 || calentamientos < 0) throw new IllegalArgumentException("Repeticiones invalidas");
        double[] valores = new double[n];
        GeneradorLCG generador = new GeneradorLCG(parametros);
        try (BufferedWriter w = Files.newBufferedWriter(salida.resolve("secuencia_java.csv"))) {
            w.write("i,estado,u\n");
            for (int i = 0; i < n; i++) {
                valores[i] = generador.siguiente();
                w.write((i + 1) + "," + generador.estado() + "," + valores[i] + "\n");
            }
        }
        try (BufferedWriter w = Files.newBufferedWriter(salida.resolve("pruebas_java.csv"))) {
            w.write("prueba,estadistico,p,d_mas,d_menos,gl,decision\n");
            for (PruebaUniformidad prueba : new PruebaUniformidad[]{new ChiCuadrado(k), new KolmogorovSmirnov()}) {
                ResultadoPrueba r = prueba.evaluar(valores);
                w.write(r.prueba() + "," + r.estadistico() + "," + r.p() + "," + r.dMas() + "," + r.dMenos() + "," + r.gl() + "," + r.decision(alpha) + "\n");
            }
        }
        try (BufferedWriter w = Files.newBufferedWriter(salida.resolve("frecuencias_java.csv"))) {
            w.write("intervalo,observada,esperada\n");
            int[] frecuencias = new ChiCuadrado(k).frecuencias(valores);
            for (int i = 0; i < k; i++) w.write(i + "," + frecuencias[i] + "," + n / (double) k + "\n");
        }
        if (args[11].equals("sin_pi")) return;
        if (!args[11].equals("pi")) throw new IllegalArgumentException("Modo debe ser pi o sin_pi");
        try (BufferedWriter w = Files.newBufferedWriter(salida.resolve("pi_java.csv"));
             BufferedWriter raw = Files.newBufferedWriter(salida.resolve("tiempos_java.csv"))) {
            w.write("n,dentro,pi,error,tiempo_ms\n");
            raw.write("n,repeticion,tiempo_ms\n");
            for (String tamano : args[8].split(",")) {
                int puntos = Integer.parseInt(tamano);
                if (puntos < 1) throw new IllegalArgumentException("N debe ser positivo");
                for (int i = 0; i < calentamientos; i++) resultadoVisible = MonteCarlo.contarDentro(parametros, puntos);
                double[] tiempos = new double[repeticiones];
                long dentro = 0;
                for (int i = 0; i < repeticiones; i++) {
                    long inicio = System.nanoTime();
                    dentro = MonteCarlo.contarDentro(parametros, puntos);
                    tiempos[i] = (System.nanoTime() - inicio) / 1e6;
                    resultadoVisible = dentro;
                    raw.write(puntos + "," + (i + 1) + "," + tiempos[i] + "\n");
                }
                Arrays.sort(tiempos);
                int mitad = repeticiones / 2;
                double mediana = repeticiones % 2 == 0 ? (tiempos[mitad - 1] + tiempos[mitad]) / 2 : tiempos[mitad];
                double pi = 4.0 * dentro / puntos;
                w.write(puntos + "," + dentro + "," + pi + "," + Math.abs(pi - Math.PI) + "," + mediana + "\n");
            }
        }
    }
}
