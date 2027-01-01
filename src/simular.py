"""Simulação do experimento A/B: campanha de reativação para clientes do grupo "Em risco".

Os dados são SIMULADOS, com semente fixa. O efeito verdadeiro é conhecido (só assim se pode validar o método).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from src.utils import (CANCELA_CONTROLE, CANCELA_TRATAMENTO, EFEITO_VERDADEIRO, SEMENTE, TAXA_BASE, TICKET_MEDIO)

SIGMA_TICKET = 0.6


def simular_experimento(n_por_grupo: int, semente: int = SEMENTE, efeito: float = EFEITO_VERDADEIRO,
                        problema_srm: bool = False) -> pd.DataFrame:
    """Gera um cliente por linha.

    grupo:            atribuição aleatória 50/50 (0 = controle, 1 = tratamento)
    valor_historico:  receita passada (R$), medida antes do teste
    recencia_dias:    dias desde a última compra, medida antes do teste
    reativou:         comprou ao menos uma vez nos 90 dias seguintes (métrica primária)
    receita_90d:      receita nos 90 dias seguintes, com zeros (métrica secundária)
    cancelou:         cancelou a inscrição nas mensagens (métrica de proteção)
    problema_srm:     simula um erro de registro que perde 6% do grupo de tratamento (divisão deixa de ser 50/50)
    """
    rng = np.random.default_rng(semente)
    n = 2 * n_por_grupo
    grupo = rng.permutation(np.r_[np.zeros(n_por_grupo, dtype=int), np.ones(n_por_grupo, dtype=int)])

    valor_historico = rng.lognormal(mean=np.log(3000), sigma=0.8, size=n)
    recencia = rng.integers(365, 1500, size=n)

    p_reativa = TAXA_BASE + efeito * grupo
    reativou = rng.random(n) < p_reativa

    n_compras = np.where(reativou, 1 + np.minimum(rng.poisson(0.6, size=n), 2), 0)
    mu = np.log(TICKET_MEDIO) - SIGMA_TICKET**2 / 2
    tickets = rng.lognormal(mean=mu, sigma=SIGMA_TICKET, size=(n, 3))
    receita = (tickets * (np.arange(3) < n_compras[:, None])).sum(axis=1)

    cancelou = rng.random(n) < np.where(grupo == 1, CANCELA_TRATAMENTO, CANCELA_CONTROLE)

    df = pd.DataFrame({
        "cliente_id": [f"S{i:06d}" for i in range(1, n + 1)],
        "grupo": np.where(grupo == 1, "tratamento", "controle"),
        "valor_historico": valor_historico.round(2),
        "recencia_dias": recencia,
        "reativou": reativou.astype(int),
        "receita_90d": receita.round(2),
        "cancelou": cancelou.astype(int),
    })
    if problema_srm:
        perdidos = (df.grupo == "tratamento") & (rng.random(n) < 0.06)
        df = df[~perdidos].reset_index(drop=True)
    return df
