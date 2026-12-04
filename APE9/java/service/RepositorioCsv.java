package service;

import config.Configuracion;
import model.Caso;
import model.Resultado;

import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Locale;

/** Escribe las tablas de resultados en la carpeta de resultados. */
public class RepositorioCsv {
    public void crearDirectorio() throws IOException {
        Files.createDirectories(Configuracion.RESULTADOS);
    }

    public Path guardar(Caso caso, List<Resultado> resultados) throws IOException {
        Path destino = Configuracion.RESULTADOS.resolve(caso.getCsv());
        try (BufferedWriter bw = Files.newBufferedWriter(destino, StandardCharsets.UTF_8)) {
            bw.write("candidatos,aceptados,rechazados,eficiencia,eficiencia_teorica");
            bw.newLine();
            for (Resultado r : resultados) {
                bw.write(String.format(Locale.US, "%d,%d,%d,%.2f,%.2f%n",
                        r.getCandidatos(), r.getAceptados(), r.getRechazados(),
                        r.getEficiencia(), r.getEficienciaTeorica()));
            }
        }
        return destino;
    }
}
