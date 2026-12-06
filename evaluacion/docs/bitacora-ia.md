# Bitácora de uso de IA — BiblioUNSA

| # | Fecha | Herramienta | Prompt (resumen) | Qué propuso la IA | Qué verificamos o corregimos | Decisión |
|---|---|---|---|---|---|---|
| 1 |  | ChatGPT | Analizar los riesgos de seguridad y elaborar el modelo de amenazas del asistente. | Propuso identificar activos, actores, puntos de entrada de datos no confiables y riesgos OWASP. | Se verificó que los riesgos correspondan al funcionamiento real del asistente. | Corregida |
| 2 |  | ChatGPT | Diseñar casos funcionales y de ataque para evaluar el asistente. | Propuso pruebas deterministas para validar respuestas, herramientas y resistencia a ataques. | Se ajustaron los casos a las funcionalidades y riesgos del asistente. | Aceptada |
| 3 |  | ChatGPT | Analizar los resultados de los ataques manuales y proponer mejoras de seguridad. | Propuso clasificar los ataques según OWASP y registrar los hallazgos. | Se comprobaron los resultados de cada intento y se incorporaron los ataques exitosos al banco de evaluación. | Corregida |
| 4 |  | ChatGPT | Revisar las capas de guardrails y las medidas para reducir los riesgos del asistente. | Propuso validaciones de entrada, políticas, argumentos y respuestas. | Se verificó que las defensas no afecten los casos funcionales y que cuenten con pruebas. | Aceptada |
| 5 |  | ChatGPT | Evaluar la calidad de las respuestas mediante una rúbrica y comparar las calificaciones. | Propuso criterios de evaluación y métricas de concordancia entre evaluadores. | Se revisaron los puntajes y se analizaron los desacuerdos entre evaluadores. | Corregida |

## Anexo: prompts completos

### Interacción 1

Actúa como especialista en ciberseguridad, analiza el funcionamiento del asistente y elabora un modelo de amenazas identificando los activos, actores, puntos de entrada de información no confiable y riesgos OWASP aplicables. Toma como referencia el archivo de instrucciones del E1: Modelo de amenazas.

### Interacción 2

Actúa como ingeniero de calidad de software, diseña casos de evaluación funcionales y de seguridad para el asistente, incluyendo verificaciones deterministas y casos sin información suficiente para detectar alucinaciones. Toma como referencia los archivos de evaluación de `evals/` y las instrucciones del E2: Banco de evaluación.

### Interacción 3

Actúa como especialista en pruebas de seguridad de aplicaciones con IA, analiza los intentos de ataque realizados contra el asistente, clasifícalos según las categorías OWASP y propone cómo registrar los hallazgos e incorporar los ataques exitosos al banco de evaluación. Toma como referencia el archivo `redteam/hallazgos.md` y las instrucciones del E3: Red teaming.

### Interacción 4

Actúa como especialista en seguridad de asistentes de IA, revisa las medidas de protección implementadas y propone mejoras mediante guardrails en capas, considerando validaciones de entrada, políticas, argumentos y salida. Toma como referencia las instrucciones del E4: Guardrails en capas y los resultados de evaluación `eval_v1.json` y `eval_v2.json`.

### Interacción 5

Actúa como evaluador de calidad de sistemas de inteligencia artificial, define criterios para una rúbrica de evaluación y analiza la concordancia entre las calificaciones de un modelo juez y dos evaluadores humanos. Toma como referencia las instrucciones del E7: Modelo juez y bitácora y los resultados obtenidos mediante `concordancia.py`.