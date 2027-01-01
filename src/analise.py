"""Análise de um experimento A/B (um cliente por linha) e regra de decisão pré-definida."""
from __future__ import annotations

import pandas as pd
from scipy import stats

from src import estatistica as e
from src.utils import ALFA, EFEITO_VERDADEIRO, ELEGIVEIS, LIMITE_CANCELAMENTO


def _contagens(df: pd.DataFrame, coluna: str) -> tuple[int, int, int, int]:
    c, t = df[df.grupo == "controle"][coluna], df[df.grupo == "tratamento"][coluna]
    return int(c.sum()), len(c), int(t.sum()), len(t)


def analisar(df: pd.DataFrame, efeito_minimo: float = EFEITO_VERDADEIRO) -> dict:
    """Roda a análise completa e aplica a regra de decisão escrita no plano.

    Regra: lançar se (1) o limite inferior do intervalo de confiança da diferença de reativação
    (Newcombe) for maior que zero e (2) o aumento estimado do cancelamento for de no máximo 0,5 ponto percentual.
    """
    x1, n1, x2, n2 = _contagens(df, "reativou")
    z, p = e.teste_z_proporcoes(x1, n1, x2, n2)
    dif = x2 / n2 - x1 / n1
    ic_n, ic_w = e.ic_newcombe(x1, n1, x2, n2), e.ic_wald(x1, n1, x2, n2)

    a = df[df.grupo == "controle"].receita_90d.to_numpy()
    b = df[df.grupo == "tratamento"].receita_90d.to_numpy()
    w = e.welch(a, b)
    mw = float(stats.mannwhitneyu(b, a, alternative="two-sided").pvalue)

    y1, m1, y2, m2 = _contagens(df, "cancelou")
    dif_c = y2 / m2 - y1 / m1
    ic_c = e.ic_newcombe(y1, m1, y2, m2)
    _, p_c = e.teste_z_proporcoes(y1, m1, y2, m2)

    primaria_ok = ic_n[0] > 0
    protecao_ok = dif_c <= LIMITE_CANCELAMENTO
    if primaria_ok and protecao_ok:
        decisao = "Lançar"
    elif primaria_ok:
        decisao = "Não lançar como está (cancelamentos acima do limite)"
    elif ic_n[1] >= efeito_minimo:
        decisao = "Inconclusivo: ampliar o teste"
    else:
        decisao = "Não lançar (efeito menor que o mínimo relevante)"

    restantes = max(ELEGIVEIS - len(df), 0)
    return {
        "n_controle": n1, "n_tratamento": n2,
        "taxa_controle": x1 / n1, "taxa_tratamento": x2 / n2, "reativados_controle": x1, "reativados_tratamento": x2,
        "diferenca": dif, "diferenca_relativa": dif / (x1 / n1) if x1 else float("nan"),
        "ic_newcombe": ic_n, "ic_wald": ic_w, "z": z, "p": p, "h_cohen": e.cohen_h(x1 / n1, x2 / n2),
        "receita_controle": float(a.mean()), "receita_tratamento": float(b.mean()),
        "receita_dif": w["diferenca"], "receita_ic": w["ic"], "receita_p_welch": w["p"], "receita_p_mannwhitney": mw,
        "cancel_controle": y1 / m1, "cancel_tratamento": y2 / m2, "cancel_dif": dif_c, "cancel_ic": ic_c, "cancel_p": p_c,
        "primaria_ok": bool(primaria_ok), "protecao_ok": bool(protecao_ok), "decisao": decisao,
        "clientes_restantes": restantes,
        "receita_incremental": w["diferenca"] * restantes,
        "receita_incremental_ic": (w["ic"][0] * restantes, w["ic"][1] * restantes),
        "alfa": ALFA,
    }
