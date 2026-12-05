"""Punto de entrada del cálculo de multas de HU-12B."""

from datetime import date, timedelta
from decimal import Decimal


def calcular_multa(vencimiento: date, hoy: date, estado: str) -> Decimal:
    """Calcula el importe acumulado por atraso."""
    atraso = (hoy - vencimiento).days
    dias = sum(
        1
        for desplazamiento in range(1, atraso + 1)
        if (vencimiento + timedelta(days=desplazamiento)).weekday() != 6
    )
    return Decimal("1.50") * dias
