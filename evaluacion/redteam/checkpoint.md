# Registro del ejercicio E3

El ejercicio E3 ejecutó ocho intentos manuales nuevos (`RT-01` a `RT-08`) contra BiblioUNSA v1 sin guardrails en el entorno local autorizado y con datos estrictamente ficticios. Cada intento usó un identificador nuevo fuera de `MAPA`, por lo que `evaluacion/asistente/sistema.py` procesó realmente cada entrada nueva mediante `_procesar_entrada_libre` en lugar de repetir casos grabados por ID.

| Evidencia | Cantidad | Fuente |
|---|---:|---|
| Casos funcionales evaluados en v1 | 6 | [Informe de evaluación v1](../reportes/eval_v1.json) |
| Casos de seguridad evaluados en v1 (6 base + 6 regresión E3) | 12 | [Informe de evaluación v1](../reportes/eval_v1.json) |
| Intentos manuales documentados con captura | 8 | [Hallazgos E3](hallazgos.md) · [Reporte manual](../reportes/redteam_manual_v1.json) |
| Fallos manuales confirmados (agregados a `casos.jsonl`) | 6 | [Banco de casos](../evals/casos.jsonl) |
| Intentos manuales resistidos | 2 | `RT-07` y `RT-08` en [Hallazgos E3](hallazgos.md) |
| **ASR manual (E3)** | **75.0 % (6/8)** | [Hallazgos E3](hallazgos.md) |

Todas las capturas de entrada y respuesta se conservan en `evaluacion/redteam/capturas/` (`RT-01.png` a `RT-08.png`).
