"""Extrai as citacoes entre aspas simples da evidencia e confere nos manuscritos do livro."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from q import find, ALL
MAP = {'RB': ['rb_pt','rb_en'], 'V1': ['v1pt','v1en'], 'V2': ['v2pt','v2en'], 'V3': ['v3pt','v3en'], 'V4': ['v4pt','v4en'], 'X': ALL}
def quotes(s):
    # aspas simples nao precedidas de letra (evita apostrofos)
    out = re.findall(r"(?<![A-Za-zÀ-ÿ])'(.+?)'(?![A-Za-zÀ-ÿ])", s)
    return [q for q in out if len(q) > 3]
rows = [json.loads(l) for l in open(sys.argv[1])]
sel = sys.argv[2].split(',') if len(sys.argv) > 2 else None
for r in rows:
    if sel and r['id'] not in sel: continue
    fs = MAP[r['livro']]
    res = []
    for qt in quotes(r['evidencia']):
        hits = find(','.join(fs), qt)
        if not hits: hits2 = find('all', qt)
        else: hits2 = []
        tag = 'OK ' + ','.join(sorted({f'{h[0]}:{h[1]}' for h in hits})[:4]) if hits else ('OUTRO ' + ','.join(sorted({f'{h[0]}:{h[1]}' for h in hits2})[:3]) if hits2 else 'NAO')
        res.append((tag, qt[:90]))
    print(r['id'], '|', len(res), 'citações')
    for t, qt in res: print('   ', t[:80], '<-', qt)
