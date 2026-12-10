"""Rodada 3: confere se cada frase de regra das amostras (motor/amostras.py, pp. 88–89) está na §3 PT de efeitos-v2.md."""
import re, os, ast
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
doc = open(os.path.join(BASE, 'efeitos-v2.md'), encoding='utf-8').read()
sec3 = doc[doc.index('## 3. Regras'):doc.index('## 3-EN.')]
def norm(s):
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', s.replace('**', '').replace(' ', ' ')).strip()
S = norm(sec3)
src = open(os.path.join(BASE, 'motor', 'amostras.py'), encoding='utf-8').read()
ini = src.index('def p_criando'); fim = src.index('def cartas_rb')
strings = [x for x in re.findall(r"'((?:[^'\\]|\\.){60,})'", src[ini:fim]) if not x.startswith('<') and 'style=' not in x]
tot = falta = 0
for s in strings:
    s = norm(s)
    for f in re.split(r'(?<=[.:;])\s+', s):
        if len(f) < 30: continue
        tot += 1
        if f not in S:
            falta += 1; print('NÃO ESTÁ NA §3:', f[:220])
print(f'\n{tot} frases conferidas; {falta} fora da §3 PT')
