"""Punto de entrada del cálculo de multas de HU-12B."""

from collections.abc import Set
from datetime import date, datetime, timedelta
from decimal import Decimal
from typing import TypeGuard


class MultaInvalida(ValueError):
    """Los datos no respetan el contrato de HU-12B."""


def _es_fecha(valor: object) -> TypeGuard[date]:
    return isinstance(valor, date) and not isinstance(valor, datetime)


def _validar_entradas(
    vencimiento: date, hoy: date, estado: str, tarifa: Decimal, feriados: Set[date]
) -> None:
    if not _es_fecha(vencimiento) or not _es_fecha(hoy):
        raise MultaInvalida("Las fechas deben ser de tipo date")
    if estado not in ("PRESTADO", "DEVUELTO"):
        raise MultaInvalida("El estado debe ser PRESTADO o DEVUELTO")
    if not isinstance(tarifa, Decimal) or not tarifa.is_finite() or tarifa < 0:
        raise MultaInvalida("La tarifa debe ser un Decimal finito y no negativo")
    if not isinstance(feriados, Set) or any(not _es_fecha(fecha) for fecha in feriados):
        raise MultaInvalida("Los feriados deben ser un conjunto de fechas")


def _fin_cobro(hoy: date, estado: str, devolucion: date | None) -> date:
    if estado == "DEVUELTO":
        if not _es_fecha(devolucion):
            raise MultaInvalida("DEVUELTO requiere una fecha de devolución")
        if devolucion > hoy:
            raise MultaInvalida("La devolución no puede ser posterior a hoy")
        return devolucion
    if devolucion is not None:
        raise MultaInvalida("PRESTADO no admite fecha de devolución")
    return hoy


def calcular_multa(
    vencimiento: date,
    hoy: date,
    estado: str,
    tarifa: Decimal = Decimal("1.50"),
    feriados: Set[date] = frozenset(),
    devolucion: date | None = None,
) -> Decimal:
    """Cobra en (vencimiento, fin] y excluye domingos y feriados."""
    _validar_entradas(vencimiento, hoy, estado, tarifa, feriados)
    fin = _fin_cobro(hoy, estado, devolucion)
    atraso = (fin - vencimiento).days
    fechas = (vencimiento + timedelta(days=i) for i in range(1, atraso + 1))
    dias = sum(1 for fecha in fechas if fecha.weekday() != 6 and fecha not in feriados)
    return (tarifa * dias).quantize(Decimal("0.01"))
