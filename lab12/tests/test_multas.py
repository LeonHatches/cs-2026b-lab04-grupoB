from datetime import date, datetime
from decimal import Decimal

import pytest

from bibliounsa.multas import MultaInvalida, calcular_multa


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


def test_devuelto_a_tiempo_sin_multa():
    resultado = calcular_multa(
        date(2026, 11, 23), date(2026, 12, 1), "DEVUELTO", devolucion=date(2026, 11, 20)
    )
    assert resultado == Decimal("0.00")


def test_devuelto_con_atraso_deja_de_acumular():
    resultado = calcular_multa(
        date(2026, 11, 20), date(2026, 12, 1), "DEVUELTO", devolucion=date(2026, 11, 23)
    )
    assert resultado == Decimal("3.00")


@pytest.mark.parametrize(
    "cambios",
    [
        {"estado": "PERDIDO"},
        {"estado": "DEVUELTO"},
        {"devolucion": date(2026, 11, 21)},
        {"tarifa": Decimal("-1")},
        {"tarifa": 1.5},
        {"tarifa": Decimal("NaN")},
        {"tarifa": Decimal("Infinity")},
        {"feriados": frozenset({"ayer"})},
        {"feriados": None},
    ],
    ids=["estado", "sin-devolucion", "prestado-con-fecha", "negativa", "float", "nan", "infinita", "feriado", "calendario"],
)
def test_rechaza_entradas_invalidas(cambios):
    argumentos = {"vencimiento": date(2026, 11, 20), "hoy": date(2026, 11, 23), "estado": "PRESTADO"}
    with pytest.raises(MultaInvalida):
        calcular_multa(**(argumentos | cambios))


@pytest.mark.parametrize("vencimiento", ["2026-11-20", datetime(2026, 11, 20)])
def test_rechaza_vencimiento_que_no_es_fecha(vencimiento):
    with pytest.raises(MultaInvalida, match="fechas"):
        calcular_multa(vencimiento, date(2026, 11, 23), "PRESTADO")


def test_rechaza_devolucion_futura():
    with pytest.raises(MultaInvalida, match="posterior"):
        calcular_multa(date(2026, 11, 20), date(2026, 11, 23), "DEVUELTO", devolucion=date(2026, 11, 24))
