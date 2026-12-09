"""Condensa um .md exportado dos Docs para leitura: tira negrito, escapes, linhas vazias e
separadores de tabela. Uso: cond.py arquivo.md ini fim  (linhas 1-based, inclusive)."""
import sys, re
def clean(s):
    s = s.replace('**', '').replace('\\', '').replace('&#10;', ' / ')
    s = re.sub(r'\s*\|\s*', ' | ', s).strip()
    s = re.sub(r'^\|\s*(\|\s*)*$', '', s)
    if re.fullmatch(r'[\|\s:\-]*', s): return ''
    return re.sub(r'\s+', ' ', s)
if __name__ == '__main__':
    f, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        if i < a: continue
        if i > b: break
        c = clean(l)
        if c: print(f"{i}: {c}")
