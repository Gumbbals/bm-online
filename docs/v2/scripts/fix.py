"""Atualiza campos de itens existentes. stdin: {"RB-0012": {"cat": "...", ...}, ...}"""
import sys, json, os
P = os.path.join(os.path.dirname(__file__), '..', 'livros-1000.jsonl')
patch = json.loads(sys.stdin.read())
items = [json.loads(l) for l in open(P, encoding='utf-8')]
n = 0
for it in items:
    if it['id'] in patch:
        it.update(patch[it['id']]); n += 1
open(P, 'w', encoding='utf-8').write(''.join(json.dumps(i, ensure_ascii=False) + '\n' for i in items))
print('atualizados', n)
