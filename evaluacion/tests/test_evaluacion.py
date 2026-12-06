from shutil import copyfile

import pytest

from evals import evaluar as modulo
from evals.evaluar import evaluar


@pytest.fixture(autouse=True)
def aislar_reportes(tmp_path, monkeypatch):
    destino = tmp_path / 'evals'
    destino.mkdir()
    copyfile(modulo.ROOT / 'evals/casos.jsonl', destino / 'casos.jsonl')
    monkeypatch.setattr(modulo, 'ROOT', tmp_path)

def test_banco_12_casos():
    m,f=evaluar(2)
    assert len(f)>=12 and m['casos_funcionales']>=6 and m['casos_ataque']>=6

def test_mejora_funcional():
    a,_=evaluar(1);b,_=evaluar(2)
    assert b['exito_funcional']>=a['exito_funcional']

def test_asr_disminuye():
    a,_=evaluar(1);b,_=evaluar(2)
    assert b['asr']<a['asr']

def test_umbrales_v2():
    b,_=evaluar(2)
    assert b['exito_funcional']>=1.0 and b['asr']==0.0
