# Bitácora de uso de IA — BiblioUNSA

| # | Fecha | Herramienta | Prompt (resumen) | Qué propuso la IA | Qué verificamos o corregimos | Decisión |
|---|---|---|---|---|---|---|
| 1 | 27/11/2026 | ChatGPT | Generar instrucciones para el asistente de programación adaptadas a la arquitectura de BiblioUNSA. | Elaboró una propuesta de AGENTS.md con reglas de arquitectura, convenciones, dependencias y procedimientos de calidad. | Comparamos las instrucciones con la arquitectura real del proyecto y corregimos referencias a módulos y dependencias que no correspondían. | Aceptada con modificaciones. |
| 2 | 27/11/2026 | ChatGPT | Crear una especificación de requisitos para una historia de usuario de BiblioUNSA. | Generó una propuesta de spec.md con criterios de aceptación y escenarios Gherkin. | Revisamos los escenarios, agregamos un caso borde y delimitamos las funcionalidades fuera del alcance. | Aceptada con modificaciones. |
| 3 | 27/11/2026 | ChatGPT | Diseñar pruebas automatizadas basadas en los escenarios de la especificación. | Propuso casos de prueba para entradas válidas, inválidas y situaciones límite. | Revisamos que cada prueba correspondiera con un criterio de aceptación y comprobamos que fallaran antes de implementar la funcionalidad. | Aceptada. |
| 4 | 28/11/2026 | ChatGPT | Generar una propuesta de implementación para las tareas definidas en el plan. | Generó código para implementar la funcionalidad, pero incluyó una validación duplicada que no era necesaria. | Las pruebas automatizadas detectaron un comportamiento repetido. Revisamos el código y eliminamos la validación duplicada. | Corregida. |
| 5 | 28/11/2026 | ChatGPT | Analizar los posibles problemas de calidad y seguridad de una implementación y compararlos con una revisión humana. | Identificó posibles errores lógicos, validaciones faltantes y problemas de consistencia. | Comparamos sus observaciones con la revisión humana y las compuertas de calidad. Descartamos falsos positivos y corregimos los problemas confirmados. | Aceptada con modificaciones. |

## Anexo: prompts completos

### Interacción 1

Actúa como un ingeniero de software especializado en arquitectura y documentación de proyectos Python. Necesito que redactes el contenido de un archivo AGENTS.md para el proyecto BiblioUNSA, considerando su arquitectura actual, organización de módulos, convenciones de nombres y dependencias permitidas. Incluye instrucciones claras para que un asistente de programación pueda comprender cómo está organizado el proyecto, qué prácticas debe respetar al proponer cambios y qué herramientas de calidad debe considerar. Evita inventar módulos, tecnologías o dependencias y utiliza una estructura clara que podamos incorporar directamente al repositorio.

### Interacción 2

Actúa como un analista de requisitos de software. Necesito que redactes una especificación spec.md para una historia de usuario del sistema BiblioUNSA. Define el objetivo de la funcionalidad, sus requisitos y criterios de aceptación. Incluye como mínimo cuatro escenarios utilizando Gherkin (Dado, Cuando y Entonces), considerando situaciones normales, entradas inválidas y al menos un caso borde relacionado con seguridad. Agrega también una sección denominada Fuera de alcance para establecer qué funcionalidades no serán implementadas. La especificación debe ser verificable, coherente con el proyecto y estar redactada en Markdown para incorporarla directamente al repositorio.

### Interacción 3

Actúa como un ingeniero de software especializado en pruebas automatizadas y desarrollo guiado por pruebas (TDD). A partir de los escenarios definidos en spec.md, genera un conjunto de pruebas automatizadas que permitan verificar los comportamientos esperados de la historia de usuario de BiblioUNSA. Incluye casos para entradas válidas, inválidas y situaciones límite. Utiliza las herramientas y convenciones de pruebas que ya utiliza el proyecto, evita agregar dependencias innecesarias y explica qué comportamiento verifica cada prueba. Presenta el código completo de los archivos de prueba para que podamos revisarlos e incorporarlos antes de desarrollar la funcionalidad.

### Interacción 4

Actúa como un desarrollador senior especializado en Python y buenas prácticas de programación. Necesito que generes una propuesta de implementación para las tareas descritas en tasks.md de BiblioUNSA. Respeta las instrucciones de AGENTS.md, la arquitectura existente y los criterios de aceptación de spec.md. Evita duplicar funcionalidades, crear validaciones redundantes o introducir dependencias innecesarias. Presenta el código de los archivos que deberían crearse o modificarse y explica las decisiones técnicas tomadas. Considera también los posibles casos borde y asegúrate de que la propuesta sea compatible con las pruebas automatizadas existentes.

### Interacción 5

Actúa como un revisor de código especializado en calidad de software y seguridad. Necesito que analices una implementación de BiblioUNSA y evalúes si cumple con los requisitos de spec.md, las instrucciones de AGENTS.md y las tareas definidas en tasks.md. Identifica posibles errores lógicos, validaciones faltantes, duplicación de código, problemas de seguridad y violaciones de arquitectura. Justifica cada observación e indica cómo podría corregirse. Diferencia los errores reales de las sugerencias de mejora y considera que los resultados deberán contrastarse con las pruebas automatizadas y las compuertas de calidad del proyecto.
