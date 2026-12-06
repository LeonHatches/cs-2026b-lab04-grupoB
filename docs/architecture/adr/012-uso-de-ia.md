# ADR-012 — Política del uso de IA en el desarrollo BiblioUNSA

**Estado:** propuesto por el equipo para Lab 12.  
**Fecha:** 2026-12-05  
**Decisores:** León Hatches, Romina Camargo y Joaquín Quispe

## Contexto
Experiencias de los Labs 09–11 y prácticas de calidad del Lab 08.

## Alternativas
- Permitir el uso de Copilot, Claude Code, Gemini CLI o Cursor como asistentes bajo supervisión humana, sin permisos para aprobar PR, modificar reglas de protección ni acceder a secretos.

- Toda historia debe especificarse antes de codificar y desarrollarse mediante TDD y commits pequeños. Se establecen como compuertas obligatorias: pytest, cobertura >= 85 %, Ruff, Bandit, Radon <= B y allowlist de dependencias.

- Cada PR debe documentar las herramientas de IA utilizadas y las correcciones humanas realizadas. Ningún cambio se integra sin revisión cruzada y CI verde. Solo se permiten datos ficticios, sin credenciales ni código de terceros sin licencia compatible.

## Decisión
Se adopta el uso de IA como herramienta de apoyo al desarrollo, manteniendo la supervisión y responsabilidad humana sobre el código. Toda contribución deberá cumplir las compuertas de calidad y pasar por revisión cruzada antes de integrarse.

## Riesgo residual
- Errores de negocio pueden superar las pruebas automatizadas; el equipo mantiene la responsabilidad de revisar y aprobar los cambios.