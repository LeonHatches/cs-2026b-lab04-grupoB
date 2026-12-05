"""Punto de entrada del cálculo de multas de HU-12B."""

from datetime import date, timedelta
from decimal import Decimal


class MultaInvalida(ValueError):
    """Los datos no respetan el contrato de HU-12B."""


def calcular_multa(
    vencimiento: date,
    hoy: date,
    estado: str,
    tarifa: Decimal = Decimal("1.50"),
    feriados: frozenset[date] = frozenset(),
) -> Decimal:
    """Calcula el importe acumulado por atraso."""
    atraso = (hoy - vencimiento).days
    fechas = (vencimiento + timedelta(days=i) for i in range(1, atraso + 1))
    dias = sum(1 for fecha in fechas if fecha.weekday() != 6 and fecha not in feriados)
    return (tarifa * dias).quantize(Decimal("0.01"))
