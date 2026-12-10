"""Rodada 3: confere se cada frase atual citada logo depois de uma marca de linha está mesmo nessa linha (±1).
Marcas aceitas: [arq:N], arq:N, [arq:N–M], l.N / l. N / linha N / line N (arquivo inferido do livro do item e do lado PT/EN).
Uso: python3 linhacit.py ARQ.jsonl [IDs]"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q import find, ALL
from audita import split_lang
MARCA = re.compile(r'(?:\[?((?:rb_pt|rb_en|v[1-4](?:pt|en))):|\b(?:l\.|linha|line|ll\.|linhas|lines)\s*)(\d+)(?:\s*(?:[–-]|e|and|,)\s*(\d+))?\]?([^“]{0,140}?)“(.+?)”', re.S | re.I)
VERB = re.compile(r'trocar|apagar|replace|delete|depois de|after|antes de|before|substituir|remover|remove|cortar|na frase|in the sentence|célula|cell|onde se lê|where it reads', re.I)
def arq(livro, lado):
    b = {'RB': 'rb_', 'V1': 'v1', 'V2': 'v2', 'V3': 'v3', 'V4': 'v4'}.get(livro)
    return (b + ('pt' if lado == 'PT' else 'en')) if b else None
def checa(r):
    s = r.get('sugestao') or r.get('correcao') or ''
    s = re.sub(r'"([^"]{20,}?)"', lambda m: '“' + m.group(1) + '”', s)
    pt, en = split_lang(s)
    out = []; n = 0
    for lado, t in (('PT', pt), ('EN', en)):
        for m in MARCA.finditer(t):
            f = m.group(1) or arq(r.get('livro'), lado)
            a = int(m.group(2)); b = int(m.group(3) or a)
            if b < a or b - a > 400: b = a
            meio, q = m.group(4), m.group(5)
            if not VERB.search(meio) or len(q) < 8 or not f: continue
            n += 1
            hits = find(f, q)
            if not hits:
                alt = find('all', q)
                out.append(f'  AUSENTE {lado} [{f}:{a}] “{q[:110]}”' + (f'  (existe em {alt[0][0]}:{alt[0][1]})' if alt else ''))
            elif not any(a - 1 <= h[1] <= b + 1 for h in hits):
                out.append(f'  LINHA ERRADA {lado} [{f}:{a}{"-"+str(b) if b!=a else ""}] “{q[:90]}” está em ' + ', '.join(f'{h[0]}:{h[1]}' for h in hits[:4]))
    return n, out
if __name__ == '__main__':
    rows = [json.loads(l) for l in open(sys.argv[1], encoding='utf-8')]
    sel = sys.argv[2].split(',') if len(sys.argv) > 2 else None
    for r in rows:
        if sel and r['id'] not in sel: continue
        n, out = checa(r)
        print(f"### {r['id']} citações com linha: {n}")
        for l in out: print(l)
