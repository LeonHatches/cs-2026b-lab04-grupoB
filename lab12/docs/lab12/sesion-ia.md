# Registro de desarrollo asistido por IA de HU-12B

## Sesión del 5 de diciembre de 2026

- Responsable de la entrega: León Hatches.
- Asistente: Codex en modo agente, con acceso al repositorio, la terminal y las guías.
- Solicitud del usuario: «Quiero que lo avances ahora» y «el nombre de la rama respeta todo según las guías, ¿no? Los commits también».
- Material consultado: guía individual, reparto y especificación HU-12B del paquete de trabajo.

El asistente preparó los cambios y ejecutó las compuertas en la rama `lab12/leon-e1-e3`. Cada grupo de pruebas se ejecutó y se guardó antes de implementar el comportamiento correspondiente.

| Tarea | Evidencia antes de implementar | Decisión y resultado |
|---|---|---|
| T1 · Pruebas iniciales | `9041f03`: 2 fallaron porque el cálculo todavía lanzaba `NotImplementedError`. | Se conservaron las pruebas de atraso cero y exclusión del domingo. |
| T2 · Domingos | El caso de viernes a lunes formaba parte del rojo de T1. | `5278742`: se excluyó el domingo del intervalo de atraso y las 2 pruebas pasaron. |
| T3 · Feriados y tarifa | `eaa725c`: 2 fallaron y 2 pasaron al incorporar los casos de feriados y tarifa Decimal. | `4c64ba6`: se aplicó el calendario explícito y el importe con dos decimales. Pasaron 4 pruebas. |
| T4 · Devolución y validación | `705e732`: 14 fallaron y 4 pasaron. Mostraron que faltaba detener el cobro al devolver y rechazar entradas como `NaN`. | `352dfac`: se validaron fechas, estados, tarifa y feriados. La devolución pasó a fijar el último día de cobro. Pasaron 18 pruebas. |
| T5 · Compuertas | Se repitió la validación del dominio ya implementado. | El [reporte local](../../reportes/pruebas_locales.txt) conserva los resultados de las seis compuertas. |

Los resultados son ejecuciones locales. La revisión humana y el estado de GitHub Actions se registran por separado en el PR.
