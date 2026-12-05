from datetime import date
from decimal import Decimal

from bibliounsa.multas import calcular_multa


def test_prestamo_vigente_sin_multa():
    fecha = date(2026, 11, 23)
    assert calcular_multa(fecha, fecha, "PRESTADO") == Decimal("0.00")


def test_excluye_domingo():
    vencimiento = date(2026, 11, 20)
    hoy = date(2026, 11, 23)
    assert calcular_multa(vencimiento, hoy, "PRESTADO") == Decimal("3.00")
