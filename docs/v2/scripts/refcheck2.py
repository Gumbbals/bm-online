"""Segunda passada das remissões '(Cap. N)': para cada uma, procura o trecho final da
expressão (2 a 4 palavras) nos títulos e no corpo de todos os capítulos. Só acusa quando o
trecho NÃO aparece no capítulo citado e aparece num título de outro capítulo.
Uso: refcheck2.py fontes/rb_pt.md"""
import sys, re, unicodedata
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
def n(s):
    s = unicodedata.normalize('NFD', s.replace('**','').replace('\\','').lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', s)).strip()
head, body = {}, {}; cur = 0
for i, l in enumerate(L, 1):
    m = re.match(r'#+\s+\**(?:CAP[IÍ]TULO|CHAPTER) (\d+)', l.replace('**','').replace('\\',''))
    if m: cur = int(m.group(1))
    if not cur: continue
    (head if l.startswith('#') else body).setdefault(cur, []).append(n(l.strip('# ')))
H = {c: ' | '.join(v) for c, v in head.items()}
B = {c: ' '.join(v) for c, v in body.items()}
STOP = set('a o as os de da do das dos e em na no nas nos por pela pelo conforme ver segue seguem regra regras secao tabela pelas com para que the of in and see rule rules section table per under'.split())
pat = re.compile(r'([^()]{0,90})\((?:Cap\.|Ch\.|Chapter) (\d+)(?:,[^)]*)?\)')
for i, l in enumerate(L, 1):
    for m in pat.finditer(l.replace('**','')):
        before, c = m.group(1), int(m.group(2))
        words = [w for w in n(before).split() if w not in STOP]
        if not words: continue
        best = None
        for k in (4, 3, 2):
            if len(words) < k: continue
            frag = ' '.join(words[-k:])
            if len(frag) < 8: continue
            if frag in H.get(c, '') or frag in B.get(c, ''): best = 'ok'; break
            others = [o for o in H if o != c and frag in H[o]]
            if others: best = (frag, others); break
        if best and best != 'ok':
            print(f"{i}: cita Cap.{c} «{before.strip()[-55:]}» → título em Cap.{best[1]} ('{best[0]}')")
