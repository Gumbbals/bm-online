"""Gera a lista de lugares obrigatórios de arte (GUIA 7.2) a partir dos manuscritos exportados.
Saída: plano_de_arte.csv (TSV) com as colunas do GUIA; candidatas em branco para os pesquisadores."""
import re, csv
COLS = ['id','livro','idioma','pagina_espelho','tipo','tema','proporcao','min_px','cand1','cand2','cand3','escolhida','motivo','artista','fonte','tipo_fonte','px','reuso_1_2']
rows = []
def add(livro, tipo, tema, prop, minpx):
    rows.append({'id': f'{livro}-{len([r for r in rows if r["livro"]==livro])+1:03d}', 'livro': livro, 'idioma': 'PT/EN', 'pagina_espelho': '', 'tipo': tipo, 'tema': tema, 'proporcao': prop, 'min_px': minpx})
def clean(s): return re.sub(r'[*\\#]', '', s).strip()
LIVROS = {'RB': 'rb_pt', 'V1': 'v1pt', 'V2': 'v2pt', 'V3': 'v3pt', 'V4': 'v4pt'}
for livro, f in LIVROS.items():
    L = open(f'fontes/{f}.md', encoding='utf-8').read().split('\n')
    add(livro, 'capa', {'RB':'Livro de Regras','V1':'Volume I — Caminhos do Divino','V2':'Volume II — Caminhos do Divino','V3':'Volume III — Artefatos Selados','V4':'Volume IV — Caminhos Não Padrão'}[livro], 'A4 retrato', 2300)
    partes = set(); grau = None
    for i, l in enumerate(L, 1):
        m = re.match(r'^\*\*(PARTE [IVX]+ · [^*]+)\*\*', l) or re.match(r'^# (PARTE [IVX]+ · .+)', l)
        if m and clean(m.group(1)) not in partes:
            partes.add(clean(m.group(1))); add(livro, 'Parte', clean(m.group(1)), 'A4 retrato', 2300); continue
        if re.match(r'^# \*\*(CAPÍTULO|APÊNDICE)', l):
            t = clean(l[2:]); add(livro, 'capítulo', t, 'A4 retrato (abertura)', 2300)
            grau = {'GRAU 0': 0, 'GRAU 1': 1}.get(re.search(r'GRAU (\d)', t).group(0) if re.search(r'GRAU (\d)', t) else '', None)
            continue
        if re.match(r'^# \*\*CAMINHO ', l):
            add(livro, 'Caminho', clean(l[2:]).title(), 'carta de tarô 5:8 (página inteira)', 2300); continue
        if livro in ('RB', 'V3', 'V4') and re.match(r'^## \*\*', l):
            t = clean(l[3:])
            if t.upper() == t and len(t) > 3: add(livro, 'seção H2', t.title() if t.isupper() else t, 'faixa 16:9 (meia página)', 1400)
            continue
        if livro == 'V3' and grau in (0, 1) and re.match(r'^### \*\*\d-\d+ · ', l):
            add(livro, f'artefato Grau {grau}', clean(l[4:]), 'meia página (ficha)', 1400)
        if livro == 'V4' and re.match(r'^# \*\*CAPÍTULO \d+ · CAMINHO', l):
            pass
# Caminhos do Volume IV aparecem como capítulos 5 a 14: marcar o tipo
for r in rows:
    if r['livro'] == 'V4' and r['tipo'] == 'capítulo' and 'CAMINHO D' in r['tema']: r['tipo'] = 'Caminho não padrão'; r['proporcao'] = 'carta de tarô 5:8 (página inteira)'
add('EC', 'capa', 'Edição Completa', 'A4 retrato', 2300)
for t in ('separador: Livro de Regras', 'separador: Volume I', 'separador: Volume II', 'separador: Volume III', 'separador: Volume IV'): add('EC', 'separador', t, 'A4 retrato', 2300)
with open('plano_de_arte.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, COLS, delimiter='\t'); w.writeheader(); [w.writerow(r) for r in rows]
import collections
print(len(rows), collections.Counter((r['livro'], r['tipo']) for r in rows))
