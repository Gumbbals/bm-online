"""Acrescenta itens a livros-1000.jsonl. Lê JSON (lista ou um por linha) do stdin.
Atribui id por livro se ausente, valida campos e imprime contagens."""
import sys, json, os, collections
P = os.path.join(os.path.dirname(__file__), '..', 'livros-1000.jsonl')
REQ = ["livro","local","idioma","cat","grav","problema","evidencia","sugestao","porque","conf","impacto","site","liga","decisao","motivo_decisao"]
CATS = set("CON XLV PTEN MAT LAC AMB EQU CAN FID TER REF PRO EFE MES EST VIS".split())
def load():
    return [json.loads(l) for l in open(P, encoding='utf-8')] if os.path.exists(P) else []
def stats(items):
    by = collections.Counter(i['livro'] for i in items); cat = collections.Counter(i['cat'] for i in items)
    n = len(items)
    print(f"total {n} | " + " ".join(f"{k}:{by[k]}" for k in ["RB","V1","V2","V3","V4","X"]))
    print("cats " + " ".join(f"{k}:{v}({100*v/max(n,1):.0f}%)" for k, v in cat.most_common()))
    print("MES+EST", cat['MES'] + cat['EST'], f"({100*(cat['MES']+cat['EST'])/max(n,1):.0f}%)")
if __name__ == '__main__':
    items = load()
    if len(sys.argv) > 1 and sys.argv[1] == 'stats':
        stats(items); sys.exit()
    raw = sys.stdin.read().strip()
    new = json.loads(raw) if raw.startswith('[') else [json.loads(l) for l in raw.splitlines() if l.strip()]
    nxt = collections.Counter()
    for i in items:
        b, n = i['id'].split('-'); nxt[b] = max(nxt[b], int(n))
    out = []
    for it in new:
        it.setdefault('liga', []); it.setdefault('site', 'nenhum'); it.setdefault('conf', 'A')
        it.setdefault('decisao', 'aceita')
        miss = [k for k in REQ if k not in it]
        if miss: sys.exit(f"faltam {miss} em {it.get('problema','?')[:60]}")
        if it['cat'] not in CATS: sys.exit(f"cat inválida {it['cat']}")
        if it['grav'] not in ('crítica','alta','média','baixa'): sys.exit('grav inválida')
        if len(it['evidencia'].split()) > (130 if it['cat'] in ('MAT','EQU') else 120): sys.exit(f"evidência longa: {it['problema'][:50]}")
        if 'id' not in it:
            nxt[it['livro']] += 1; it['id'] = f"{it['livro']}-{nxt[it['livro']]:04d}"
        out.append(it)
    with open(P, 'a', encoding='utf-8') as fh:
        for it in out: fh.write(json.dumps({'id': it['id'], **{k: it[k] for k in REQ}}, ensure_ascii=False) + '\n')
    print("+", len(out), "→", out[0]['id'], "…", out[-1]['id'])
    stats(load())
