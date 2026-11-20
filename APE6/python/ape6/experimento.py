"""Servicio de aplicación que coordina estrategias, lenguajes y evidencias."""
from datetime import datetime, timezone
import csv
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import math
from .generadores import FabricaGeneradores
from .modelos import ParametrosLCG, validar_diseno
from .montecarlo import medir_pi
from .persistencia import RepositorioResultados
from .pruebas import ChiCuadrado, KolmogorovSmirnov


RAIZ_PYTHON = Path(__file__).resolve().parents[1]
RAIZ = RAIZ_PYTHON.parent


def compilar_java():
    if not shutil.which("javac") or not shutil.which("java"):
        raise RuntimeError("Instale JDK 17 o superior y agregue java y javac al PATH.")
    fuentes = sorted((RAIZ / "java/src").rglob("*.java"))
    build = RAIZ / "java/build"
    build.mkdir(parents=True, exist_ok=True)
    subprocess.run(["javac", "--release", "17", "-d", str(build), *map(str, fuentes)], check=True, capture_output=True, text=True)
    return build


def cargar_configuracion(ruta):
    config = json.loads(Path(ruta).read_text(encoding="utf-8"))
    validar_diseno(config["n"], config["intervalos"], config["alpha"])
    for campo, minimo in (("repeticiones", 1), ("calentamientos", 0)):
        if type(config[campo]) is not int or config[campo] < minimo:
            raise ValueError(f"{campo} debe ser un entero >= {minimo}.")
    if not config["tamanos_pi"] or any(type(n) is not int or not 0 < n <= 2**31 - 1 for n in config["tamanos_pi"]):
        raise ValueError("tamanos_pi debe contener enteros positivos compatibles con Java int.")
    if config["n"] > 2**31 - 1:
        raise ValueError("n excede int de Java.")
    generadores = [ParametrosLCG(**p) for p in config["generadores"]]
    if not generadores or len({p.nombre for p in generadores}) != len(generadores):
        raise ValueError("Los nombres de las configuraciones deben ser únicos y la lista no vacía.")
    return config, generadores


def ejecutar_experimento(ruta_config, salida, incluir_pi=True):
    from .graficos import visualizar, comparar_configuraciones
    config, parametros = cargar_configuracion(ruta_config)
    repo = RepositorioResultados(salida)
    repo.json("configuracion_ejecutada.json", config)
    build = compilar_java()
    resumen, comparaciones_pi, registro, muestras = [], [], [], []
    for p in parametros:
        local = RepositorioResultados(repo.raiz / p.nombre)
        estados, valores = FabricaGeneradores.crear(p).generar(config["n"])
        local.csv("secuencia_python.csv", zip(range(1, len(valores) + 1), estados, valores), ["i", "estado", "u"])
        resultados = [estrategia.evaluar(valores, config["alpha"]) for estrategia in
                      (ChiCuadrado(config["intervalos"]), KolmogorovSmirnov())]
        chi, ks = resultados
        muestras.append((p.nombre, valores, chi, ks))
        local.csv("frecuencias_python.csv", [(i, i / config["intervalos"], (i + 1) / config["intervalos"], o,
                  chi["esperada"], aporte) for i, (o, aporte) in enumerate(zip(chi["observadas"], chi["contribuciones"]))],
                  ["intervalo", "desde", "hasta_excluido", "observada", "esperada", "contribucion_chi2"])
        local.csv("detalle_ks.csv", ks["detalle"], ["i", "u_ordenado", "i_sobre_n", "i_menos_1_sobre_n", "d_mas_i", "d_menos_i"])
        compacto = [{k: v for k, v in r.items() if k != "detalle"} for r in resultados]
        local.json("pruebas_python.json", compacto)
        args = ["java", "-cp", str(build), "ape6.Main", str(config["n"]), str(config["intervalos"]), str(config["alpha"]),
                str(p.semilla), str(p.a), str(p.c), str(p.m), str(local.raiz.resolve()),
                ",".join(map(str, config["tamanos_pi"])), str(config["repeticiones"]), str(config["calentamientos"]),
                "pi" if incluir_pi else "sin_pi"]
        subprocess.run(args, check=True, capture_output=True, text=True)
        with (local.raiz / "secuencia_java.csv").open() as archivo:
            java = list(csv.DictReader(archivo))
        if len(java) != len(estados):
            raise AssertionError("Las longitudes Python y Java difieren.")
        tabla = []
        for i, (estado, u, fila) in enumerate(zip(estados, valores, java), start=1):
            igual = int(fila["i"]) == i and int(fila["estado"]) == estado and float(fila["u"]) == u
            tabla.append((i, estado, int(fila["estado"]), u, float(fila["u"]), igual))
            if not igual:
                raise AssertionError(f"Diferencia de secuencia en {p.nombre}, posición {i}")
        local.csv("comparacion_secuencias.csv", tabla, ["i", "estado_python", "estado_java", "u_python", "u_java", "iguales"])
        with (local.raiz / "frecuencias_java.csv").open() as archivo:
            frecuencias_java = list(csv.DictReader(archivo))
        if [int(r["observada"]) for r in frecuencias_java] != chi["observadas"]:
            raise AssertionError("Las frecuencias por lenguaje difieren.")
        with (local.raiz / "pruebas_java.csv").open() as archivo:
            pruebas_java = list(csv.DictReader(archivo))
        for r, j in zip(resultados, pruebas_java):
            for campo in ("estadistico", "p"):
                if not math.isclose(r[campo], float(j[campo]), rel_tol=1e-10, abs_tol=1e-12):
                    raise AssertionError(f"Diferencia en {campo} de {r['prueba']}")
            if r["decision"] != j["decision"]:
                raise AssertionError("Las decisiones por lenguaje difieren.")
            resumen.append({"configuracion": p.nombre, "n": len(valores), "prueba": r["prueba"],
                            "estadistico_python": r["estadistico"], "estadistico_java": float(j["estadistico"]),
                            "p_python": r["p"], "p_java": float(j["p"]), "decision": r["decision"],
                            "estados_distintos": len(set(estados)), "secuencias_iguales": True})
        visualizar(local.raiz, p.nombre, valores, chi, ks)
        if incluir_pi:
            python_pi = [medir_pi(p, n, config["repeticiones"], config["calentamientos"]) for n in config["tamanos_pi"]]
            local.json("pi_python.json", python_pi)
            local.csv("tiempos_python.csv", [(r["n"], i, t) for r in python_pi for i, t in enumerate(r["tiempos_ms"], 1)],
                      ["n", "repeticion", "tiempo_ms"])
            with (local.raiz / "pi_java.csv").open() as archivo:
                java_pi = list(csv.DictReader(archivo))
            for r, j in zip(python_pi, java_pi):
                if r["n"] != int(j["n"]) or r["dentro"] != int(j["dentro"]) or r["pi"] != float(j["pi"]):
                    raise AssertionError("Los conteos de Monte Carlo por lenguaje difieren.")
                comparaciones_pi.append({"configuracion": p.nombre, "n": r["n"], "pi_python": r["pi"], "pi_java": float(j["pi"]),
                                         "error_absoluto": r["error"], "tiempo_python_ms": r["tiempo_ms"], "tiempo_java_ms": float(j["tiempo_ms"])})
        registro.append(f"{p.nombre}: {len(estados)} estados y valores idénticos; frecuencias, estadísticos y decisiones coinciden.")
        for r in resultados:
            registro.append(f"  {r['prueba']}: estadístico={r['estadistico']:.10g}, p={r['p']:.10g}; {r['decision']}")
    comparar_configuraciones(repo.raiz, muestras)
    repo.csv("resumen_pruebas.csv", resumen)
    repo.json("resumen_pruebas.json", resumen)
    if incluir_pi:
        repo.csv("comparacion_pi.csv", comparaciones_pi)
    hashes = {str(f.relative_to(RAIZ)): hashlib.sha256(f.read_bytes()).hexdigest()
              for f in [*sorted((RAIZ_PYTHON / "ape6").glob("*.py")), *sorted((RAIZ / "java/src").rglob("*.java")), RAIZ_PYTHON / "ejecutar.py"]}
    repo.json("entorno.json", {"fecha_utc": datetime.now(timezone.utc).isoformat(), "python": sys.version,
              "plataforma": platform.platform(), "procesador": platform.processor(),
              "java": subprocess.run(["java", "-version"], capture_output=True, text=True, check=True).stderr.strip(),
              "dependencias": {p: importlib.metadata.version(p) for p in ("numpy", "scipy", "matplotlib", "pandas")},
              "configuracion_sha256": hashlib.sha256(Path(ruta_config).read_bytes()).hexdigest(), "codigo_sha256": hashes,
              "tiempos": "Mediana de generación LCG y conteo; excluye compilación, arranque, pruebas, gráficos y archivos.",
              "ks": "p asintótico bilateral bajo referencia continua iid; no certifica independencia del LCG."})
    texto = "\n".join(registro) + "\n"
    (repo.raiz / "ejecucion.txt").write_text(texto, encoding="utf-8")
    print(texto)
    print(f"Resultados: {repo.raiz.resolve()}")

