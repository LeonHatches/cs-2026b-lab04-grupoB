# E6 · Miniexperimento de productividad

El [registro de seis casos](../../calidad/experimento.csv) cruza tarea y condición por persona. León y Joaquín harán T-A con IA y T-B sin IA. Romina hará T-A sin IA y T-B con IA. Acordar los enunciados y criterios de aceptación de T-A y T-B antes de cronometrar, usar el mismo commit de partida y preparar copias independientes. Alternar el orden si aún pueden elegirlo y registrar cuál se siguió.

## Cómo registrar cada caso

1. Iniciar el cronómetro al leer el enunciado y cerrarlo al obtener una entrega lista para la primera revisión. Incluir lectura, interacción con IA cuando aplique, esperas activas de herramientas, código y correcciones previas a la revisión. Descontar interrupciones ajenas a la tarea y registrar minutos reales.
2. Contar cada envío a una IA como una iteración. Registrar cero en la condición sin IA una vez confirmada y guardar la herramienta y el modelo de la condición con IA.
3. Guardar la primera salida íntegra del verificador antes de corregir. Registrar cuántas compuertas aprobaron sobre el total y adjuntar el registro.
4. Pedir a otro integrante que registre defectos confirmados en la primera revisión, con enlace a cada hallazgo. Separar las sugerencias.
5. Explicar sin ayuda el contrato, una decisión de implementación y un caso de borde. El revisor asigna un punto por cada explicación correcta, registra la puntuación de 0 a 3 y guarda la evidencia.

## Análisis preliminar y límites

Las seis filas están pendientes. El trabajo de Codex para auditar, generar el borrador y ejecutar verificaciones corresponde a E4–E5. Ninguna de esas ejecuciones acredita una tarea humana cronometrada. La comparación de E5 muestra cómo los criterios de aceptación y la configuración de pruebas condicionan qué defectos pueden detectarse.

DORA 2025 describe la IA como un amplificador de las prácticas de desarrollo. En este laboratorio la revisión, los criterios explícitos y las compuertas son prácticas cuyo efecto en la calidad conviene observar junto al tiempo de entrega. [Informe DORA 2025](https://research.google/pubs/dora-2025-state-of-ai-assisted-software-development-report/)

METR 2025 asignó al azar el acceso a IA en tareas reales de proyectos maduros y midió tiempos de finalización. Su estudio observó que la asistencia podía añadir tiempo de interacción y revisión. Aquí se debe observar ese costo con cronómetro y evidencia, incluso cuando una respuesta inicial parezca rápida. [Estudio METR 2025](https://arxiv.org/abs/2507.09089)

Con tres personas, dos tareas y una asignación parcialmente balanceada, la dificultad de la tarea, el orden, el dominio del repositorio y la experiencia con IA pueden afectar los resultados. Cuando estén los seis casos, comparar descriptivamente tiempos y calidad por persona y tarea, dejando visibles estas diferencias. La generalización a otros equipos queda fuera del alcance.
