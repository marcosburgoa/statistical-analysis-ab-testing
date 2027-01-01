"""Funções estatísticas do teste A/B (abordagem clássica), escritas de forma explícita e testadas.

Todas as proporções são números entre 0 e 1. Testes bilaterais, salvo indicação contrária.
"""
from __future__ import annotations

import math

import numpy as np
from scipy import stats


# ---------- planejamento ----------
def tamanho_amostra(p1: float, p2: float, alfa: float = 0.05, poder: float = 0.80) -> int:
    """Clientes **por grupo** para detectar p1 contra p2 (teste z bilateral de duas proporções)."""
    z_a = stats.norm.ppf(1 - alfa / 2)
    z_b = stats.norm.ppf(poder)
    pm = (p1 + p2) / 2
    numerador = (z_a * math.sqrt(2 * pm * (1 - pm)) + z_b * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return math.ceil(numerador / (p2 - p1) ** 2)


def poder_teste(n_por_grupo: int, p1: float, p2: float, alfa: float = 0.05) -> float:
    """Poder do teste z bilateral de duas proporções, com n clientes por grupo (aproximação normal)."""
    z_a = stats.norm.ppf(1 - alfa / 2)
    pm = (p1 + p2) / 2
    dp = math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    z = (abs(p2 - p1) * math.sqrt(n_por_grupo) - z_a * math.sqrt(2 * pm * (1 - pm))) / dp
    return float(stats.norm.cdf(z))


def cohen_h(p1: float, p2: float) -> float:
    """Tamanho de efeito para duas proporções (h de Cohen)."""
    return 2 * math.asin(math.sqrt(p2)) - 2 * math.asin(math.sqrt(p1))


# ---------- saúde do experimento ----------
def teste_srm(n_controle: int, n_tratamento: int, proporcao_esperada: float = 0.5) -> float:
    """Valor-p do teste de razão de amostras (SRM): a divisão observada condiz com a planejada?"""
    total = n_controle + n_tratamento
    esperado = [total * (1 - proporcao_esperada), total * proporcao_esperada]
    return float(stats.chisquare([n_controle, n_tratamento], f_exp=esperado).pvalue)


def diferenca_padronizada(a: np.ndarray, b: np.ndarray) -> float:
    """Diferença padronizada de médias (antes do teste, |valor| < 0,1 indica grupos equilibrados)."""
    dp = math.sqrt((np.var(a, ddof=1) + np.var(b, ddof=1)) / 2)
    return float((np.mean(b) - np.mean(a)) / dp)


# ---------- duas proporções ----------
def teste_z_proporcoes(x1: int, n1: int, x2: int, n2: int) -> tuple[float, float]:
    """Teste z de duas proporções com variância combinada. Retorna (z, valor-p bilateral)."""
    p1, p2 = x1 / n1, x2 / n2
    p = (x1 + x2) / (n1 + n2)
    erro = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    z = (p2 - p1) / erro
    return z, float(2 * stats.norm.sf(abs(z)))


def ic_wald(x1: int, n1: int, x2: int, n2: int, confianca: float = 0.95) -> tuple[float, float]:
    """Intervalo de confiança (Wald) para p2 - p1."""
    p1, p2 = x1 / n1, x2 / n2
    z = stats.norm.ppf(1 - (1 - confianca) / 2)
    erro = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    d = p2 - p1
    return d - z * erro, d + z * erro


def ic_wilson(x: int, n: int, confianca: float = 0.95) -> tuple[float, float]:
    """Intervalo de confiança de Wilson para uma proporção."""
    z = stats.norm.ppf(1 - (1 - confianca) / 2)
    p = x / n
    centro = (p + z**2 / (2 * n)) / (1 + z**2 / n)
    meia = z * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / (1 + z**2 / n)
    return centro - meia, centro + meia


def ic_newcombe(x1: int, n1: int, x2: int, n2: int, confianca: float = 0.95) -> tuple[float, float]:
    """Intervalo de Newcombe (combina os intervalos de Wilson) para p2 - p1; melhor com taxas baixas."""
    p1, p2 = x1 / n1, x2 / n2
    l1, u1 = ic_wilson(x1, n1, confianca)
    l2, u2 = ic_wilson(x2, n2, confianca)
    d = p2 - p1
    return (d - math.sqrt((p2 - l2) ** 2 + (u1 - p1) ** 2), d + math.sqrt((u2 - p2) ** 2 + (p1 - l1) ** 2))


# ---------- média (receita por cliente) ----------
def ic_bootstrap_diferenca_medias(a: np.ndarray, b: np.ndarray, repeticoes: int = 2000,
                                  confianca: float = 0.95, semente: int = 42) -> tuple[float, float]:
    """Intervalo de confiança por reamostragem (percentil) para mean(b) - mean(a)."""
    rng = np.random.default_rng(semente)
    dif = np.empty(repeticoes)
    for i in range(repeticoes):
        dif[i] = rng.choice(b, b.size).mean() - rng.choice(a, a.size).mean()
    alfa = (1 - confianca) / 2
    return float(np.quantile(dif, alfa)), float(np.quantile(dif, 1 - alfa))


def welch(a: np.ndarray, b: np.ndarray, confianca: float = 0.95) -> dict:
    """Teste t de Welch (variâncias diferentes) para mean(b) - mean(a), com intervalo de confiança."""
    res = stats.ttest_ind(b, a, equal_var=False)
    ic = res.confidence_interval(confianca)
    return {"diferenca": float(b.mean() - a.mean()), "p": float(res.pvalue), "ic": (float(ic.low), float(ic.high))}
