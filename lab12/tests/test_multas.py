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


def test_excluye_domingo_y_feriado():
    vencimiento = date(2026, 11, 20)
    hoy = date(2026, 11, 23)
    feriados = frozenset({date(2026, 11, 22), hoy})
    assert calcular_multa(vencimiento, hoy, "PRESTADO", feriados=feriados) == Decimal("1.50")


def test_tarifa_decimal_explicita():
    vencimiento = date(2026, 11, 23)
    hoy = date(2026, 11, 25)
    assert calcular_multa(vencimiento, hoy, "PRESTADO", Decimal("0.75")) == Decimal("1.50")
