"""Mostra erratas com checagem automática das frases atuais citadas em 'correcao' e a nota da rodada 1.
Uso: python3 errata.py E01[,E02...]"""
import json, sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from confere_sug import checa
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
E = {json.loads(l)['id']: json.loads(l) for l in open(os.path.join(RAIZ, 'erratas.jsonl'), encoding='utf-8')}
AE = {json.loads(l)['id']: json.loads(l) for l in open(os.path.join(RAIZ, 'verificacao/antes_correcoes/erratas.jsonl'), encoding='utf-8')}
n1 = {r[0]: r for r in csv.reader(open(os.path.join(RAIZ, 'verificacao/notas_erratas.tsv'), encoding='utf-8'), delimiter='\t')}
LV = {'RB': 'RB', 'V1': 'V1', 'V2': 'V2', 'V3': 'V3', 'V4': 'V4'}
for eid in sys.argv[1].split(','):
    e = E[eid]
    print(f"=== {eid} | livro {e['livro']} | decisao {e['decisao']} | autor {e['autor']}")
    for k in ('local', 'relato', 'verificacao', 'correcao'):
        print(f'[{k}] {e.get(k)}')
    if AE.get(eid, {}).get('correcao') != e['correcao']:
        print('[ANTES]', AE.get(eid, {}).get('correcao', '')[:400])
    fake = {'id': eid, 'livro': LV.get(e['livro'], 'X'), 'sugestao': e['correcao'], 'evidencia': e.get('verificacao', ''),
            'local': e['local'], 'problema': e['relato'], 'decisao': e['decisao'], 'idioma': 'ambos', 'liga': [], 'grav': '', 'cat': ''}
    for l in checa(fake)[1:]:
        if not (l.startswith('   OK PT atual') or l.startswith('   OK EN atual') or l.startswith('   ev OK') or l.startswith('   (existe) OK')):
            print(l)
    if eid in n1:
        print('[R1]', ' '.join(n1[eid][1:6]), '|', n1[eid][6][:500])
    print()
