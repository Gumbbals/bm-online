"""Confere trocas em grupo do tipo (x) “A” → “B”, linhas N, M... : A tem de estar em cada linha (±1) do arquivo do lado.
Uso: python3 grupos.py ARQ.jsonl ID arq_pt arq_en"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q import find, lines, norm
from audita import split_lang
rows = {json.loads(l)['id']: json.loads(l) for l in open(sys.argv[1], encoding='utf-8')}
s = rows[sys.argv[2]]['sugestao']
pt, en = split_lang(s)
G = re.compile(r'\(([a-z]{1,2})\)\s*“(.+?)”\s*→\s*“(.+?)”,\s*(?:linhas?|lines?)\s*([\d,\s]+)', re.S)
tot = {}
for lado, t, f in (('PT', pt, sys.argv[3]), ('EN', en, sys.argv[4])):
    n = 0; err = 0; L = lines(f)
    for m in G.finditer(t):
        a, b = m.group(2), m.group(3)
        ls = [int(x) for x in re.findall(r'\d+', m.group(4))]
        for ln in ls:
            n += 1
            ok = any(norm(a) in L[k-1] for k in (ln-1, ln, ln+1) if 0 < k <= len(L))
            if not ok:
                err += 1
                hits = find(f, a)
                print(f'{lado} ({m.group(1)}) l.{ln}: AUSENTE “{a[:70]}”; achada em {[h[1] for h in hits][:6]}')
    tot[lado] = (n, err)
print('total linhas de campo', tot)
