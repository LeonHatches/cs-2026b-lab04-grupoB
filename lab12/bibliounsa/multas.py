"""Punto de entrada del cálculo de multas de HU-12B."""

from datetime import date
from decimal import Decimal


def calcular_multa(vencimiento: date, hoy: date, estado: str) -> Decimal:
    """Calcula el importe acumulado por atraso."""
    raise NotImplementedError("Cálculo de multa pendiente de implementar")
