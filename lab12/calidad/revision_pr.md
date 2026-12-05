# E4 · Revisión del PR #30

Responsable de la entrega: Romina Camargo. Revisión técnica asistida por Codex el 5 de diciembre de 2026. Se examinó el diff de E1–E3, el historial TDD y la suite original del commit `70c5a285f9b8c3ffac870a4f833121c6d31ff812`. El PR de León apunta a `main`. [PR #30](https://github.com/LeonHatches/cs-2026b-lab04-grupoB/pull/30)

## Revisión técnica

| Aspecto | Resultado |
| --- | --- |
| Intervalo de cobro | La iteración comienza el día siguiente al vencimiento e incluye el cierre. Viernes 20 a lunes 23 de noviembre de 2026 da S/ 3.00 y, con el lunes feriado explícito, S/ 1.50. |
| Estados | PRESTADO usa hoy. DEVUELTO usa la fecha real, devuelve cero si se entregó a tiempo y rechaza una devolución futura. PRESTADO con fecha de devolución se rechaza. |
| Validaciones | Los tests cubren estados, calendario y fechas inválidas, tarifa de tipo incorrecto, negativa, infinita o NaN. El importe habitual usa Decimal y se cuantiza a centavos. |
| Arquitectura y seguridad | El componente de Multas respeta el límite modular del ADR-001. Se inspeccionaron importaciones y llamadas del módulo. El cálculo trabaja con parámetros explícitos y carece de persistencia o acceso a servicios. Ruff, Bandit y la comprobación AST aprobaron. |
| Cobertura y complejidad | Las 18 pruebas originales aprobaron en Python 3.12.15, con 100 % de líneas. Radon informó ausencia de complejidad C o superior. Las seis compuertas originales aprobaron localmente. |

### Hallazgos clasificados

- **Error real de borde.** Una tarifa finita y positiva como `Decimal("1E+30")` satisface las validaciones, pero con un día cobrable `quantize(Decimal("0.01"))` lanza `decimal.InvalidOperation` con la precisión por defecto. Se reprodujo en una copia del commit revisado. La especificación admite tarifas finitas no negativas y pide un resultado con dos decimales. El arreglo queda con el responsable del módulo porque el código de dominio está fuera del reparto de Romina.
- **Sugerencia.** Acordar cómo redondear empates y probar una tarifa con más de dos decimales. La especificación fija dos decimales y deja el criterio de redondeo abierto.
- **Sugerencia.** Probar explícitamente vencimiento futuro y tarifa cero. La cobertura estructural puede aprobar sin estos datos de borde.
- **Posible falso positivo descartado.** El uso de `timedelta` podría sugerir que se cobran todos los días naturales. El filtro posterior excluye domingos y fechas del conjunto de feriados, como confirman las pruebas.
- **Posible falso positivo descartado.** `hoy` aparece en la ruta DEVUELTO para rechazar devoluciones futuras. El fin del cobro sigue siendo la devolución real.

## CI de GitHub

La consulta de GitHub al commit revisado devolvió tres jobs completados con `SUCCESS`. El job Lab 12 se llama `quality`. Los otros jobs son `arquitectura` de Lab 08 y `Lab09 - Evaluación de prompts`. La ejecución local tiene su propio registro. [Job quality](https://github.com/LeonHatches/cs-2026b-lab04-grupoB/actions/runs/47533887212/job/145716903602)

## Revisión humana

GitHub registra una aprobación de `JoaquinQFox` el 5 de diciembre de 2026 a las 22:14:01 UTC sobre el commit revisado. El cuerpo de la aprobación está vacío. Está pendiente recabar su evaluación escrita o pedir una revisión complementaria que indique qué reglas verificó, qué hallazgos observó y su decisión respecto del caso Decimal. [Revisión registrada](https://github.com/LeonHatches/cs-2026b-lab04-grupoB/pull/30)
