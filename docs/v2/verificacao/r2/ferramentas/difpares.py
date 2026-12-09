"""Mostra, para cada par 'trocar “A” por “B”' / 'replace “A” with “B”' de uma sugestão, só as palavras que mudam.
Serve para conferir que o PT e o EN mudam a mesma coisa e que nada além do anunciado foi mexido.
Uso: python3 difpares.py ARQ.jsonl ID"""
import json, re, sys, difflib

def pares(s):
    out = []
    for m in re.finditer(r'(trocar|replace|substituir)\s+(?:a frase\s+|the sentence\s+)?“(.+?)”\s+(por|with|by)\s+“(.+?)”', s, flags=re.S):
        out.append((m.group(2), m.group(4)))
    return out

def dif(a, b):
    wa, wb = a.split(), b.split()
    sm = difflib.SequenceMatcher(None, wa, wb)
    res = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != 'equal':
            res.append(f"[{' '.join(wa[i1:i2])}] -> [{' '.join(wb[j1:j2])}]")
    return '; '.join(res)

if __name__ == '__main__':
    rows = {json.loads(l)['id']: json.loads(l) for l in open(sys.argv[1], encoding='utf-8')}
    for rid in sys.argv[2].split(','):
        r = rows[rid]
        print('###', rid)
        for a, b in pares(r['sugestao']):
            print('  ', a[:60].replace('\n', ' '), '||', dif(a, b)[:600])
