"""Compila, ejecuta ambos lenguajes y documenta la sesión sin dependencias externas."""

import argparse
import csv
from datetime import datetime
import json
from pathlib import Path
import platform
import subprocess
import sys

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "python"))
from experimento import guardar_csv  # noqa: E402


def leer_csv(ruta: Path) -> list[dict]:
    with ruta.open(encoding="utf-8", newline="") as archivo:
        return list(csv.DictReader(archivo))


def comparar(salida: Path) -> list[dict]:
    python = leer_csv(salida / "python.csv")
    java = leer_csv(salida / "java.csv")
    if len(python) != len(java):
        raise ValueError("Los programas no ejecutaron los mismos experimentos.")
    comparacion = []
    for p, j in zip(python, java):
        for campo in ("n", "semilla", "dentro", "repeticiones"):
            if int(p[campo]) != int(j[campo]):
                raise ValueError(f"No coincide {campo}: {p[campo]} / {j[campo]}")
        for campo in ("pi_estimado", "error_absoluto"):
            if float(p[campo]) != float(j[campo]):
                raise ValueError(f"No coincide {campo}.")
        tp, tj = float(p["tiempo_ms"]), float(j["tiempo_ms"])
        comparacion.append(dict(n=int(p["n"]), dentro=int(p["dentro"]),
                                pi_python=float(p["pi_estimado"]), pi_java=float(j["pi_estimado"]),
                                error_absoluto=float(p["error_absoluto"]),
                                tiempo_python_ms=tp, tiempo_java_ms=tj,
                                razon_python_java=tp / tj if tj else "no definida"))
    sec_p = leer_csv(salida / "secuencia_python.csv")
    sec_j = leer_csv(salida / "secuencia_java.csv")
    if len(sec_p) != 20 or len(sec_j) != 20:
        raise ValueError("Se esperaban 20 estados de evidencia por lenguaje.")
    for p, j in zip(sec_p, sec_j):
        if any(int(p[k]) != int(j[k]) for k in ("indice", "estado")) or float(p["u"]) != float(j["u"]):
            raise ValueError("Las secuencias de evidencia son diferentes.")
    guardar_csv(salida / "comparacion.csv", comparacion)
    return comparacion


def correr(comando: list[str], registro: list[str]) -> str:
    print("$ " + " ".join(comando), flush=True)
    proceso = subprocess.run(comando, cwd=RAIZ, capture_output=True, text=True)
    texto = proceso.stdout + proceso.stderr
    print(texto, end="", flush=True)
    registro.extend(["$ " + " ".join(comando), texto])
    proceso.check_returncode()
    return texto.strip()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--semilla", type=int, default=2026)
    parser.add_argument("--repeticiones", type=int, default=7)
    args = parser.parse_args()
    if not 0 <= args.semilla < 2**32 or args.repeticiones < 1:
        parser.error("Semilla fuera de rango o repeticiones no positivas.")
    salida = RAIZ / "resultados"
    salida.mkdir(exist_ok=True)
    (RAIZ / "build").mkdir(exist_ok=True)
    registro = []
    entorno = dict(fecha=datetime.now().astimezone().isoformat(),
                   sistema=platform.platform(), arquitectura=platform.machine(),
                   procesador=platform.processor(), python=sys.version,
                   semilla=args.semilla, repeticiones=args.repeticiones,
                   calentamientos_por_n=2,
                   calentamiento_global="5 ejecuciones de 100000 puntos por lenguaje",
                   muestras=[1000, 10000, 100000, 1000000],
                   orden="Python, luego Java; procesos separados y ejecución secuencial",
                   alcance_tiempo="Solo contar_dentro/contarDentro; excluye compilación, inicio del proceso y E/S")
    entorno["java"] = correr(["java", "-version"], registro)
    entorno["javac"] = correr(["javac", "-version"], registro)
    fuentes_java = [str(ruta.relative_to(RAIZ)) for ruta in sorted((RAIZ / "java").glob("*.java"))]
    correr(["javac", "-encoding", "UTF-8", "-d", "build", *fuentes_java], registro)
    opciones = ["--semilla", str(args.semilla), "--repeticiones", str(args.repeticiones), "--salida", "resultados"]
    correr([sys.executable, "python/main.py", *opciones], registro)
    correr(["java", "-cp", "build", "Main", *opciones], registro)
    comparar(salida)
    mensaje = "VERIFICACIÓN CORRECTA: 20 estados y uniformes, conteos, pi y errores coinciden en ambos lenguajes."
    registro.append(mensaje)
    print(mensaje)
    pruebas = correr([sys.executable, "tests/verificar.py"], registro)
    (salida / "verificacion.txt").write_text(pruebas + "\n", encoding="utf-8")
    (salida / "ejecucion.txt").write_text("\n".join(registro), encoding="utf-8")
    (salida / "entorno.json").write_text(json.dumps(entorno, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
