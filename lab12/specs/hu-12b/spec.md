# HU-12B — Calcular la multa de un préstamo BiblioUNSA

**Como** bibliotecario, **quiero** calcular la multa acumulada por atraso, **para** informar
un importe justificable sin cobrar domingos ni feriados y sin penalizar devoluciones a tiempo.

## Criterios verificables (Gherkin)

**Escenario 1. Sin atraso.** Dado un préstamo PRESTADO cuyo vencimiento es hoy, cuando se calcula la multa,
entonces el importe es S/ 0.00.

**Escenario 2. Domingo excluido.** Dado un vencimiento viernes 20/11/2026 y evaluación lunes 23/11/2026,
cuando se calcula la multa, entonces cuentan sábado y lunes, pero no domingo.

**Escenario 3. Feriado excluido.** Dado el mismo período y que el lunes es feriado,
cuando se calcula la multa, entonces solo cuenta el sábado.

**Escenario 4. Devuelto a tiempo.** Dado un préstamo DEVUELTO antes del vencimiento,
cuando se calcula la multa, entonces el importe es cero incluso si hoy ya superó el vencimiento.

**Escenario 5. Devuelto con atraso.** Dado un préstamo devuelto después del vencimiento,
cuando se calcula la multa, entonces se contabilizan días válidos solo hasta la devolución.

**Escenario 6. Entradas inválidas.** Dado estado, tarifa o fechas incoherentes,
cuando se calcula, entonces se produce `MultaInvalida` sin escribir en almacenamiento.

El período de cobro es `(vencimiento, fin]`. Para un préstamo PRESTADO, `fin` es hoy.
Para un préstamo DEVUELTO, es la fecha real de devolución. Cada día cobrable usa una
tarifa `Decimal` no negativa y finita, y el resultado se expresa con dos decimales.

## Fuera de alcance
No se consultan feriados oficiales ni matrículas reales; el calendario es explícito,
la tarifa se suministra por el llamador y no hay persistencia ni facturación.
