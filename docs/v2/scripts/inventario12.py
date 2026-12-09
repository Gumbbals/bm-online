"""Inventário automático de defeitos visíveis dos PDFs 1.2 (GUIA 5.3 e 4.1/4.2).
Uso: python3 scripts/inventario12.py pdf12/RB_PT.pdf ... > prob/inventario12.json
Mede por página: ocupação de texto (por coluna), imagens (e DPI efetivo), títulos no pé da coluna,
versalete espaçado, marcas cruas, parágrafos-muro, títulos hifenizados, páginas vazias ou pela metade."""
import sys, re, json, pymupdf
W, H = 595, 842
SPACED = re.compile(r'\b(?:[A-ZÀ-Ý] ){2,}[A-ZÀ-Ý]\b|\bN A MESA\b|\bD O NARRADOR\b|\bPARTE [IVX] [IVX]\b')
RAW = re.compile(r'\[(?:Adaptação|Adaptation|INFORMAÇÃO INSUFICIENTE|INSUFFICIENT INFORMATION)[^\]]*\]')
def analyze(path):
    doc = pymupdf.open(path); out = []
    sizes = {}
    for p in doc:
        d = p.get_text('dict')
        for b in d['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    k = round(s['size'], 1); sizes[k] = sizes.get(k, 0) + len(s['text'])
    body = max(sizes, key=sizes.get)  # tamanho do corpo
    for i, p in enumerate(doc, 1):
        d = p.get_text('dict'); r = {'p': i}
        lines = []
        for b in d['blocks']:
            if b['type'] == 1: continue
            for l in b.get('lines', []):
                t = ''.join(s['text'] for s in l['spans']).strip()
                if not t: continue
                sz = max(s['size'] for s in l['spans']); fn = l['spans'][0]['font']
                x0, y0, x1, y1 = l['bbox']; lines.append((x0, y0, x1, y1, sz, fn, t))
        imgs = []
        for info in p.get_image_info(xrefs=True):
            bx = info['bbox']; w = bx[2]-bx[0]; h = bx[3]-bx[1]
            if w*h < 2000: continue
            dpi = min(info['width']/(w/72), info['height']/(h/72)) if w > 0 and h > 0 else 0
            imgs.append({'area': round(w*h/(W*H), 3), 'dpi': round(dpi), 'px': [info['width'], info['height']]})
        r['imgs'] = imgs
        body_lines = [l for l in lines if abs(l[4]-body) < 0.6 and 40 < l[1] < H-50]
        r['n_lines'] = len(lines); r['n_body'] = len(body_lines)
        # ocupação: menor y e maior y do corpo, por coluna
        cols = {'L': [l for l in body_lines if l[0] < W/2-10], 'R': [l for l in body_lines if l[0] >= W/2-10]}
        r['fill'] = {k: round((max(l[3] for l in v)-min(l[1] for l in v))/(H-110), 2) if v else 0 for k, v in cols.items()}
        r['bottom'] = round(max((l[3] for l in lines if l[1] < H-50), default=0)/H, 2)
        # títulos (tamanho > corpo+1.5) no pé da coluna (último 18% da página) seguidos de < 3 linhas de corpo na mesma coluna
        heads = [l for l in lines if l[4] > body+1.5 and l[1] < H-50]
        orph = []
        for h in heads:
            col = 'L' if h[0] < W/2-10 else 'R'
            after = [l for l in cols[col] if l[1] > h[3]]
            if h[1] > 0.75*(H-60) and len(after) < 3: orph.append(h[6][:60])
        r['orphan_heads'] = orph
        r['hyph_heads'] = [h[6][:60] for h in heads if re.search(r'[A-Za-zÀ-ÿ]-$', h[6])]
        txt = p.get_text()
        r['spaced'] = sorted(set(m.group(0) for m in SPACED.finditer(txt)))[:6]
        r['raw'] = len(RAW.findall(txt))
        out.append(r)
    return {'file': path, 'pages': len(doc), 'body_size': body, 'pagesinfo': out}
def walls(path, limit=150):
    doc = pymupdf.open(path); res = []
    for i, p in enumerate(doc, 1):
        for b in p.get_text('blocks'):
            n = len(b[4].split())
            if n > limit: res.append((i, n, b[4][:70].replace('\n', ' ')))
    return res
if __name__ == '__main__':
    allr = []
    for f in sys.argv[1:]:
        a = analyze(f); a['walls'] = walls(f); allr.append(a)
    json.dump(allr, sys.stdout, ensure_ascii=False)
