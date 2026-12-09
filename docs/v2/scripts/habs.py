"""habs.py arquivo 'CAMINHO X' N: lista as habilidades (rótulos em negrito) de uma Sequência, com 160 caracteres de cada."""
import sys,re
f,cam,seq=sys.argv[1],sys.argv[2].upper(),sys.argv[3]
L=open(f,encoding='utf-8').read().split('\n'); on=False; inseq=False
for i,l in enumerate(L,1):
    if re.match(r'^# \*\*',l): on = cam in l.upper()
    if not on: continue
    m=re.match(r'^### \*\*SEQUÊNCIA (\d)',l)
    if m: inseq = (m.group(1)==seq); continue
    if inseq:
        m=re.match(r'^\s*-\s*\*\*([^*]+):\*\*\s*(.*)',l)
        if m: print(i,'|',m.group(1),'|',re.sub(r'\*\*','',m.group(2))[:int(sys.argv[4]) if len(sys.argv)>4 else 160])
