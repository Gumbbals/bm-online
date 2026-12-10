"""Motor independente da rodada 2 (verificador de efeitos-v2.md).
Contagem exata com inteiros (pesos em 10^n), sem frações e sem reaproveitar dados.py.
Regra 2.0: face 1 = -1; face >= dif = 1; face 10 = 2 em QUALQUER dificuldade (RB-0001);
Falha Catastrófica = nenhum dado >= dif e ao menos um 1 (RB-0002)."""
from functools import lru_cache
import random

def valor(face, dif):
    if face == 1:
        return -1
    if face == 10:
        return 2
    return 1 if face >= dif else 0

@lru_cache(None)
def conj(n, dif):
    """dict (liquido, algum_na_dif, algum_1) -> contagem inteira, total 10**n."""
    p = {(0, False, False): 1}
    for _ in range(n):
        q = {}
        for (k, s, o), c in p.items():
            for f in range(1, 11):
                key = (k + valor(f, dif), s or f >= dif, o or f == 1)
                q[key] = q.get(key, 0) + c
        p = q
    return p

def _tot(n):
    return 10 ** n

def p_ge(n, dif, k):
    return sum(c for (x, s, o), c in conj(n, dif).items() if x >= k) / _tot(n)

def p_fc(n, dif):
    return sum(c for (x, s, o), c in conj(n, dif).items() if (not s) and o) / _tot(n)

def media_piso0(n, dif):
    return sum(max(x, 0) * c for (x, s, o), c in conj(n, dif).items()) / _tot(n)

def media_liq(n, dif):
    return sum(x * c for (x, s, o), c in conj(n, dif).items()) / _tot(n)

def faces_res(faces, dif):
    """'FC' ou o total líquido."""
    if all(f < dif for f in faces) and any(f == 1 for f in faces):
        return 'FC'
    return sum(valor(f, dif) for f in faces)

def ritual(n, d0, meta, rolagens):
    """§3.12: líquido > 0 soma; líquido <= 0: +1 na dificuldade (até 10);
    Falha Catastrófica: acumulado // 2 e conta como rolagem sem sucesso líquido (+1), como no Ex. 13."""
    est = {(0, d0): 1.0}
    ok = 0.0
    for _ in range(rolagens):
        nx = {}
        for (acc, d), p in est.items():
            tot = _tot(n)
            for (x, s, o), c in conj(n, d).items():
                w = p * c / tot
                if (not s) and o:
                    a2, d2 = acc // 2, min(10, d + 1)
                elif x <= 0:
                    a2, d2 = acc, min(10, d + 1)
                else:
                    a2, d2 = acc + x, d
                if a2 >= meta:
                    ok += w
                else:
                    nx[(a2, d2)] = nx.get((a2, d2), 0.0) + w
        est = nx
    return ok

def ritual_mc(n, d0, meta, rolagens, N=200000, seed=7):
    """Conferência por sorteio (Monte Carlo) do mesmo modelo."""
    rnd = random.Random(seed)
    ok = 0
    for _ in range(N):
        acc, d = 0, d0
        for _ in range(rolagens):
            faces = [rnd.randint(1, 10) for _ in range(n)]
            r = faces_res(faces, d)
            if r == 'FC':
                acc //= 2; d = min(10, d + 1)
            elif r <= 0:
                d = min(10, d + 1)
            else:
                acc += r
            if acc >= meta:
                ok += 1; break
    return ok / N

def mc_basico(n, dif, N=200000, seed=11):
    rnd = random.Random(seed)
    ge1 = fc = 0; soma = 0
    for _ in range(N):
        faces = [rnd.randint(1, 10) for _ in range(n)]
        r = faces_res(faces, dif)
        if r == 'FC':
            fc += 1; x = sum(valor(f, dif) for f in faces)
        else:
            x = r
        ge1 += x >= 1; soma += max(x, 0)
    return ge1 / N, soma / N, fc / N
