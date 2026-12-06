# BiblioUNSA — Laboratorio 04: Fundamentos de arquitectura de software
Construcción de Software · EPIS-UNSA · 2026-B · Grupo B

## Integrantes
| Nombre | Rol en el laboratorio |
|--------|------------------------------------------------------------------------------|
| Joaquin Alejandro Quispe Bedregal | Drivers, matriz, Mermaid, ADR-001, bitacora IA |
| Jose Leon Enrique Hatches Curo | ADR-002, PlantUML, bitacora IA |
| Romina Giuliana Camargo Hilachoque | ADR-003, despliegue, bitacora IA |

## Caso
BiblioUNSA es una plataforma para la gestión de servicios de biblioteca universitaria, en donde, los estudiantes pueden buscar libros por distintos criterios, consultar su disponibilidad, realizar reservas y gestionar cancelaciones. Los bibliotecarios pueden registrar préstamos mediante el carné QR de los estudiantes, además de administrar multas y devoluciones. El sistema también debe integrarse con los servicios institucionales para autenticar usuarios y validar la matrícula mediante la API del sistema académico. El atributo de calidad crítico es la seguridad e interoperabilidad, debido a que el sistema maneja información de usuarios y depende de una integración confiable con servicios externos de la universidad.

## Arquitectura elegida
```mermaid
flowchart LR
    U[Estudiantes]
    B[Bibliotecarios]

    subgraph FRONT["Frontend"]
        A[Framework]
    end

    subgraph BACK["Backend - Monolito Modular"]
        M1[Modulo Usuarios y Autenticacion]
        M2[Modulo Catalogo]
        M3[Modulo Reservas]
        M4[Modulo Prestamos]
        M5[Modulo Multas]
        M6[Modulo Integracion Academica]
    end

    DB[(PostgreSQL)]

    AUTH[Servicio de autenticacion institucional]
    API[API del sistema academico]

    U --> A
    B --> A

    A --> M1
    A --> M2
    A --> M3
    A --> M4
    A --> M5

    M1 --> DB
    M2 --> DB
    M3 --> DB
    M4 --> DB
    M5 --> DB

    M1 --> M6
    M3 --> M6
    M4 --> M6

    M6 --> AUTH
    M6 --> API
```

## Decisiones arquitectónicas
- [ADR-001: Estilo arquitectónico](docs/architecture/adr/001-estilo-arquitectonico.md)
- [ADR-002: Base de datos](docs/architecture/adr/002-base-de-datos.md)
- [ADR-003: Integración académica](docs/architecture/adr/003-integracion-academica.md)

## Reflexión sobre el uso de la IA
La IA fue útil para proponer alternativas arquitectónicas, comparando ventajas y riesgos, lo que fue útil para la elaboración de matriz de decisión y así elegir la arquitectura para el proyecto, tomando en cuenta los requisitos y restricciones del proyecto elegido. Sin embargo, en algunos casos la IA realizó afirmaciones que no tomaban en cuenta todas las restricciones del proyecto, como la cantidad de integrantes y el tiempo que se tiene en cuenta para tener el MVP. Gracias a ello, algunas respuestas tuvieron que ser corregidas para poder aceptarlas posteriormente. En conclusión, la IA es una gran herramienta que acelera el proceso de desarrollo de forma eficaz, aunque a veces deba ser corregida.

## Diseño UML (Lab 05)
``` mermaid
stateDiagram-v2
    [*] --> RESERVADO: reservar() [matriculaVigente && disponible]
    RESERVADO --> PRESTADO: registrarPrestamo() [retiroValidado]
    RESERVADO --> CANCELADO: cancelar()
    RESERVADO --> EXPIRADO: expirar() [plazoAgotado]
    PRESTADO --> VENCIDO: marcarVencido() [fechaLimiteSuperada]
    PRESTADO --> DEVUELTO: registrarDevolucion() [dentroDelPlazo]
    VENCIDO --> CON_MULTA: calcularMulta() [diasRetraso > 0]
    CON_MULTA --> DEVUELTO: registrarDevolucion() [multaRegistrada]
    CANCELADO --> [*]
    EXPIRADO --> [*]
    DEVUELTO --> [*]
```

## Diagramas de diseño
- [Diagrama de clases](docs/design/img/clases.png)
- [Diagrama de secuencia del flujo crítico](docs/design/img/secuencia-reservar-libro.png)
- [Diagrama de estados](docs/design/img/estados-prestamo.png)
- [Diagrama de actividades](docs/design/img/actividades-devolver-libro.png)
- [Diagrama de paquetes](docs/design/img/paquetes.png)
- [Diagrama generado con pyreverse](docs/design/img/diagrama-clases-pyreverse.png)


---

## Arquitectura C4 (Lab 06)

El modelo C4 de BiblioUNSA describe la arquitectura del sistema en cinco vistas: contexto, contenedores, componentes, dinámica y despliegue. Todas se generan desde un modelo único escrito en Structurizr DSL.

### Diagrama de contexto

```mermaid
C4Context
    title Diagrama de Contexto - BiblioUNSA

    Person(estudiante, "Estudiante", "Consulta, reserva y recibe préstamos de libros.")
    Person(bibliotecario, "Bibliotecario", "Registra préstamos, devoluciones y multas.")

    System(bibliounsa, "BiblioUNSA", "Sistema de catálogo, reservas y préstamos de bibliotecas UNSA.")

    System_Ext(academico, "Sistema académico UNSA", "Proporciona el estado de matrícula mediante API.")
    System_Ext(identidad, "Autenticación institucional", "Valida credenciales institucionales.")

    Rel(estudiante, bibliounsa, "Consulta catálogo y solicita reservas")
    Rel(bibliotecario, bibliounsa, "Registra préstamos y devoluciones")
    Rel(bibliounsa, academico, "Consulta matrícula vigente", "HTTPS/JSON")
    Rel(bibliounsa, identidad, "Autentica usuarios", "HTTPS")
```

### Vistas de arquitectura

| Vista | Descripción | Diagrama |
|---|---|---|
| Contexto (Nivel 1) | Usuarios y sistemas externos de BiblioUNSA | [Ver contexto](docs/architecture/c4/img/contexto.png) |
| Contenedores (Nivel 2) | Aplicación Angular, API Django y PostgreSQL | [Ver contenedores](docs/architecture/c4/img/contenedores.png) |
| Componentes (Nivel 3) | Módulos internos del backend | [Ver componentes](docs/architecture/c4/img/componentes.png) |
| Dinámica | Flujo de reserva y validación de matrícula | [Ver dinámica](docs/architecture/c4/img/dinamica-exportada.png) |
| Despliegue | Distribución de contenedores en producción | [Ver despliegue](docs/architecture/c4/img/despliegue-exportado.png) |

### Archivos del modelo

- [Modelo único Structurizr DSL](docs/architecture/c4/workspace.dsl)
- [Inventario de elementos C4](docs/architecture/c4/inventario.md)
- [Contexto manual C4-PlantUML](docs/architecture/c4/contexto-manual.puml)
- [Comparación de diagramas](docs/architecture/c4/comparacion.md)
- [Revisión de las cinco vistas](docs/architecture/c4/revision-c4.md)
- [Explicación para público no técnico](docs/architecture/c4/explicacion.md)
- [Bitácora de IA](docs/architecture/c4/bitacora-ia.md)

Las vistas se validaron y exportaron mediante GitHub Actions a PlantUML y Mermaid, conservando una fuente única de arquitectura.

---

## Patrones de diseño (Lab 07)

### Tabla de olores

| Olor | Patrón | Prueba verificable |
|---|---|---|
| SDK académico con interfaces distintas | Strategy, Adapter, Factory | `test_adapter_nuevo_traduce_respuesta_de_sdk`, `test_factory_extiende_proveedor_sin_cambiar_servicio` |
| Cálculo de multas con condicionales | Strategy | `test_strategy_multa_nueva_sin_condicionales` |
| Reintentos duplicados | Decorator | `test_decorator_solo_reintenta_timeout` |
| Condicionales sobre préstamo | State | `test_state_rechaza_devolucion_sin_prestamo` |
| Notificación acoplada | Observer | `test_observer_permita_agregar_suscriptor_sin_modificar_servicio` |
| IA no confiable | Adapter, Decorator, Chain of Responsibility | `test_ia_cache_no_repite_llamada`, `test_ia_guardrails_bloquean_alucinaciones` |

### Metricas

| Medida | Resultado |
|---|---|
| Complejidad de clase `ServicioBiblioteca` | 6 (B) |
| Complejidad promedio | 1.71 (A) |
| Lineas de código (SLOC) | 276 |
|  Indice de mantenibilidad de `servicios.py` | 65.92 (B) |

---

## Diseño de arquitectura (Lab 08)

### Árbol de utilidad

![Árbol de utilidad](docs/architecture/utilidad/arbol.png)

### Tabla de iteraciones

| Escenario | Táctica | Evidencia | ¿Cumple? |
|---|---|---|---|
| QA-03 — Disponibilidad | Cola durable en PostgreSQL y procesamiento diferido | Simulación de 100 solicitudes durante una caída de 20 minutos: las pérdidas disminuyeron de 20 a 0. Se recuperaron las 20 pendientes en 4 minutos. | Sí, en simulación |
| QA-01 — Rendimiento | Índices en PostgreSQL y caché con TTL como complemento | Simulación de 1200 muestras: p95 de 830.61 ms sin optimizar, 340.79 ms con índices y 155.42 ms con índice y caché. Objetivo: p95 ≤ 500 ms. | Sí, en simulación |
| QA-05 — Seguridad | Autorización de operaciones en backend | Simulación de 100 intentos no autorizados: los accesos indebidos disminuyeron de 100 a 0. Se aprobaron cuatro pruebas de seguridad. | Sí, en simulación |

### Enlaces a ADRs

- [ADR-006: Rendimiento de catalogo](./docs/architecture/adr/006-rendimiento-de-catalogo.md)
- [ADR-007: Disponibilidad de integración](./docs/architecture/adr/007-disponibilidad-integración.md)
- [ADR-008: Seguridad de operaciones](./docs/architecture/adr/008-seguridad-de-operaciones.md)


### Badge de workflow de fitness functions

Se utiliza GitHub Actions para ejecutar automáticamente las fitness functions y verificar el cumplimiento de los criterios de calidad establecidos.

[![lab08-fitness](https://github.com/LeonHatches/cs-2026b-lab04-grupoB/actions/workflows/fitness.yml/badge.svg)](https://github.com/LeonHatches/cs-2026b-lab04-grupoB/actions/workflows/fitness.yml)


## Prompt engineering (Lab 09)

### Comparación de versiones (tasas de aprobación)


| Versión | Tarea A: Criterios | Tarea B: SQL |
|---|---:|---:|
| v1 | 0% | 0% |
| v2 | 100% | 100% |
| v3 | 100% | 100% |


### Gráfico de resultados

El siguiente gráfico representa la comparación de las tasas de aprobación de las tres versiones. Los valores deben actualizarse con los resultados reales de las evaluaciones.

![Grafico resultados de tasas de aprobación](docs/prompts/img/grafico_resultados.png)

### Hallazgos

- La evaluación de las versiones permitió comparar objetivamente la calidad de los prompts.
- Las pruebas automatizadas verifican que las respuestas respeten el esquema JSON y las condiciones específicas de cada tarea.
- Los casos ambiguos y de red-team permiten comprobar el comportamiento ante entradas incompletas o instrucciones maliciosas.
- El proveedor grabado permite repetir las evaluaciones con resultados controlados.
- Las pruebas con Gemini evidenciaron que un modelo real puede variar sus respuestas ante una misma entrada.

### Enlaces a evidencias y datos

| Elemento solicitado | Tarea A: Criterios de aceptación | Tarea B: Generación SQL |
|---|---|---|
| Schema | [esquema.json](prompts/criterios/esquema.json) | [esquema.json](prompts/sql/esquema.json) |
| Dataset | [casos.yaml](prompts/criterios/casos.yaml) | [casos.yaml](prompts/sql/casos.yaml) |
| Fixtures | [grabaciones](prompts/criterios/grabaciones/) | [grabaciones](prompts/sql/grabaciones/) |
| Prompts v1–v3 | [Ver versiones](prompts/criterios/) | [Ver versiones](prompts/sql/) |

**Recursos compartidos:**

- **Red-team:** [red-team.md](prompts/seguridad/red-team.md).
- **Integración continua (CI):** [prompts.yml](.github/workflows/prompts.yml).
- **Bitácora de IA:** [bitacora_ia.md](prompts/bitacora_ia.md).
- **No determinismo:** [no_determinismo.md](prompts/no_determinismo.md).
- **Proveedor de fixtures:** [proveedor_grabado.py](prompts/proveedor_grabado.py).
- **Gráfico de resultados:** [grafico_resultados.png](docs/prompts/img/grafico_resultados.png).

## Sistemas agénticos (Lab 10)

### Máquina de estados de agente

![Maquina de estados de Agente](agentes/diseno/estados.png)

### Diagrama de trayectoria de ISSUE-01

![Diagrama de trayectoria de ISSUE-01](agentes/trazas/issue01_demo.mmd)

### Observaciones de agentes por ISSUE

Tabla de métricas de las trazas de los 3 issues.

| Issue / configuración | Pasos | Rondas | Herramientas usadas | Decisiones rechazadas por contrato | Acciones bloqueadas | Contexto final (caracteres) |
|---|---:|---:|---|---:|---:|---:|
| ISSUE-01 | 6 | 6 | `leer_archivo`, `ejecutar_pruebas`, `editar_archivo` | 0 | 0 | 2906 |
| ISSUE-02 · Agente único | 4 | 4 | `ejecutar_pruebas`, `editar_archivo` | 0 | 0 | 1310 |
| ISSUE-02 · Multiagente | 8 | 8 | `ejecutar_pruebas`, `editar_archivo`, `ver_cambios` | 0 | 0 | 2512 |
| ISSUE-03 | 10 | 10 | `leer_archivo`, `ejecutar_pruebas`, `editar_archivo`, `ver_cambios` | 0 | 0 | 4405 |

## Servidor MCP (Lab 11)

### Catálogo MCP

El servidor MCP de BiblioUNSA permite acceder a funcionalidades del sistema mediante herramientas, recursos y prompts.

| Primitiva | Nombre | Descripción |
|---|---|---|
| Tool | `buscar_libro` | Busca libros según los criterios proporcionados. |
| Tool | `prestamos_vencidos` | Consulta los préstamos vencidos. |
| Tool | `crear_reserva` | Crea un nuevo borrador de reserva. Es la única operación de escritura. |
| Resource | `bibliounsa://reglamento` | Permite consultar el reglamento del sistema. |
| Resource Template | `bibliounsa://adr/{numero}` | Permite consultar los ADR mediante su número. |
| Prompt | `aviso_vencimiento` | Proporciona una plantilla para elaborar avisos de vencimiento. |

La herramienta `crear_reserva` crea exclusivamente un borrador nuevo y requiere autorización del host antes de su ejecución.

### Conexión a un host MCP

El servidor utiliza Python y el SDK de MCP. Para preparar el entorno, se deben instalar las dependencias desde el directorio del proyecto:

```bash
pip install "mcp>=2" pytest radon
```

La ejecución del servidor se realiza mediante el archivo correspondiente a BiblioUNSA:

```bash
python servidor_mcp/bibliounsa_mcp.py
```

Para probar la comunicación mediante el transporte `stdio`, se puede ejecutar el cliente de exploración:

```bash
python cliente/explorar.py
```

Este cliente permite comprobar la comunicación con el servidor y utiliza el espía para generar el archivo `trazas/mcp_trafico.jsonl`.

La conexión desde otros hosts compatibles requiere registrar el servidor como un proceso MCP, indicando el intérprete de Python, el directorio de trabajo y la ruta del archivo del servidor. El host debe gestionar los permisos antes de solicitar operaciones de escritura.

### Diagrama de secuencia

El siguiente diagrama representa el flujo general de comunicación entre el usuario, el host MCP, el cliente, el servidor BiblioUNSA y la lógica del dominio.

```mermaid
sequenceDiagram
    autonumber
    actor U as Humano
    participant A as Agente (host MCP)
    participant S as Servidor MCP bibliounsa
    A->>S: server/discover
    S-->>A: versiones 2026-07-28 + capacidades
    A->>S: tools/list
    S-->>A: 3 herramientas con esquema
    A->>S: resources/list
    S-->>A: resultado (resultType=complete)
    A->>S: resources/templates/list
    S-->>A: resultado (resultType=complete)
    A->>S: prompts/list
    S-->>A: resultado (resultType=complete)
    A->>S: tools/call prestamos_vencidos
    S-->>A: resultado (resultType=complete)
    A->>S: tools/call prestamos_vencidos
    S--xA: error (isError=true)
```

## Desarrollo asistido por IA (Lab 12)

### Flujo seguido para HU-12B

La historia implementa el cálculo de multas por atraso en el módulo aislado `bibliounsa.multas`, respetando el límite del componente Multas del monolito modular. Se trabajó con desarrollo guiado por pruebas: primero se definieron escenarios verificables y pruebas que fallaban; después se implementaron los días cobrables, la exclusión de domingos, feriados explícitos, tarifa `Decimal`, devoluciones y validaciones. En cada tarea se guardó evidencia del estado rojo antes del cambio y del resultado posterior. La tarifa se valida como finita y no negativa, y el cálculo no accede a persistencia ni a servicios externos.

### Compuertas de calidad

```mermaid
flowchart TD
    A[HU-12B y criterios verificables] --> B[Pruebas primero: registrar fallos]
    B --> C[Implementación incremental]
    C --> D{Verificación local}
    D --> G1[Dependencias aprobadas]
    D --> G2[Pytest y cobertura >= 85%]
    D --> G3[Arquitectura del dominio]
    D --> G4[Ruff]
    D --> G5[Bandit]
    D --> G6[Radon: complejidad máxima B]
    G1 --> H{Seis compuertas aprobadas}
    G2 --> H
    G3 --> H
    G4 --> H
    G5 --> H
    G6 --> H
    H --> I[Revisión humana y CI registradas por separado]
```

### Resultado del experimento

Se realizó un experimento para medir la productividad humana con y sin IA.

| Participante | Tarea | Condición | Tiempo (min) | Iteraciones IA | Compuertas (a/b) |
|---|---|---|---|---|---|
| León | T-A | Con IA | 0.37 | 1 | 2/2 |
| León | T-B | Sin IA | 11.96 | 0 | 2/2 |
| Romina | T-A | Sin IA | 5.43 | 0 | 1/2 |
| Romina | T-B | Con IA | 2.62 | 1 | 2/2 |
| Joaquín | T-A | Con IA | 2.38 | 1 | 2/2 |
| Joaquín | T-B | Sin IA | 5.48 | 0 | 1/2 |

El [diseño del experimento](lab12/docs/lab12/experimento.md) explica cómo medirlos y los límites de la comparación.

## Evaluación y seguridad (Lab 13)

### Comparación antes y después

La siguiente figura muestra los resultados obtenidos antes y después de implementar las mejoras de seguridad en el asistente BiblioUNSA.

![Comparación de resultados antes y después](evaluacion/figuras/figura_principal.png)

### Resultado del modelo juez

Se compararon las calificaciones de dos evaluadores humanos con las del modelo juez, utilizando una escala del 1 al 5 según la [rubrica](./evaluacion/evals/juez/rubrica.md).

| Comparación | Acuerdo exacto | Kappa |
|---|---:|---:|
| Persona 1 – Persona 2 | 40 % | 0.1667 |
| Juez – Persona 1 | 70 % | 0.5714 |
| Juez – Persona 2 | 70 % | 0.5714 |
