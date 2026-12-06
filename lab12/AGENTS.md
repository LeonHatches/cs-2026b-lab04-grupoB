# AGENTS.md — BiblioUNSA (Labs 04–12)

Proyecto de Ingeniería de Sistemas UNSA. Monolito modular con Angular/Django en el diseño C4; aquí
el módulo aislado de Multas se prueba en Python. Las reglas no pueden sustituir el dominio real.

1. Leer `specs/hu-12b/spec.md`, `plan.md`, `tasks.md` y el ADR-001 del repositorio antes de proponer cambios.
2. TDD: escribir primero prueba en rojo; aplicar el cambio mínimo; probar; revisar y hacer commits pequeños.
3. Todos los parámetros deben estar validados. Nunca modificar tests para hacerlos pasar.
4. Compuertas: pytest + cobertura >=85%, ruff, bandit, radon (máxima complejidad B), dependencias aprobadas.
5. Prohibido agregar bibliotecas sin revisar la allowlist, ejecutar shell=True, eval, exec o usar datos reales.
6. Nada se fusiona sin CI verde, PR y revisión humana; describir en el PR la asistencia IA recibida.

Desde `lab12/` instala las herramientas de desarrollo con
`python -m pip install -r calidad/dependencias_aprobadas.txt` y ejecuta
`python calidad/verificar.py`. La opción `--traza` permite elegir el archivo de salida.
