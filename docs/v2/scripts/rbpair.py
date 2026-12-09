"""PT×EN do Livro de Regras: pareia seções pela ordem dos títulos (#) e compara os números
linha a linha quando a seção tem o mesmo nº de linhas não vazias; senão, compara a seção inteira."""
import sys, re
sys.argv = ['x', 'fontes/rb_pt.md', 'fontes/rb_en.md']
exec(open('scripts/linediff.py', encoding='utf-8').read().split('P = open')[0])
def secs(p):
    S = []; cur = []
    for i, l in enumerate(open(p, encoding='utf-8').read().split('\n'), 1):
        if l.startswith('#'):
            S.append(cur); cur = []
        if l.strip(): cur.append((i, l))
    S.append(cur); return S
P, E = secs('fontes/rb_pt.md'), secs('fontes/rb_en.md')
print(len(P), len(E), file=sys.stderr)
n = 0
for a, b in zip(P, E):
    if len(a) == len(b):
        for (i, p), (j, e) in zip(a, b):
            x, y = nums(p, 'pt'), nums(e, 'en')
            if x != y and ((x - y) or (y - x)):
                n += 1; print(f'PT{i}/EN{j}: PT+{dict(x-y)} EN+{dict(y-x)} | {p[:110]}')
    else:
        x = sum((nums(p, 'pt') for _, p in a), Counter()); y = sum((nums(e, 'en') for _, e in b), Counter())
        if (x - y) or (y - x):
            n += 1; print(f'SEÇÃO PT{a[0][0] if a else "?"}/EN{b[0][0] if b else "?"} ({len(a)}×{len(b)} linhas): PT+{dict(x-y)} EN+{dict(y-x)} | {a[0][1][:80] if a else ""}')
print(n, 'divergências', file=sys.stderr)
