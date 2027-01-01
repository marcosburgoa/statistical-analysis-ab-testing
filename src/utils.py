"""Utilitários: caminhos, parâmetros do cenário simulado e verificação de termos proibidos."""
from __future__ import annotations

import os
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SEMENTE = 42

# ---- Parâmetros do cenário ----
# Vindos dos projetos 1 e 2 (números agregados já publicados):
ELEGIVEIS = 25_662        # clientes do grupo "Em risco"
TICKET_MEDIO = 135.0      # R$ por compra, grupo "Em risco"
# Premissas declaradas (NÃO medidas em dados reais):
TAXA_BASE = 0.04          # reativação em 90 dias sem campanha
EFEITO_VERDADEIRO = 0.01  # +1 ponto percentual com a campanha (conhecido só porque os dados são simulados)
CANCELA_CONTROLE = 0.010
CANCELA_TRATAMENTO = 0.013
# Plano do teste (definido antes de olhar os dados):
ALFA = 0.05
PODER = 0.80
LIMITE_CANCELAMENTO = 0.005   # aumento máximo aceito no cancelamento de inscrição: 0,5 ponto percentual

PALETA = ["#0072B2", "#E69F00", "#009E73", "#D55E00", "#CC79A7", "#56B4E9", "#F0E442", "#555555"]


def _termos_proibidos() -> list[str]:
    bruto = os.environ.get("TERMOS_PROIBIDOS", "")
    return [t.strip().lower() for t in bruto.split(",") if t.strip()]


def verificar_privacidade(texto) -> None:
    """Falha se o texto contiver algum termo de TERMOS_PROIBIDOS (separados por vírgula)."""
    t = str(texto).lower()
    for termo in _termos_proibidos():
        if termo in t:
            raise AssertionError("Termo proibido encontrado no conteúdo (ver TERMOS_PROIBIDOS).")
