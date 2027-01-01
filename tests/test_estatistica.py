"""Funções estatísticas contra valores conhecidos e contra scipy/statsmodels."""
import math

import numpy as np
import pytest
from statsmodels.stats.proportion import proportion_confint, proportions_ztest
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

from src import estatistica as e
from src.simular import simular_experimento


def test_tamanho_amostra_valor_conhecido():
    assert e.tamanho_amostra(0.04, 0.05) in (6745, 6746, 6747)


def test_tamanho_amostra_bate_com_statsmodels():
    h = abs(proportion_effectsize(0.05, 0.04))
    n_sm = NormalIndPower().solve_power(effect_size=h, alpha=0.05, power=0.8, alternative="two-sided")
    assert abs(e.tamanho_amostra(0.04, 0.05) - n_sm) / n_sm < 0.01


def test_poder_no_tamanho_calculado_e_80_por_cento():
    assert e.poder_teste(e.tamanho_amostra(0.04, 0.05), 0.04, 0.05) == pytest.approx(0.80, abs=0.002)


def test_cohen_h():
    assert e.cohen_h(0.04, 0.05) == pytest.approx(0.0476, abs=1e-3)


def test_z_bate_com_statsmodels():
    z, p = e.teste_z_proporcoes(270, 6747, 337, 6747)
    z_sm, p_sm = proportions_ztest([337, 270], [6747, 6747])
    assert z == pytest.approx(z_sm, rel=1e-9) and p == pytest.approx(p_sm, rel=1e-9)


def test_wilson_valor_conhecido():
    l, u = e.ic_wilson(10, 100)
    assert (l, u) == pytest.approx((0.0552, 0.1744), abs=5e-4)
    l_sm, u_sm = proportion_confint(10, 100, method="wilson")
    assert (l, u) == pytest.approx((l_sm, u_sm), abs=1e-9)


def test_intervalos_contem_a_diferenca_e_sao_parecidos():
    w, nc = e.ic_wald(270, 6747, 337, 6747), e.ic_newcombe(270, 6747, 337, 6747)
    d = 337 / 6747 - 270 / 6747
    assert w[0] < d < w[1] and nc[0] < d < nc[1]
    assert abs(w[0] - nc[0]) < 0.001


def test_srm():
    assert e.teste_srm(5000, 5000) == pytest.approx(1.0)
    assert e.teste_srm(5000, 5400) < 0.001
    assert e.teste_srm(5000, 5060) > 0.05


def test_simulacao_reprodutivel_e_com_tamanho_certo():
    a, b = simular_experimento(500, semente=7), simular_experimento(500, semente=7)
    assert a.equals(b) and len(a) == 1000 and a.grupo.value_counts().eq(500).all()


def test_simulacao_com_problema_srm_perde_tratamento():
    d = simular_experimento(5000, problema_srm=True)
    assert (d.grupo == "tratamento").sum() < (d.grupo == "controle").sum()
    assert e.teste_srm((d.grupo == "controle").sum(), (d.grupo == "tratamento").sum()) < 0.001


def test_aa_falso_positivo_perto_de_5_por_cento():
    rng = np.random.default_rng(1)
    n, rodadas = 6747, 1500
    x1, x2 = rng.binomial(n, 0.04, rodadas), rng.binomial(n, 0.04, rodadas)
    fp = np.mean([e.teste_z_proporcoes(a, n, b, n)[1] < 0.05 for a, b in zip(x1, x2)])
    assert 0.035 < fp < 0.065
