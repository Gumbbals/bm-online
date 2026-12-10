"""Junta as saídas dos corretores (verificacao/correcoes_*.jsonl) na lista e nas erratas.

livros-1000.jsonl: cada item corrigido substitui o original (mesmo id, mesmos campos).
erratas.jsonl: idem com correcoes_erratas.jsonl.
Antes de gravar, guarda as versões anteriores em verificacao/antes_correcoes/ (uma vez só).
Uso: python3 scripts/juntar_correcoes.py
"""
import json, glob, os, shutil, collections

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(BASE, 'verificacao')
ANT = os.path.join(V, 'antes_correcoes')

def ler(p):
    return [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]

def gravar(p, linhas):
    with open(p, 'w', encoding='utf-8') as f:
        for d in linhas:
            f.write(json.dumps(d, ensure_ascii=False) + '\n')

os.makedirs(ANT, exist_ok=True)
for nome in ('livros-1000.jsonl', 'erratas.jsonl'):
    dst = os.path.join(ANT, nome)
    if not os.path.exists(dst):
        shutil.copy2(os.path.join(BASE, nome), dst)

def juntar(nome, arquivos):
    orig = ler(os.path.join(ANT, nome))          # sempre parte da versão anterior às correções
    campos = list(orig[0].keys())
    corr = {}
    for a in arquivos:
        for d in ler(a):
            corr[d['id']] = d
    saida, trocados, decis = [], 0, collections.Counter()
    for d in orig:
        c = corr.get(d['id'])
        if c:
            novo = {k: c.get(k, d.get(k)) for k in campos}
            saida.append(novo); trocados += 1
        else:
            saida.append(d)
        decis[saida[-1].get('decisao')] += 1
    # itens novos (ids que não existiam na lista, como os X criados pela revisão de efeitos) entram no fim
    novos = [i for i in corr if i not in {d['id'] for d in orig}]
    for i in novos:
        saida.append({k: corr[i].get(k, '') for k in campos}); decis[corr[i].get('decisao')] += 1
    gravar(os.path.join(BASE, nome), saida)
    print(f'{nome}: {len(saida)} itens, {trocados} corrigidos, {len(novos)} novos {novos}; decisões {dict(decis)}')

juntar('livros-1000.jsonl', sorted(glob.glob(os.path.join(V, 'correcoes_[A-Z]_*.jsonl'))))   # rodadas seguintes sobrepõem as anteriores (ordem do nome)
juntar('erratas.jsonl', sorted(glob.glob(os.path.join(V, 'correcoes_erratas*.jsonl'))))   # correcoes_erratas, _J, _r3 (ordem do nome)
