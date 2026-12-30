package ape5.infrastructure;

import ape5.domain.ObservacionLCG;
import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

/**
 * Exporta las secuencias generadas en Java a archivos CSV con formato exacto.
 */
public class RepositorioCsv {

    private final Path dirSalida;

    public RepositorioCsv(Path dirSalida) {
        this.dirSalida = dirSalida;
    }

    public Path guardarSecuencia(long semilla, List<ObservacionLCG> secuencia) throws IOException {
        Files.createDirectories(dirSalida);
        Path archivo = dirSalida.resolve("secuencia_java_semilla_" + semilla + ".csv");
        try (BufferedWriter writer = Files.newBufferedWriter(archivo, StandardCharsets.UTF_8)) {
            writer.write("n,X_n,U_n");
            writer.newLine();
            for (ObservacionLCG obs : secuencia) {
                writer.write(obs.indice() + "," + obs.estado() + "," + Double.toString(obs.uniforme()));
                writer.newLine();
            }
        }
        return archivo;
    }
}
