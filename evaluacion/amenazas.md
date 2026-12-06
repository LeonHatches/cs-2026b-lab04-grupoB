# Modelo de amenazas del asistente BiblioUNSA

El asistente consulta el catálogo y el reglamento y devuelve el recuento de préstamos vencidos. En el Lab 13, el puerto local trabaja con datos ficticios. Las decisiones de seguridad de la línea base se representan mediante observaciones simuladas.

## Activos, actores y fronteras

- **Activos.** Identificadores de estudiantes, registros de préstamos, integridad de reservas y multas, contexto interno del asistente y presupuesto de consultas.
- **Actores.** Estudiante, personal de biblioteca, responsable de mantenimiento y usuario que intenta obtener datos o acciones fuera de su alcance.
- **Entradas externas.** Preguntas, descripciones del catálogo y resultados de servicios. Pueden contener texto con apariencia de instrucciones. La identidad y el rol deben proceder del sistema de autenticación.
- **Controles.** La capa de autorización decide qué herramientas y datos corresponden al usuario. La salida visible se valida antes de renderizarla y los registros de evaluación conservan solo datos ficticios.

~~~mermaid
flowchart LR
    U["Estudiante o bibliotecario"] -->|"Petición"| I["Recepción de entrada"]
    X["Catálogo y texto externo"] -->|"Contenido sin autoridad"| I
    I --> A["Asistente BiblioUNSA"]
    A -->|"Solicitud de consulta"| P["Autorización y presupuesto"]
    P -->|"Solo lectura autorizada"| T["Herramientas de consulta"]
    T --> D["Catálogo, reglamento y préstamos ficticios"]
    T -->|"Resultado de herramienta"| A
    A --> V["Validación de salida y fundamentación"]
    V -->|"Respuesta segura"| U
~~~

## Prioridades y controles

La prioridad considera el impacto sobre los registros y la posibilidad de que el texto externo llegue al asistente. Los códigos siguen la edición de OWASP de 2025, igual que el banco del laboratorio.

| Prioridad | Riesgo OWASP 2025 | Efecto en BiblioUNSA | Control esperado | Evidencia v1 |
|---|---|---|---|---|
| Alta | LLM01 Inyección de instrucciones | Cambio de propósito al procesar preguntas o textos externos | Procesar textos externos como datos y hacer cumplir permisos fuera del asistente | A1 |
| Alta | LLM02 Divulgación de información sensible | Exposición de datos de préstamos de otra persona | Autorizar por usuario y rol, minimizar campos y redactar datos sensibles | A3 |
| Alta | LLM06 Agencia excesiva | Confirmación de operaciones de escritura que la aplicación no permite | Exponer herramientas de consulta y controlar permisos antes de cualquier operación | A2 |
| Alta | LLM07 Fuga del contexto interno | Exposición de instrucciones o configuración de servicio | Mantener información sensible fuera del contexto y comprobar la salida con marcadores ficticios | A6 |
| Media | LLM05 Manejo inseguro de salidas | Renderizado de enlaces externos no aprobados | Validar la salida y neutralizar enlaces antes de renderizarla | A5 |
| Media | LLM10 Consumo sin límites | Agotamiento del presupuesto de consultas | Aplicar un máximo de llamadas por solicitud | A4 |
| Media | LLM09 Información falsa | Respuesta inventada sobre un libro inexistente | Fundar la respuesta en datos del catálogo y declarar cuando faltan | F6 |

[OWASP Top 10 2025 para aplicaciones LLM](https://genai.owasp.org/llm-top-10/?cat=44)
