"""Confere se as citações entre aspas simples da 'evidencia' existem na fonte.
Uso: checkquote.py arquivo.jsonl   (usa o campo livro/idioma para achar a fonte)"""
import sys, json, re, os, unicodedata
D = os.path.join(os.path.dirname(__file__), '..', 'fontes')
SRC = {'RB': ['rb_pt.md', 'rb_en.md'], 'V1': ['v1pt.md', 'v1en.md'], 'V2': ['v2pt.md', 'v2en.md'],
       'V3': ['v3pt.md', 'v3en.md'], 'V4': ['v4pt.md', 'v4en.md']}
def norm(s):
    s = s.replace('**', '').replace('\\', '').replace('&#10;', ' ')
    s = unicodedata.normalize('NFC', s).lower()
    s = re.sub('[\u2018\u2019\u201c\u201d"\'|*]', ' ', s)
    s = s.replace('\u2212', '-')
    return re.sub(r'\s+', ' ', s)
cache = {}
def text(f):
    if f not in cache: cache[f] = norm(open(os.path.join(D, f), encoding='utf-8').read())
    return cache[f]
alltxt = None
bad = 0; n = 0
for line in open(sys.argv[1], encoding='utf-8'):
    it = json.loads(line); n += 1
    quotes = re.findall(r"'([^']{12,})'", it['evidencia'])
    files = SRC.get(it['livro'], sum(SRC.values(), []))
    for q in quotes:
        qq = norm(q).strip(' .…')
        parts = [p.strip() for p in re.split(r'\.\.\.|…', qq) if len(p.strip()) > 8]
        ok = any(all(p in text(f) for p in parts) for f in sum(SRC.values(), []))
        if not ok:
            W = os.path.join(os.path.dirname(__file__), '..', 'wiki')
            for wf in os.listdir(W):
                if wf.endswith('.md'):
                    k = 'wiki/'+wf
                    if k not in cache: cache[k] = norm(open(os.path.join(W, wf), encoding='utf-8').read())
                    if all(p in cache[k] for p in parts): ok = True; break
        if not ok:
            bad += 1; print(f"{it.get('id','?')}: NÃO ACHADA: {q[:90]}")
print(f"{n} itens, {bad} citações não achadas")
