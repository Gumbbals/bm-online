"""Rodada 3: confere se os textos das erratas E09 e E19 (versão de correcoes_erratas_r3.jsonl) e E10 e E17
(erratas.jsonl) que reescrevem o Cap. 5 estão no efeitos-v2.md, frase por frase (PT e EN)."""
import json, re, os
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
doc = open(os.path.join(BASE, 'efeitos-v2.md'), encoding='utf-8').read()
def norm(s):
    return re.sub(r'\s+', ' ', s.replace('**', '')).strip()
D = norm(doc)
def load(path):
    out = {}
    for l in open(os.path.join(BASE, path), encoding='utf-8'):
        l = l.strip()
        if l:
            d = json.loads(l); out[d['id']] = d
    return out
er = load('erratas.jsonl'); r3 = load('verificacao/correcoes_erratas_r3.jsonl')
fontes = {'E09': r3['E09'], 'E19': r3['E19'], 'E10': er['E10'], 'E17': er['E17']}
for eid, d in fontes.items():
    c = d['correcao']
    quotes = re.findall(r'"([^"]{40,})"', c)
    print(f'===== {eid} ({len(quotes)} citações longas)')
    for q in quotes:
        # só as frases que pertencem ao Cap. 5 (as que trocam texto de outros capítulos ficam de fora)
        frases = [f.strip() for f in re.split(r'(?<=[.:;])\s+', norm(q)) if len(f.strip()) > 25]
        falta = [f for f in frases if norm(f) not in D]
        tag = 'OK' if not falta else f'FALTAM {len(falta)}/{len(frases)}'
        print(f'  [{tag}] {q[:90]}...')
        for f in falta[:6]:
            print('       -', f[:200])
