"""Conta '[SEM ARTE]' por página no PDF 1.2 PT do Volume III e atribui cada página ao capítulo pelo
último título 'CAPÍTULO n' visto (texto da página). Uso: python3 pdf_semarte.py pdf12/V3_PT.pdf"""
import sys, re, pymupdf
doc = pymupdf.open(sys.argv[1])
cap = None; por = {}; tot = 0; paginas = []
for i, p in enumerate(doc, 1):
    t = p.get_text()
    m = re.findall(r'CAP[ÍI]TULO\s+(\d+)', t, flags=re.I)
    if m: cap = m[-1]
    n = t.count('[SEM ARTE]')
    if n:
        tot += n; paginas.append(i)
        por[cap] = por.get(cap, 0) + n
print('total', tot, 'paginas', len(paginas), 'primeiras', paginas[:10])
print('por capitulo (ultimo titulo visto):', por)
