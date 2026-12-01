# ADR-011 — Exposición de BiblioUNSA mediante MCP

**Estado:** Propuesto como prototipo académico. 
**Fecha:** 2026-11-29
**Decisores:** León Hatches, Romina Camargo y Joaquín Quispe

## Contexto
Labs 04–10; monolito modular BiblioUNSA.

## Alternativas
- API REST directa (requiere adaptadores para cada host); function calling embebido (acopla el catálogo al agente y obliga a duplicarlo para varios hosts).

## Decisión
Servidor local `stdio` construido con MCP SDK v2; adaptador sobre el dominio; tres herramientas (2 consultas y 1 creación acotada), recurso de reglamento, recurso plantilla ADR y prompt de vencimiento.
El host controla permisos y exige confirmación humana de escritura. Se preservan el sandbox, la restricción de datos y la separación por módulos del proyecto.

## Riesgos residuales
- Host real no verificado, descripciones envenenadas, cambios de SDK y versiones de protocolo.
- El agente Lab10 y la interfaz de host requieren pruebas reales antes de declarar interoperabilidad completa.
