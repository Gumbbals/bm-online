"""Pareia seções PT×EN (por ordem de cabeçalho) e aponta números diferentes.
Uso: ptendiff.py pt.md en.md > saida.txt"""
import sys, re, collections
PTW = {'dois':2,'duas':2,'três':3,'quatro':4,'cinco':5,'seis':6,'sete':7,'oito':8,'nove':9,'dez':10,'onze':11,'doze':12,'vinte':20,'trinta':30,'metade':0.5,'dobro':'x2','triplo':'x3'}
ENW = {'two':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9,'ten':10,'eleven':11,'twelve':12,'twenty':20,'thirty':30,'half':0.5,'double':'x2','twice':'x2','triple':'x3'}
def secs(path):
    S = []; cur = [0, '', []]
    for i, l in enumerate(open(path, encoding='utf-8'), 1):
        if l.startswith('#'):
            S.append(cur); cur = [i, l.strip('# \n').replace('**',''), []]
        else:
            cur[2].append((i, l))
    S.append(cur); return S
def nums(lines, W):
    c = collections.Counter(); where = collections.defaultdict(list)
    for i, l in lines:
        t = l.replace('**', '').lower()
        t = re.sub(r'\b\d+(st|nd|rd|th|º|ª)\b', ' ', t)  # ordinais
        for m in re.finditer(r'[+−\-]?\d+(?:[.,]\d+)?%?|[a-zà-ú]+', t):
            w = m.group(0)
            v = None
            if w[0].isdigit() or w[0] in '+−-':
                v = w.replace('−','-').replace(',','.')
                if v.startswith('+'): v = v[1:]
            elif w in W: v = str(W[w])
            if v is not None:
                c[v] += 1; where[v].append(i)
    return c, where
if __name__ == '__main__':
    P, E = secs(sys.argv[1]), secs(sys.argv[2])
    off = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    E = E[:1] + E[1+off:]
    print(f"secoes PT {len(P)} EN {len(E)}")
    for (pi, ph, pl), (ei, eh, el) in zip(P, E):
        cp, wp = nums(pl, PTW); ce, we = nums(el, ENW)
        dp = cp - ce; de = ce - cp
        # ignora diferenças só de '1' (artigos/"um") e de anos/páginas comuns
        dp = {k: v for k, v in dp.items() if k not in ('1',)}
        de = {k: v for k, v in de.items() if k not in ('1',)}
        if dp or de:
            print(f"\n## PT {pi} «{ph[:50]}» / EN {ei} «{eh[:50]}»")
            if dp: print("  só PT:", ", ".join(f"{k}×{v}@{wp[k][:3]}" for k, v in dp.items()))
            if de: print("  só EN:", ", ".join(f"{k}×{v}@{we[k][:3]}" for k, v in de.items()))
