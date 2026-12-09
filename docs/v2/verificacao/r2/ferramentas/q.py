"""Busca de texto normalizada nos manuscritos (verificador independente; copia r2: BASE corrigido, tira * simples e nbsp).
Uso: python3 q.py ARQ[,ARQ2] "trecho" [ctx]   (ARQ = rb_pt, v1en, ... ou 'all', 'pt', 'en')
Normaliza: tira ** e \\ e &#10;, junta espaços, ignora caixa; aceita '...' / '…' como curinga."""
import sys, re, os
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'fontes')
ALL = ['rb_pt','rb_en','v1pt','v1en','v2pt','v2en','v3pt','v3en','v4pt','v4en']
def norm(s):
    s = s.replace('\\','').replace('**','').replace('*','').replace('&#10;',' ').replace('­','').replace('\u00a0',' ')
    s = s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
    return re.sub(r'\s+',' ', s).strip().lower()
_cache = {}
def lines(f):
    if f not in _cache:
        _cache[f] = [norm(l) for l in open(os.path.join(BASE, f + '.md'), encoding='utf-8')]
    return _cache[f]
def files(spec):
    if spec == 'all': return ALL
    if spec == 'pt': return [x for x in ALL if x.endswith('pt')]
    if spec == 'en': return [x for x in ALL if x.endswith('en')]
    return spec.split(',')
def find(spec, frag):
    frag = norm(frag)
    parts = [p.strip() for p in re.split(r'\.\.\.|…', frag) if p.strip()]
    out = []
    for f in files(spec):
        for i, l in enumerate(lines(f), 1):
            pos = 0; ok = True
            for p in parts:
                j = l.find(p, pos)
                if j < 0: ok = False; break
                pos = j + len(p)
            if ok: out.append((f, i, l))
    return out
if __name__ == '__main__':
    spec, frag = sys.argv[1], sys.argv[2]
    ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    res = find(spec, frag)
    if not res: print('NAO ACHADO:', frag)
    for f, i, l in res[:12]:
        if ctx:
            L = lines(f)
            for k in range(max(1, i-ctx), min(len(L), i+ctx)+1):
                if L[k-1]: print(f'{f}:{k}: {L[k-1][:600]}')
            print('---')
        else:
            print(f'{f}:{i}: {l[:500]}')
    if len(res) > 12: print(f'... +{len(res)-12}')
