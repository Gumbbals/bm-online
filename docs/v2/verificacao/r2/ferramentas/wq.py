"""Busca normalizada nas cópias locais da wiki (wiki/*.md). Uso: python3 wq.py "trecho" [ctx_chars]
Normaliza como q.py (tira ** e *, aspas curvas, espaços); '...' vira curinga."""
import sys, os, re, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q import norm
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'wiki')
def wfind(frag):
    frag = norm(frag)
    parts = [p.strip() for p in re.split(r'\.\.\.|…', frag) if p.strip()]
    out = []
    for f in sorted(glob.glob(os.path.join(BASE, '*.md'))):
        for i, l in enumerate(open(f, encoding='utf-8'), 1):
            n = norm(l); pos = 0; ok = True
            for p in parts:
                j = n.find(p, pos)
                if j < 0: ok = False; break
                pos = j + len(p)
            if ok: out.append((os.path.basename(f), i, n))
    return out
if __name__ == '__main__':
    res = wfind(sys.argv[1])
    if not res: print('NAO ACHADO NA WIKI LOCAL:', sys.argv[1])
    for f, i, n in res[:10]:
        k = n.find(norm(sys.argv[1]).split('...')[0].strip())
        print(f'{f}:{i}: ...{n[max(0,k-120):k+300]}...')
