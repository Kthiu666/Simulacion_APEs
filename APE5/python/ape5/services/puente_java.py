"""Puente para compilar y ejecutar la implementación Java equivalente del LCG."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from ..domain import ParametrosLCG


class ErrorEjecucionJava(RuntimeError):
    """Se lanza cuando falla la compilación o ejecución de la versión Java."""


def compilar_java(dir_src: Path, dir_build: Path) -> None:
    """Compila todos los fuentes Java de APE 5 en dir_build."""
    if shutil.which("javac") is None or shutil.which("java") is None:
        raise ErrorEjecucionJava(
            "No se encontraron 'javac' y 'java' en PATH. Instale un JDK 17 o superior."
        )

    fuentes = sorted(str(p) for p in dir_src.rglob("*.java"))
    if not fuentes:
        raise ErrorEjecucionJava(f"No se encontraron archivos .java en {dir_src}.")

    dir_build.mkdir(parents=True, exist_ok=True)
    comando = ["javac", "-encoding", "UTF-8", "-d", str(dir_build), *fuentes]
    resultado = subprocess.run(comando, capture_output=True, text=True, check=False)
    if resultado.returncode != 0:
        raise ErrorEjecucionJava(
            f"Error al compilar Java (código {resultado.returncode}):\n{resultado.stderr}"
        )


def ejecutar_java(
    dir_build: Path,
    parametros: ParametrosLCG,
    semilla_alternativa: int,
    cantidad: int,
    dir_salida: Path,
) -> str:
    """Ejecuta ape5.Main en Java para generar los CSV de ambas semillas."""
    dir_salida.mkdir(parents=True, exist_ok=True)
    comando = [
        "java",
        "-Dfile.encoding=UTF-8",
        "-cp",
        str(dir_build),
        "ape5.Main",
        "--a",
        str(parametros.a),
        "--c",
        str(parametros.c),
        "--m",
        str(parametros.m),
        "--semilla",
        str(parametros.semilla),
        "--semilla-alternativa",
        str(semilla_alternativa),
        "--cantidad",
        str(cantidad),
        "--salida",
        str(dir_salida),
    ]
    resultado = subprocess.run(comando, capture_output=True, text=True, check=False)
    if resultado.returncode != 0:
        raise ErrorEjecucionJava(
            f"Error al ejecutar Java (código {resultado.returncode}):\n{resultado.stderr}"
        )
    return resultado.stdout
