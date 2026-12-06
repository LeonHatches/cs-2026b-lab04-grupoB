"""Compuerta adicional de arquitectura: dominio sin paquetes externos ni ejecución dinámica."""
import ast
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PROHIBIDAS = {"eval", "exec", "compile", "__import__"}


def verificar() -> list[str]:
    problemas = []
    for archivo in sorted((ROOT / "bibliounsa").rglob("*.py")):
        arbol = ast.parse(archivo.read_text(encoding="utf-8"))
        for nodo in ast.walk(arbol):
            if isinstance(nodo, ast.Import):
                importados = [alias.name.split(".")[0] for alias in nodo.names]
            elif isinstance(nodo, ast.ImportFrom):
                importados = [nodo.module.split(".")[0]] if nodo.module else []
            else:
                importados = []
            for modulo in importados:
                if modulo not in sys.stdlib_module_names and modulo != "bibliounsa":
                    problemas.append(f"{archivo.name}: dependencia no aprobada {modulo}")
            if isinstance(nodo, ast.Call) and isinstance(nodo.func, ast.Name):
                if nodo.func.id in PROHIBIDAS:
                    problemas.append(f"{archivo.name}: ejecución dinámica prohibida {nodo.func.id}")
    return problemas


if __name__ == "__main__":
    fallos = verificar()
    for fallo in fallos:
        print("FALLO", fallo)
    print("Compuerta de arquitectura:", "APROBADA" if not fallos else "FALLIDA")
    raise SystemExit(1 if fallos else 0)
