"""Mostra linhas cruas de um manuscrito. Uso: python3 linha.py v1pt 455[,478] [ctx] [maxchars]"""
import sys, os
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'fontes')
f = sys.argv[1]; ns = [int(x) for x in sys.argv[2].split(',')]
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 0
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 3000
L = open(os.path.join(BASE, f + '.md'), encoding='utf-8').read().split('\n')
for n in ns:
    for k in range(max(1, n - ctx), min(len(L), n + ctx) + 1):
        if L[k-1].strip():
            print(f'{f}:{k}: {L[k-1][:mx]}')
    print('---')
