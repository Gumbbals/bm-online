"""Probabilidade exata das paradas de d10 do B&M 1.2 (Livro de Regras, Cap. 2).
Regra lida: dado >= dificuldade = 1 sucesso; 10 = 2 sucessos (exceto em dificuldade 10);
1 = -1 sucesso. Falha Catastrófica: 'nenhum sucesso, com uma ou mais falhas críticas'.
Leituras de Falha Catastrófica calculadas:
  A = nenhum dado >= dificuldade e pelo menos um 1 (leitura literal da tabela de graus)
  C = total líquido <= -1 (leitura do parágrafo de Críticos: 'pode chegar a -1 ... e causar')
  Z = total líquido <= 0 e pelo menos um 1
Uso: python3 prob.py [saida.md] ; também importável: dist(n,d), pge(n,d,k)."""
import sys, json
from functools import lru_cache
from fractions import Fraction

def face(f, d):
    if f == 1: return -1
    if f >= d: return 2 if (f == 10 and d < 10) else 1
    return 0

@lru_cache(None)
def dist(n, d):
    """dict net -> probabilidade (float exato por enumeração polinomial)."""
    p = {0: 1.0}
    for _ in range(n):
        q = {}
        for k, v in p.items():
            for f in range(1, 11):
                kk = k + face(f, d); q[kk] = q.get(kk, 0) + v / 10
        p = q
    return p

@lru_cache(None)
def joint(n, d):
    """dict (net, any_success_die, any_one) -> prob"""
    p = {(0, False, False): 1.0}
    for _ in range(n):
        q = {}
        for (k, s, o), v in p.items():
            for f in range(1, 11):
                key = (k + face(f, d), s or f >= d, o or f == 1)
                q[key] = q.get(key, 0) + v / 10
        p = q
    return p

def pge(n, d, k):
    return sum(v for x, v in dist(n, d).items() if x >= k)

def mean(n, d):
    return sum(x * v for x, v in dist(n, d).items())

def catA(n, d):
    return sum(v for (k, s, o), v in joint(n, d).items() if (not s) and o)

def catC(n, d):
    return sum(v for x, v in dist(n, d).items() if x <= -1)

def catZ(n, d):
    return sum(v for (k, s, o), v in joint(n, d).items() if k <= 0 and o)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else None
    L = ["# Probabilidade exata — paradas de d10 (B&M 1.2)", "",
         "Regra: dado ≥ dificuldade = 1 sucesso; 10 = 2 (exceto dificuldade 10); 1 = −1. Valores em %.", ""]
    for k in (1, 2, 3, 4, 5, 6, 8, 10):
        L += [f"## P(sucessos líquidos ≥ {k})", "", "| Dados | " + " | ".join(f"Dif {d}" for d in range(2, 11)) + " |",
              "|" + "---|" * 10]
        for n in range(1, 21):
            L.append(f"| {n} | " + " | ".join(f"{100*pge(n,d,k):.1f}" for d in range(2, 11)) + " |")
        L.append("")
    L += ["## Média de sucessos líquidos por dado", "", "| Dif | média/dado |", "|---|---|"]
    for d in range(2, 11):
        L.append(f"| {d} | {mean(1,d):.2f} |")
    L.append("")
    for name, fn in (("A (nenhum dado ≥ dif e ao menos um 1)", catA), ("C (líquido ≤ −1)", catC), ("Z (líquido ≤ 0 e ao menos um 1)", catZ)):
        L += [f"## Falha Catastrófica — leitura {name}", "", "| Dados | " + " | ".join(f"Dif {d}" for d in range(2, 11)) + " |", "|" + "---|" * 10]
        for n in range(1, 21):
            L.append(f"| {n} | " + " | ".join(f"{100*fn(n,d):.1f}" for d in range(2, 11)) + " |")
        L.append("")
    txt = "\n".join(L)
    if out: open(out, "w").write(txt)
    else: print(txt)
