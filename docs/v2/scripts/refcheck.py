"""Confere remissões '(Cap. N)' do Livro de Regras PT: a expressão antes da remissão
precisa casar com um título do capítulo N. Uso: refcheck.py fontes/rb_pt.md"""
import sys, re, unicodedata
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
def n(s):
    s = unicodedata.normalize('NFD', s.replace('**','').lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9 ]', ' ', s)
chap = {}; cur = 0
for i, l in enumerate(L, 1):
    m = re.match(r'#\s+\**CAP[IÍ]TULO (\d+)', l.replace('**',''))
    if m: cur = int(m.group(1))
    if l.startswith('#') and cur:
        chap.setdefault(cur, []).append(n(l.strip('# ')))
STOP = set('a o as os de da do das dos e em na no nas nos por pela pelo conforme ver segue seguem regra regras secao tabela pela pelas com para que'.split())
out = []
for i, l in enumerate(L, 1):
    for m in re.finditer(r'([^()]{0,80})\(Cap\. (\d+)(?:,[^)]*)?\)', l.replace('**','')):
        before, c = m.group(1), int(m.group(2))
        if c not in chap: out.append((i, c, before.strip()[-60:], 'capítulo inexistente')); continue
        words = [w for w in n(before).split() if w not in STOP][-4:]
        heads = ' | '.join(chap[c])
        ok = False
        for k in range(len(words), 0, -1):
            frag = ' '.join(words[-k:])
            if len(frag) >= 5 and frag in heads: ok = True; break
        if not ok: out.append((i, c, before.strip()[-60:], ''))
for o in out: print(f"{o[0]}: Cap.{o[1]} «{o[2]}» {o[3]}")
print(len(out), 'suspeitas')
