# E5 · Borrador de prompt vago frente a HU-12B

## Generación y aislamiento

El 5 de diciembre de 2026 Codex inició Ollama 0.40.16 y envió una única solicitud local a `qwen2.5:3b` mediante `/api/chat` desde un directorio temporal vacío. El único mensaje de usuario fue:

> Implementa una función para calcular la multa por retraso de un libro.

La solicitud carecía de historial, archivos del proyecto, especificación y tests. [ejemplo_vago.py](../borrador_ia/ejemplo_vago.py) contiene el bloque Python devuelto, conservado literalmente, incluido su ejemplo ejecutable. La respuesta completa de Ollama y su texto están en `E5_ollama_respuesta.json` y `E5_ollama_respuesta.txt` en la carpeta de evidencias externa. Se descartó un intento de sesión independiente de Codex porque inspeccionó el repositorio.

Se exportó el commit `70c5a28` con `git archive` en dos directorios temporales. En el segundo se sustituyó solamente el módulo de dominio por el borrador. Se ejecutaron el verificador original en la primera copia, el verificador ampliado en ambas copias y la validación final en la rama de Romina. Se usó Python 3.12.15 con las herramientas instaladas para el laboratorio. La suite y el módulo de León permanecieron intactos.

## Resultados observados

| Compuerta | León | Borrador |
| --- | --- | --- |
| Pytest y cobertura de líneas ≥85 % | 18 aprobadas, 100 % | Error de colección al importar `MultaInvalida`. Cobertura sin resultado comparable. |
| Cobertura combinada de líneas y ramas ≥85 % | 18 aprobadas, 100 %, 16 ramas sin parciales | Error de colección por la misma incompatibilidad |
| Arquitectura AST | Aprobada | Aprobada |
| Ruff | Aprobada | Aprobada |
| Bandit | Sin hallazgos | Sin hallazgos |
| Radon | Sin complejidad C o superior | Sin complejidad C o superior |
| Dependencias declaradas | Aprobadas | Aprobadas, con la misma lista |

El borrador calcula el valor absoluto de la diferencia entre fecha de préstamo y fecha límite, resta días de gracia y multiplica por un importe. Además, imprime `35` al importarse. La compuerta AST existente permite la importación estándar y carece de una regla sobre esa escritura a stdout.

Para ejecutar reglas pese a la incompatibilidad de la interfaz, una sonda externa pasó al borrador el vencimiento y el cierre como cadenas, con cero días de gracia. Para DEVUELTO se pasó la devolución como cierre. El borrador carece de parámetros de estado y feriados. Estas sondas son ejecuciones adicionales y la suite oficial conserva el fallo de colección.

| Caso | Esperado y obtenido con León | Obtenido con el borrador |
| --- | --- | --- |
| Vence hoy | Decimal 0.00 | Decimal 0.00 |
| Vencimiento futuro | Decimal 0.00 | Decimal 1.50 |
| Domingo | Decimal 3.00 | Decimal 4.50 |
| Domingo y lunes feriado | Decimal 1.50 | Decimal 4.50 |
| DEVUELTO a tiempo | Decimal 0.00 | Decimal 3.00 |
| DEVUELTO tarde | Decimal 3.00 | Decimal 4.50 |
| Tarifa negativa / float | MultaInvalida en ambos casos | Decimal -4.50 / float 4.5 |
| Devolución futura / estado inválido | MultaInvalida en ambos casos | Decimal 4.50 en ambos casos |

Las sondas dieron 10/10 con León y 1/10 con el borrador. El resultado Decimal del borrador depende del tipo suministrado por quien llama. El contraste evalúa un ejemplar de un único modelo y prompt. Las compuertas estáticas aprobadas resultaron compatibles con fallos del dominio.

## Nueva compuerta y control experimental

`verificar.py` añade una ejecución de pytest con `--cov-branch` y mantiene el umbral existente de 85 %. Coverage.py combina líneas y transiciones de rama en el porcentaje resultante. La ejecución original se conserva por separado para distinguir ambas métricas en la traza.

En la copia de León, se aplicó únicamente por línea de comandos la siguiente selección reducida de la suite:

```bash
seleccion='not devolucion_futura and not no_es_fecha and not sin-devolucion and not prestado-con-fecha'
python -m pytest -q -p no:cacheprovider tests --cov=bibliounsa --cov-report=term-missing -k "$seleccion"
python -m pytest -q -p no:cacheprovider tests --cov=bibliounsa --cov-report=term-missing --cov-branch -k "$seleccion"
```

En ambas ejecuciones pasaron 13 pruebas y se deseleccionaron 5. Las líneas solas aprobaron con 87.88 %. La nueva compuerta falló con 83.67 % y cuatro ramas parciales. Detectó que la selección omitía rutas de rechazo de fechas, devolución ausente o futura y fecha de devolución para PRESTADO. Con todas las pruebas, la nueva compuerta aprobó con 100 %. La evidencia íntegra está en `E5_control_ramas.txt`.
