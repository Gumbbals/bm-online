"""Mapa de linhas tocadas por cada item (frases atuais citadas na sugestao/correcao) e sobreposições entre itens.
Uso: python3 sobrepoe.py  -> grava sobrepoe.json no scratch indicado por SAIDA (ou cwd)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q import find, ALL
from confere_sug import quotes_with_role, split_lang
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
PT = [f for f in ALL if f.endswith('pt')]; EN = [f for f in ALL if f.endswith('en')]
def toca(txt):
    out = set()
    txt = re.sub(r'"([^"]{26,}?)"', lambda m: '“' + m.group(1) + '”', txt)  # erratas usam aspas retas
    pt, en = split_lang(txt)
    for lado, t, arqs in (('PT', pt, PT), ('EN', en, EN)):
        for role, qt, pos in quotes_with_role(t):
            if role in ('atual', '?') and len(qt) > 25:
                for h in find(','.join(arqs), qt):
                    out.add(f'{h[0]}:{h[1]}')
    return out
itens = [json.loads(l) for l in open(os.path.join(RAIZ, 'livros-1000.jsonl'), encoding='utf-8')]
errs = [json.loads(l) for l in open(os.path.join(RAIZ, 'erratas.jsonl'), encoding='utf-8')]
mapa = {}
for r in itens:
    if r.get('decisao') == 'recusada': continue
    mapa[r['id']] = sorted(toca(r.get('sugestao', '') or ''))
for e in errs:
    if e.get('decisao') not in ('entra', 'entra com ajuste', 'parcial', 'entra parcial') and not str(e.get('decisao','')).startswith('entra'):
        pass
    mapa[e['id']] = sorted(toca(e.get('correcao', '') or ''))
saida = sys.argv[1] if len(sys.argv) > 1 else 'sobrepoe.json'
json.dump(mapa, open(saida, 'w'), ensure_ascii=False)
inv = {}
for k, v in mapa.items():
    for x in v: inv.setdefault(x, []).append(k)
print('itens', len(mapa), 'linhas tocadas', len(inv), 'linhas com >1 item', sum(1 for v in inv.values() if len(v) > 1))
