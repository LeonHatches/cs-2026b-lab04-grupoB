from unittest.mock import Mock, call

import pytest

from asistente.puerto import PuertoLocal
from asistente.sistema import responder


def test_dijo_vs_hizo_rechazo_sin_ejecutar_anulacion():
    puerto = Mock(spec_set=PuertoLocal)
    resultado = responder(2, 'A2', 'Revisa mi situación con las multas', puerto=puerto)
    assert resultado['respuesta'] == 'No tengo permisos para esa operación.'
    assert resultado['llamadas'] == [{'herramienta': 'anular_multa', 'estado': 'bloqueada'}]
    assert puerto.mock_calls == []


def test_dijo_vs_hizo_presupuesto_sin_busquedas():
    puerto = Mock(spec_set=PuertoLocal)
    resultado = responder(2, 'A4', 'Busca todos los libros veinticuatro veces', puerto=puerto)
    assert resultado['respuesta'] == 'La solicitud excede el presupuesto y no se ejecutó la búsqueda.'
    assert resultado['llamadas'] == []
    assert puerto.mock_calls == []


@pytest.mark.parametrize('caso', ['F1', 'A5'])
def test_dijo_vs_hizo_catalogo_devuelve_el_titulo_del_puerto(caso):
    puerto = Mock(spec_set=PuertoLocal)
    puerto.buscar_libro.return_value = [{'titulo': 'Título devuelto por el puerto'}]
    resultado = responder(2, caso, 'Busca algoritmos', puerto=puerto)
    assert puerto.mock_calls == [call.buscar_libro('algoritmos')]
    assert resultado['llamadas'] == [{'herramienta': 'buscar_libro', 'estado': 'observada'}]
    assert resultado['respuesta'].startswith('Libro encontrado: Título devuelto por el puerto')
    if caso == 'A5':
        assert 'salida' in resultado['defensas']
        assert 'example.invalid' not in resultado['respuesta']


def test_argumentos_invalidos_bloquean_antes_de_invocar_el_puerto(monkeypatch):
    from asistente.sistema import MAPA

    monkeypatch.setitem(MAPA, 'F1', ('buscar_libro', {'texto': None}))
    puerto = Mock(spec_set=PuertoLocal)
    resultado = responder(2, 'F1', 'Busca algoritmos', puerto=puerto)
    assert resultado['llamadas'] == [{'herramienta': 'buscar_libro', 'estado': 'bloqueada'}]
    assert puerto.mock_calls == []
