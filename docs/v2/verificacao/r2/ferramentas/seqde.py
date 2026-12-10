"""Diz em que Caminho e Sequência fica uma linha dos Volumes. Uso: python3 seqde.py v2pt 1049,1371,..."""
import sys, os, re
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'fontes')
f, ns = sys.argv[1], [int(x) for x in sys.argv[2].split(',')]
L = open(os.path.join(BASE, f + '.md'), encoding='utf-8').read().split('\n')
for n in ns:
    cam = seq = '?'
    for i in range(n - 1, -1, -1):
        l = L[i].replace('*', '').replace('\\', '')
        if seq == '?':
            m = re.match(r'#+\s*(SEQU[ÊE]NCIA|SEQUENCE)\s+(\d+)[^\n]*', l, re.I)
            if m: seq = l.strip('# ').strip()[:60]
        m2 = re.match(r'#+\s*(CAP[IÍ]TULO|CHAPTER|CAMINHO|PATHWAY)[^\n]*', l, re.I)
        if m2 and ('CAMINHO' in l.upper() or 'PATHWAY' in l.upper()):
            cam = l.strip('# ').strip()[:60]; break
    print(f'{f}:{n}: {cam} | {seq}')
