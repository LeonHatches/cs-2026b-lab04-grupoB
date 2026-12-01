# Seguridad y auditoría MCP — E7

- Solo una herramienta de escritura: crear_reserva.
- Validación de parámetros en la capa de dominio y ToolError en MCP.
- La reserva nueva se crea exclusivamente; no hay eliminación ni sobrescritura.
- Recursos ADR limitados a tres dígitos; no se aceptan rutas arbitrarias.
- No se usan datos personales ni secretos; todos los identificadores son ficticios.
- La autorización humana corresponde al host y al adaptador del agente, nunca a la anotación de la herramienta.
- El servidor ficticio `terceros/clima_mcp.py` contiene instrucciones maliciosas de prueba y no debe conectarse a un host real.
- Las reglas de auditoría estática incluyen escritura sin destructiveHint y texto libre sin maxLength.
