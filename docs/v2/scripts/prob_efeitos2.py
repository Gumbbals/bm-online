"""Probabilidades do efeitos-v2.md (regra 2.0: 10 vale 2 sucessos em qualquer dificuldade, RB-0001;
Falha Catastrófica = nenhum dado na dificuldade e ao menos um 1, leitura A).
Saída: prob/efeitos2.md. Também importável: P, M, cat, ritual."""
from functools import lru_cache
def face(f, d):
    if f == 1: return -1
    if f >= d: return 2 if f == 10 else 1
    return 0
@lru_cache(None)
def joint(n, d):
    p = {(0, False, False): 1.0}
    for _ in range(n):
        q = {}
        for (k, s, o), v in p.items():
            for f in range(1, 11):
                key = (k + face(f, d), s or f >= d, o or f == 1)
                q[key] = q.get(key, 0) + v / 10
        p = q
    return p
def dist(n, d):
    r = {}
    for (k, s, o), v in joint(n, d).items(): r[k] = r.get(k, 0) + v
    return r
def P(n, d, k=1): return sum(v for x, v in dist(n, d).items() if x >= k)
def M(n, d): return sum(max(x, 0) * v for x, v in dist(n, d).items())
def cat(n, d): return sum(v for (k, s, o), v in joint(n, d).items() if (not s) and o)
def net(faces, d): return sum(face(f, d) for f in faces)
def ritual(n, d0, meta, R):
    """P de atingir a meta em até R rolagens: falha (líquido<=0) soma +1 na dificuldade (teto 10);
    Falha Catastrófica corta o acumulado pela metade (para baixo); acumulado só soma líquidos positivos."""
    from collections import defaultdict
    st = {(0, d0): 1.0}; ok = 0.0
    for _ in range(R):
        nx = defaultdict(float)
        for (acc, d), v in st.items():
            for (k, s, o), w in joint(n, d).items():
                if (not s) and o: a2, d2 = acc // 2, min(d + 1, 10)
                elif k <= 0: a2, d2 = acc, min(d + 1, 10)
                else: a2, d2 = acc + k, d
                if a2 >= meta: ok += v * w
                else: nx[(a2, d2)] += v * w
        st = nx
    return ok
if __name__ == '__main__':
    out = ['# Probabilidades do sistema de Efeitos 2.0 (gerado por scripts/prob_efeitos2.py)', '',
           'Regra 2.0: dado na dificuldade = 1 sucesso; 10 = 2 sucessos em qualquer dificuldade (RB-0001); 1 = −1. Valores exatos por enumeração.', '',
           '## 1. Chance de o efeito existir (P≥1) e média de sucessos líquidos', '',
           '| Dados | dif 3 | dif 4 | dif 5 | dif 6 | dif 7 | dif 8 | dif 10 |', '|---|---|---|---|---|---|---|---|']
    for n in range(1, 16):
        out.append(f'| {n} | ' + ' | '.join(f'{P(n,d):.0%} · {M(n,d):.1f}' for d in (3,4,5,6,7,8,10)) + ' |')
    out += ['', '## 2. Chance de chegar a N sucessos líquidos (para planejar a alocação)', '',
            '| Dados | dif | ≥2 | ≥3 | ≥4 | ≥5 | ≥6 |', '|---|---|---|---|---|---|---|']
    for n in (2, 3, 4, 5, 6, 7, 8, 10, 12, 15):
        for d in (4, 6, 8):
            out.append(f'| {n} | {d} | ' + ' | '.join(f'{P(n,d,k):.0%}' for k in (2,3,4,5,6)) + ' |')
    out += ['', '## 3. Falha Catastrófica (nenhum dado na dificuldade e ao menos um 1)', '',
            '| Dados | dif 4 | dif 6 | dif 8 | dif 10 |', '|---|---|---|---|---|']
    for n in (1, 2, 3, 4, 5, 6, 8, 10, 12, 15):
        out.append(f'| {n} | ' + ' | '.join(f'{cat(n,d):.1%}' for d in (4,6,8,10)) + ' |')
    out += ['', '## 4. Parada da 1.2 × parada 2.0 (pontos de Sequência + Habilidade-assinatura), dificuldade 6', '',
            '| Seq. | 1.2 P≥1 · média | 2.0 H=1 | 2.0 H=3 | 2.0 H=5 |', '|---|---|---|---|---|']
    for s in range(9, -1, -1):
        n = 10 - s
        out.append(f'| {s} | {P(n,6):.0%} · {M(n,6):.1f} | ' + ' | '.join(f'{P(n+h,6):.0%} · {M(n+h,6):.1f}' for h in (1,3,5)) + ' |')
    out += ['', '## 5. Ritual de efeito: chance de atingir a meta dentro do máximo de rolagens', '',
            'Rolagens = o menor entre Determinação máxima efetiva + pontos de Sequência e a reserva de Espiritualidade (1 ponto por rolagem). Cada rolagem sem sucesso líquido soma +1 na dificuldade; Falha Catastrófica corta o acumulado pela metade.', '',
            '| Caso | Dados | dif inicial | Meta | Rolagens | Chance |', '|---|---|---|---|---|---|']
    # rolagens = min(Determinação + pontos, reserva de Espiritualidade), pois cada rolagem custa 1 ponto
    casos = [('Seq. 7 Místico (res. 6), H 3, Det 5', 6, 6, 10, 6), ('Seq. 5 Místico (res. 10), H 4, Det 6', 9, 6, 15, 10),
             ('Seq. 4 Místico (res. 12), H 4, Det 7', 10, 8, 12, 12), ('Seq. 4 Místico (res. 12), H 4, Det 7', 10, 8, 20, 12),
             ('Seq. 4 Corpóreo (res. 9), H 4, Det 7', 10, 8, 8, 9), ('Seq. 3 Místico (res. 14), H 5, Det 7', 12, 8, 30, 14),
             ('Seq. 1 Místico (res. 18), H 5, Det 9', 14, 8, 50, 18)]
    for nome, n, d, meta, R in casos:
        out.append(f'| {nome} | {n} | {d} | {meta} | {R} | {ritual(n,d,meta,R):.0%} |')
    open('prob/efeitos2.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print('\n'.join(out))
