# Plan técnico HU-12B

- Arquitectura: módulo `bibliounsa.multas` dentro del componente Multas del monolito modular (Labs 04, 06 y 08).
- Reutilización: regla de domingos de Lab 10, sin copiar el defecto sembrado de su snapshot; fechas explícitas.
- Tipo de importe: Decimal para evitar redondeos flotantes.
- Validación de estado, tarifa, fecha de devolución y feriados.
- Dependencias externas de ejecución: ninguna.
- No modificar pruebas para forzar éxito; no acceder a DB, servicios institucionales, secretos ni LLM en tiempo de ejecución.
