"""Mostra um item da amostra r2 (ou errata) com a checagem automática, a nota da rodada 1 e as sobreposições.
Uso: python3 item.py ID[,ID...] [--curto]"""
import json, sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from confere_sug import checa
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
S = os.environ.get('SCR', '/tmp/claude-0/-home-claude/9f5c37ca-7efc-5956-9cff-968465eeb0a2/scratchpad/r2')
L = {json.loads(l)['id']: json.loads(l) for l in open(os.path.join(RAIZ, 'livros-1000.jsonl'), encoding='utf-8')}
E = {json.loads(l)['id']: json.loads(l) for l in open(os.path.join(RAIZ, 'erratas.jsonl'), encoding='utf-8')}
A = {json.loads(l)['id']: json.loads(l) for l in open(os.path.join(RAIZ, 'verificacao/antes_correcoes/livros-1000.jsonl'), encoding='utf-8')}
AE = {json.loads(l)['id']: json.loads(l) for l in open(os.path.join(RAIZ, 'verificacao/antes_correcoes/erratas.jsonl'), encoding='utf-8')}
n1 = {r[0]: r for r in csv.reader(open(os.path.join(RAIZ, 'verificacao/notas_sugestoes.tsv'), encoding='utf-8'), delimiter='\t')}
n1.update({r[0]: r for r in csv.reader(open(os.path.join(RAIZ, 'verificacao/notas_erratas.tsv'), encoding='utf-8'), delimiter='\t')})
try:
    mapa = json.load(open(os.path.join(S, 'sobrepoe.json')))
except Exception:
    mapa = {}
inv = {}
for k, v in mapa.items():
    for x in v: inv.setdefault(x, []).append(k)
for rid in sys.argv[1].split(','):
    if rid in L:
        r = L[rid]
        print(f"=== {rid} | {r['livro']} | {r['cat']} | {r['grav']} | {r['idioma']} | {r['decisao']} | conf {r.get('conf')} | liga {r.get('liga')} | site {r.get('site')}")
        for k in ('local', 'problema', 'evidencia', 'sugestao', 'porque', 'impacto', 'motivo_decisao'):
            print(f'[{k}] {r.get(k)}')
        if rid in A and A[rid]['sugestao'] != r['sugestao']:
            print('[ANTES]', A[rid]['sugestao'][:600])
        print('\n'.join(checa(r)[1:]))
    elif rid in E:
        r = E[rid]
        print(f"=== {rid} | {r['livro']} | decisao {r['decisao']} | autor {r['autor']}")
        for k in ('local', 'relato', 'verificacao', 'correcao'):
            print(f'[{k}] {r.get(k)}')
        if rid in AE and AE[rid]['correcao'] != r['correcao']:
            print('[ANTES]', AE[rid]['correcao'][:500])
    if rid in n1:
        print('[R1]', ' '.join(n1[rid][1:6]), '|', n1[rid][6][:700], '|| PROPOSTA:', n1[rid][7][:400])
    outros = {}
    for x in mapa.get(rid, []):
        for k in inv.get(x, []):
            if k != rid: outros.setdefault(k, []).append(x)
    if outros:
        print('[SOBREPOE]', '; '.join(f"{k} ({', '.join(v[:3])})" for k, v in outros.items()))
    print()
