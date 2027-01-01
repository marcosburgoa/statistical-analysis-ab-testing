"""Relatório e notebooks: consistência com os critérios de aceite e privacidade."""
import json

import pytest

from src.utils import RAIZ, verificar_privacidade

DADOS = RAIZ / "reports" / "data"
pytestmark = pytest.mark.skipif(not (DADOS / "validacao.json").exists(), reason="rode python main.py antes")


def _j(n):
    return json.loads((DADOS / f"{n}.json").read_text(encoding="utf-8"))


def test_poder_empirico_entre_77_e_83():
    assert 0.77 <= _j("validacao")["poder_empirico"] <= 0.83


def test_falso_positivo_aa_entre_4_e_6():
    assert 0.04 <= _j("validacao")["aa_falso_positivo"] <= 0.06


def test_espiar_infla_o_erro():
    v = _j("validacao")
    assert v["fpr_espiando"] > 2 * v["fpr_olhando_fim"]


def test_srm_detecta_problema_plantado_e_aprova_o_normal():
    s = _j("saude")
    assert s["p_srm"] > 0.001 and s["srm_ruim"]["p"] < 0.001


def test_relatorio_sem_termos_proibidos_e_marcado_como_simulado():
    html = (RAIZ / "reports" / "relatorio.html").read_text(encoding="utf-8")
    verificar_privacidade(html)
    assert "Dados simulados" in html
