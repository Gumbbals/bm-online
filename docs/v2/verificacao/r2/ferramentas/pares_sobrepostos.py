"""Lista os pares de itens (sugestões aceitas e erratas) que citam como 'frase atual' a mesma linha dos manuscritos.
Lê o mapa de sobrepoe.py. Uso: python3 pares_sobrepostos.py sobrepoe.json > sobreposicoes.tsv"""
import json, sys, os
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
mapa = json.load(open(sys.argv[1]))
L = {json.loads(l)['id']: json.loads(l) for l in open(os.path.join(RAIZ, 'livros-1000.jsonl'), encoding='utf-8')}
inv = {}
for k, v in mapa.items():
    for x in v: inv.setdefault(x, set()).add(k)
pares = {}
for linha, ks in inv.items():
    ks = sorted(ks)
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            pares.setdefault((ks[i], ks[j]), []).append(linha)
print('item_1\titem_2\tligados\tlinhas em comum')
for (a, b), ls in sorted(pares.items()):
    lig = (b in (L.get(a, {}).get('liga') or [])) or (a in (L.get(b, {}).get('liga') or []))
    print(f"{a}\t{b}\t{'sim' if lig else 'não'}\t{', '.join(sorted(ls))}")
