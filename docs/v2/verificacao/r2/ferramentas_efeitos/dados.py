"""Calculo proprio (verificador) das paradas de d10 do B&M, por convolucao exata em fracoes.
Regras parametrizaveis: crit10 = '2sempre' (RB-0001 aplicado) ou '2exceto10' (texto 1.2)."""
from fractions import Fraction as F
from functools import lru_cache
def valor(face, dif, crit10='2sempre'):
    if face == 1: return -1
    if face >= dif:
        if face == 10 and not (crit10 == '2exceto10' and dif == 10): return 2
        return 1
    return 0
@lru_cache(None)
def dist(n, dif, crit10='2sempre'):
    p = {0: F(1)}
    for _ in range(n):
        q = {}
        for k, v in p.items():
            for f in range(1, 11):
                kk = k + valor(f, dif, crit10); q[kk] = q.get(kk, 0) + v / 10
        p = q
    return p
@lru_cache(None)
def conj(n, dif, crit10='2sempre'):
    """(liquido, algum_dado>=dif, algum_1) -> prob"""
    p = {(0, False, False): F(1)}
    for _ in range(n):
        q = {}
        for (k, s, o), v in p.items():
            for f in range(1, 11):
                key = (k + valor(f, dif, crit10), s or f >= dif, o or f == 1)
                q[key] = q.get(key, 0) + v / 10
        p = q
    return p
def pge(n, dif, k, crit10='2sempre'):
    return float(sum(v for x, v in dist(n, dif, crit10).items() if x >= k))
def media(n, dif, crit10='2sempre'):
    return float(sum(x * v for x, v in dist(n, dif, crit10).items()))
def fcat(n, dif, crit10='2sempre'):
    """Falha Catastrofica: nenhum dado na dificuldade e ao menos um 1."""
    return float(sum(v for (k, s, o), v in conj(n, dif, crit10).items() if (not s) and o))
def ple(n, dif, k, crit10='2sempre'):
    return float(sum(v for x, v in dist(n, dif, crit10).items() if x <= k))
def dif_final(base, mods):
    """mods: soma dos redutores (positivo = reduz). Teto -3, piso 3."""
    red = min(3, mods)
    return max(3, base - red)

def prolongado(n, dif, meta, rolagens, neg_subtrai=True, fc='zera', crit10='2sempre'):
    """Prob. de atingir a meta em ate 'rolagens'. fc: 'zera' (zera e encerra), 'metade' (corta e segue), 'nada'.
    neg_subtrai: total negativo de uma rolagem subtrai do acumulado (piso 0)."""
    J = conj(n, dif, crit10)
    estados = {0: F(1)}; ok = F(0)
    for _ in range(rolagens):
        novo = {}
        for acc, p in estados.items():
            for (k, s, o), v in J.items():
                cat = (not s) and o
                if cat and fc == 'zera':
                    continue  # encerra sem meta
                if cat and fc == 'metade':
                    a = acc // 2
                else:
                    a = acc + (k if (k > 0 or neg_subtrai) else 0)
                    a = max(0, a)
                if a >= meta: ok += p * v
                else: novo[a] = novo.get(a, 0) + p * v
        estados = novo
    return float(ok)
