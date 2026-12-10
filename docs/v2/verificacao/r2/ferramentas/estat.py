"""Médias, mínimos e itens abaixo de 95 por critério (TSV no formato da rodada 1), com comparação opcional.
Uso: python3 estat.py NOTAS.tsv [NOTAS_R1.tsv] [ids_reescritos.txt]"""
import sys, csv
def ler(arq):
    rows = list(csv.reader(open(arq, encoding='utf-8'), delimiter='\t'))[1:]
    return {r[0]: [int(x) for x in r[1:6]] for r in rows}
def resumo(d, rotulo):
    print(f'## {rotulo} ({len(d)} itens)')
    for i, c in enumerate('abcde'):
        vals = [v[i] for v in d.values()]
        mn = min(vals); quem = [k for k, v in d.items() if v[i] == mn]
        abaixo = sorted(k for k, v in d.items() if v[i] < 95)
        print(f'({c}) média {sum(vals)/len(vals):.1f} | mínimo {mn} ({", ".join(quem[:6])}) | < 95: {len(abaixo)}')
    alg = sorted(k for k, v in d.items() if min(v) < 95)
    print(f'itens com algum critério < 95: {len(alg)}; passam em tudo: {len(d)-len(alg)}')
    return alg
if __name__ == '__main__':
    d = ler(sys.argv[1]); alg = resumo(d, sys.argv[1])
    print('abaixo:', ' '.join(alg))
    if len(sys.argv) > 2:
        r1 = ler(sys.argv[2]); comuns = [k for k in d if k in r1]
        if comuns:
            print('\n## mesmos itens na rodada 1 x rodada 2')
            for k in comuns: print(k, 'R1', r1[k], 'R2', d[k])
    if len(sys.argv) > 3:
        re_ = set(open(sys.argv[3]).read().split())
        for nome, sub in (('reescritos', {k: v for k, v in d.items() if k in re_}), ('não reescritos', {k: v for k, v in d.items() if k not in re_})):
            if sub: resumo(sub, nome)
