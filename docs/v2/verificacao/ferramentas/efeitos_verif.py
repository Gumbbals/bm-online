"""Verificador independente de efeitos-v2.md (seções 5 e 6). Usa dados.py (frações exatas)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from dados import dist, conj, pge, fcat, valor
from fractions import Fraction as F

def media_piso0(n, d):
    return float(sum(max(x, 0) * v for x, v in dist(n, d).items()))
def media_liq(n, d):
    return float(sum(x * v for x, v in dist(n, d).items()))

def ritual(n, d0, meta, R):
    """Minha leitura de §3.12: cada rolagem custa 1 Espiritualidade (R já é o menor entre teto e reserva);
    sem sucesso líquido (≤0): +1 na dificuldade, até 10; Falha Catastrófica: acumulado //2 e (por ser rolagem
    sem sucesso líquido) +1 na dificuldade; sucesso: soma o líquido."""
    st = {(0, d0): F(1)}; ok = F(0)
    for _ in range(R):
        nx = {}
        for (acc, d), p in st.items():
            for (k, s, o), w in conj(n, d).items():
                cat = (not s) and o
                if cat: a2, d2 = acc // 2, min(d + 1, 10)
                elif k <= 0: a2, d2 = acc, min(d + 1, 10)
                else: a2, d2 = acc + k, d
                if a2 >= meta: ok += p * w
                else: nx[(a2, d2)] = nx.get((a2, d2), 0) + p * w
        st = nx
    return float(ok)

def faces_liq(faces, d):
    return sum(valor(f, d) for f in faces)
def eh_cat(faces, d):
    return all(f < d for f in faces) and any(f == 1 for f in faces)

if __name__ == '__main__':
    print('## 5.1 (dif 6): P(>=1) · média com piso 0 · [média líquida sem piso]')
    for s in range(9, -1, -1):
        n = 10 - s
        def cel(m): return f'{100*pge(m,6,1):.0f}% · {media_piso0(m,6):.1f} [{media_liq(m,6):.2f}]'
        # 1.2: 10 vale 2 na dif 6 também (a exceção era só na dif 10)
        print(s, '|', cel(n), '|', cel(n+1), '|', cel(n+3), '|', cel(n+5))
    print('\n## 5.2 Falha Catastrófica')
    for n in (3, 5, 8, 12):
        print(n, ' | '.join(f'{100*fcat(n,d):.1f}%' for d in (4, 6, 8, 10)), '| dif7:', f'{100*fcat(n,7):.1f}%')
    print('\n## 5.3 P(>=N)')
    for n, d in ((3,6),(5,6),(7,6),(10,6),(10,8),(12,4)):
        print(n, d, ' | '.join(f'{100*pge(n,d,k):.0f}%' for k in (2,3,4,5)))
    print('\n## 5.4 rituais')
    for nome, n, d, meta, R in [('S7 M', 6, 6, 10, 6), ('S4 M meta12', 10, 8, 12, 12), ('S4 M meta20', 10, 8, 20, 12),
                                ('S3 M', 12, 8, 30, 14), ('S1 M', 14, 8, 50, 18)]:
        print(nome, n, d, meta, R, f'{100*ritual(n,d,meta,R):.1f}%')
