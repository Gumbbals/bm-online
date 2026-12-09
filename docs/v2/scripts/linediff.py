"""PT×EN linha a linha para livros alinhados (mesmo número de linhas): compara os números
de cada linha (dígitos e numerais por extenso até 20). Uso: linediff.py pt.md en.md [deslocamento]"""
import sys, re, unicodedata
from collections import Counter
PTW = 'zero um uma dois duas tres quatro cinco seis sete oito nove dez onze doze treze catorze quinze dezesseis dezessete dezoito dezenove vinte'.split()
PTV = [0,1,1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
ENW = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()
def strip(s):
    s = unicodedata.normalize('NFD', s.lower()); return ''.join(c for c in s if unicodedata.category(c) != 'Mn')
def nums(s, lang):
    s = strip(s.replace('\\', ''))
    if lang == 'pt':
        s = re.sub(r'(\d)\.(\d{3})', r'\1\2', s); s = re.sub(r'(\d),(\d)', r'\1.\2', s)
        s = re.sub(r'\b(duas|dois) vezes\b', ' x2 ', s); s = re.sub(r'\b(tres) vezes\b', ' x3 ', s)
        s = re.sub(r'\b(ambos|ambas|as duas|os dois|nas duas|nos dois|das duas|dos dois|pelas duas|pelos dois)\b', ' ', s)
        s = re.sub(r'\bdobro\b', ' x2 ', s); s = re.sub(r'\btriplo\b', ' x3 ', s); s = re.sub(r'\bmetade\b', ' half ', s)
    else:
        s = re.sub(r'(\d),(\d{3})', r'\1\2', s); s = re.sub(r'(\d+)s\b', r'\1', s)
        s = re.sub(r'\btwice\b', ' x2 ', s); s = re.sub(r'\b(thrice|three times)\b', ' x3 ', s); s = re.sub(r'\btwo times\b', ' x2 ', s)
        s = re.sub(r'\b(both|the two)\b', ' ', s)
        s = re.sub(r'\bdouble[sd]?\b', ' x2 ', s); s = re.sub(r'\btriple[sd]?\b', ' x3 ', s); s = re.sub(r'\bhalf\b', ' half ', s)
    out = re.findall(r'(?<![\w.])\d+(?:\.\d+)?(?![\w])', s) + re.findall(r'\bx[23]\b|\bhalf\b', s)
    words = re.findall(r'[a-z]+', s)
    if lang == 'pt':
        out += [str(PTV[PTW.index(w)]) for w in words if w in PTW and w not in ('um', 'uma')]
    else:
        out += [str(ENW.index(w)) for w in words if w in ENW and w != 'one']
    return Counter(out)
P = open(sys.argv[1], encoding='utf-8').read().split('\n')
E = open(sys.argv[2], encoding='utf-8').read().split('\n')
off = int(sys.argv[3]) if len(sys.argv) > 3 else 0
n = 0
for i, p in enumerate(P):
    j = i + off
    if j >= len(E): break
    a, b = nums(p, 'pt'), nums(E[j], 'en')
    if a != b:
        d1, d2 = a - b, b - a
        if not d1 and not d2: continue
        n += 1
        print(f"{i+1}: PT+{dict(d1)} EN+{dict(d2)} | {p[:110]}")
print(n, 'linhas com números diferentes', file=sys.stderr)
