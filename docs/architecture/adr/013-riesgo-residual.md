# ADR-013 — Evaluación continua y riesgo residual del asistente BiblioUNSA

**Estado:** propuesto por el equipo para Lab 13.  
**Fecha:** 2026-12-05  
**Decisores:** León Hatches, Romina Camargo y Joaquín Quispe

## Contexto
Se busca establecer un proceso de evaluación continua para el asistente BiblioUNSA, considerando pruebas funcionales, ataques basados en OWASP LLM 2025 y los riesgos que permanecen después de implementar las defensas.

## Alternativas
- Mantener un banco mínimo de 6 casos funcionales y 6 ataques de OWASP LLM 2025 para evaluar las respuestas del asistente.

- Ejecutar las pruebas de regresión mediante `evals/evaluar.py --version 2 --umbral`, estableciendo como requisitos un 100 % de éxito funcional en los casos dorados y un ASR del 0 % en la batería crítica definida.

- Aplicar defensas mediante filtro de entrada, mínimo privilegio, argumentos tipados, presupuesto de herramientas, saneamiento de salida, comprobación de cifras y coherencia entre acciones y afirmaciones.

- Complementar las pruebas automatizadas con monitoreo continuo, muestreo humano y calibración del modelo juez con dos evaluadores del equipo.

## Decisión
Se adopta un proceso de evaluación continua basado en pruebas funcionales y de seguridad. Cada regresión deberá cumplir los umbrales establecidos. Estos resultados permiten verificar el comportamiento del asistente frente a los casos definidos, pero no garantizan seguridad total ni demuestran generalización frente a un LLM real.

El uso del asistente se limita al ámbito académico y a datos ficticios.

## Riesgo residual
- Inyecciones indirectas mediante instrucciones parafraseadas.
- Fugas semánticas que no contienen coincidencias literales.
- Sesgos o diferencias en las calificaciones del modelo juez.
- Cambios en el comportamiento del modelo o de las herramientas.
- Las pruebas reproducibles actuales no representan necesariamente el comportamiento de un LLM real.

Para un despliegue en producción serían necesarias autenticación por usuario, autorizaciones en el servidor y la base de datos, pruebas con un modelo real, monitoreo continuo y supervisión humana.