"""Tabela da Etapa 4: parada da 1.2 (pontos de Sequência) × parada 2.0 (pontos + Habilidade-assinatura),
nas dificuldades 6 e 8 e, para a 10, com e sem a errata RB-0001 (10 vale 2 sempre).
Saída: prob/efeitos.md"""
def dist(n, d, crit10=True):
    p = {0: 1.0}
    for _ in range(n):
        q = {}
        for k, v in p.items():
            for f in range(1, 11):
                x = -1 if f == 1 else ((2 if (f == 10 and (crit10 or d < 10)) else 1) if f >= d else 0)
                q[k + x] = q.get(k + x, 0) + v / 10
        p = q
    return p
def P(n, d, k=1, crit10=True): return sum(v for s, v in dist(n, d, crit10).items() if s >= k)
def M(n, d, crit10=True): return sum(max(s, 0) * v for s, v in dist(n, d, crit10).items())
out = ['# Probabilidades da Etapa 4 (gerado por scripts/prob_efeitos.py)', '',
       'P(≥1) = chance de o efeito existir; M = média de sucessos líquidos (negativos contam 0); +H = Habilidade-assinatura somada à parada.', '',
       '| Seq. | pts | 1.2 dif 6 P / M | 2.0 +2 dif 6 P / M | 2.0 +5 dif 6 P / M | 1.2 dif 8 P / M | 2.0 +2 dif 8 P / M | dif 10, 1.2 P | dif 10, 2.0 +2 P |', '|---|---|---|---|---|---|---|---|---|']
for seq in range(9, -1, -1):
    n = 10 - seq
    row = [f'{seq}', f'{n}']
    for (pool, d) in ((n, 6), (n + 2, 6), (n + 5, 6), (n, 8), (n + 2, 8)):
        row.append(f'{P(pool, d):.0%} / {M(pool, d):.1f}')
    row.append(f'{P(n, 10, 1, False):.0%}')
    row.append(f'{P(n + 2, 10, 1, True):.0%}')
    out.append('| ' + ' | '.join(row) + ' |')
open('prob/efeitos.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
