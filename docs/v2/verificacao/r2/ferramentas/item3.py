"""Mostra um item da rodada 3 com a nota da r2, a versão anterior (r2) e a auditoria automática.
Uso: python3 item3.py ID[,ID] [maxchars_sugestao]"""
import json, sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audita import audita
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
L = {json.loads(l)['id']: json.loads(l) for l in open(os.path.join(RAIZ, 'livros-1000.jsonl'), encoding='utf-8')}
A2 = {json.loads(l)['id']: json.loads(l) for l in open(os.path.join(RAIZ, 'verificacao/amostra_r2.jsonl'), encoding='utf-8')}
n2 = {r[0]: r for r in csv.reader(open(os.path.join(RAIZ, 'verificacao/r2/notas_sugestoes_r2.tsv'), encoding='utf-8'), delimiter='\t')}
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
for rid in sys.argv[1].split(','):
    r = L[rid]
    print(f"=== {rid} | {r['livro']} | {r['cat']} | {r['grav']} | {r['idioma']} | {r['decisao']} | liga {r.get('liga')}")
    for k in ('local', 'problema', 'evidencia', 'porque', 'motivo_decisao'):
        print(f'[{k}] {r.get(k)}')
    print(f"[sugestao {len(r['sugestao'])}] {r['sugestao'][:mx]}")
    if rid in n2:
        print('[R2]', ' '.join(n2[rid][1:6]), '|', n2[rid][6][:600], '|| PROP:', n2[rid][7][:300])
    cab, ls = audita(r)
    print('[AUTO]', cab); [print(l) for l in ls]
    print()
