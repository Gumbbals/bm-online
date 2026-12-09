"""PT×EN do Volume III: pareia as fichas pelo código (### **0-01 · …) e compara os números
linha a linha dentro de cada ficha (usa nums() do linediff). Uso: v3pair.py"""
import re, sys
sys.argv = ['x', 'fontes/v3pt.md', 'fontes/v3en.md']
src = open('scripts/linediff.py', encoding='utf-8').read().split('P = open')[0]
exec(src)
def blocks(path, lang):
    L = open(path, encoding='utf-8').read().split('\n'); B = {}; cur = None
    for i, l in enumerate(L):
        m = re.match(r'#{3,4} \*\*(?:[0-9]-[0-9]{2,3}[a-z]? · )?(.+?)\*\*\s*$', l)
        if m:
            nxt = next((x for x in L[i+1:i+4] if x.strip()), '')
            it = re.match(r'\*([^*]+)\* · ', nxt)
            if it:
                key = m.group(1).strip() if lang == 'pt' else it.group(1).strip()
                cur = key; B[cur] = []
            else: cur = None
        elif l.startswith('# ') or l.startswith('## '): cur = None
        if cur: B[cur].append((i + 1, l))
    return B
P, E = blocks('fontes/v3pt.md', 'pt'), blocks('fontes/v3en.md', 'en')
print(len(P), len(E), 'fichas; só PT:', sorted(set(P) - set(E)), 'só EN:', sorted(set(E) - set(P)), file=sys.stderr)
n = 0
for k in P:
    if k not in E: continue
    a, b = P[k], E[k]
    if len(a) != len(b): print(f'{k}: nº de linhas difere PT {len(a)} EN {len(b)}')
    for (i, p), (j, e) in zip(a[2:], b[2:]):
        x, y = nums(p, 'pt'), nums(e, 'en')
        d1, d2 = x - y, y - x
        if d1 or d2:
            n += 1; print(f'{k} PT{i}/EN{j}: PT+{dict(d1)} EN+{dict(d2)} | {p[:120]}')
print(n, 'linhas', file=sys.stderr)
