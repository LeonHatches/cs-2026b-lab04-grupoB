"""Ejecuta las compuertas de calidad y registra su resultado estructurado."""

import argparse
import json
from importlib.util import find_spec
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
ALLOWLIST = ROOT / "calidad" / "dependencias_aprobadas.txt"
HERRAMIENTAS = {"pytest", "pytest-cov", "ruff", "bandit", "radon"}
COMPUERTAS = (
    (
        "pytest y cobertura >=85%",
        ("-m", "pytest", "-q", "-p", "no:cacheprovider", "tests", "--cov=bibliounsa", "--cov-report=term-missing"),
        ("pytest", "pytest_cov"),
    ),
    (
        "cobertura combinada de líneas y ramas >=85%",
        (
            "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests",
            "--cov=bibliounsa", "--cov-branch", "--cov-report=term-missing",
        ),
        ("pytest", "pytest_cov"),
    ),
    ("arquitectura del dominio", ("calidad/arquitectura.py",), ()),
    ("Ruff", ("-m", "ruff", "check", "--no-cache", "bibliounsa", "tests", "calidad"), ("ruff",)),
    ("Bandit", ("-m", "bandit", "-r", "bibliounsa"), ("bandit",)),
    ("Radon (máximo B)", ("-m", "radon", "cc", "-j", "-n", "C", "bibliounsa"), ("radon",)),
)


def verificar_dependencias() -> dict:
    declaradas = {
        linea.split("#", 1)[0].strip()
        for linea in ALLOWLIST.read_text(encoding="utf-8").splitlines()
        if linea.split("#", 1)[0].strip()
    }
    faltantes = HERRAMIENTAS - declaradas
    adicionales = declaradas - HERRAMIENTAS
    if faltantes or adicionales:
        return {
            "compuerta": "dependencias aprobadas",
            "estado": "FALLIDA",
            "detalle": f"Faltantes: {sorted(faltantes)}. Fuera de la lista: {sorted(adicionales)}.",
        }
    return {
        "compuerta": "dependencias aprobadas",
        "estado": "APROBADA",
        "detalle": ", ".join(sorted(declaradas)),
    }


def ejecutar(nombre: str, argumentos: tuple, modulos: tuple) -> dict:
    faltantes = [modulo for modulo in modulos if find_spec(modulo) is None]
    if faltantes:
        return {
            "compuerta": nombre,
            "estado": "NO EJECUTADA",
            "detalle": f"Faltan módulos: {', '.join(faltantes)}",
        }
    try:
        proceso = subprocess.run(
            [sys.executable, *argumentos],
            cwd=ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=180,
            check=False,
        )
        detalle = (proceso.stdout + proceso.stderr).strip()
        aprobado = proceso.returncode == 0
        if aprobado and argumentos[:2] == ("-m", "radon"):
            hallazgos = json.loads(proceso.stdout)
            aprobado = not any(hallazgos.values())
            if aprobado:
                detalle = "Sin funciones de complejidad C o superior."
    except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError) as error:
        aprobado, detalle = False, str(error)
    return {"compuerta": nombre, "estado": "APROBADA" if aprobado else "FALLIDA", "detalle": detalle}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--traza", type=Path, default=ROOT / "trazas/calidad.json")
    args = parser.parse_args()
    filas = [verificar_dependencias()]
    filas.extend(ejecutar(*compuerta) for compuerta in COMPUERTAS)
    args.traza.parent.mkdir(parents=True, exist_ok=True)
    args.traza.write_text(json.dumps(filas, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for fila in filas:
        print(f"{fila['estado']} {fila['compuerta']}")
        if fila["detalle"]:
            print(fila["detalle"])
    return int(any(fila["estado"] != "APROBADA" for fila in filas))


if __name__ == "__main__":
    raise SystemExit(main())
