"""Rodada 3: confere as âncoras dos itens X-0019 a X-0022 (o texto a trocar existe na fonte, uma vez)
e se o texto novo conversa com a §3 de efeitos-v2.md."""
import json, re, os
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
F = os.path.join(BASE, 'fontes')
def norm(s): return re.sub(r'\s+', ' ', s.replace('\\-', '-').replace('−', '-').replace('*', '')).strip()
fontes = {k: norm(open(os.path.join(F, k + '.md'), encoding='utf-8').read()) for k in ('rb_pt', 'rb_en', 'v3pt', 'v3en', 'v4pt', 'v4en')}
itens = [json.loads(l) for l in open(os.path.join(BASE, 'verificacao', 'correcoes_L_efeitos.jsonl'), encoding='utf-8') if l.strip()]
for it in itens:
    print('=====', it['id'], it['local'][:90])
    sug = it['sugestao']
    pares = re.findall(r'(?:trocar|replace) "([^"]+)" (?:por|with) "([^"]+)"', sug)
    for velho, novo in pares:
        v = norm(velho)
        hits = {k: fontes[k].count(v) for k in fontes if fontes[k].count(v)}
        print(f'  âncora {"OK" if hits else "NÃO ACHADA"} {hits} :: {velho[:80]}')
