"""Gera verificacao/portao1.xlsx (Sugestões, Erratas, Resumo) para importar na planilha do Portão 1."""
import json, os, collections
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo

B = os.path.join(os.path.dirname(__file__), '..')
L = [json.loads(l) for l in open(os.path.join(B, 'livros-1000.jsonl'), encoding='utf-8')]
E = [json.loads(l) for l in open(os.path.join(B, 'erratas.jsonl'), encoding='utf-8')]
ORD = {'crítica': 0, 'alta': 1, 'média': 2, 'baixa': 3}
LIV = {'RB': 'Livro de Regras', 'V1': 'Volume I', 'V2': 'Volume II', 'V3': 'Volume III', 'V4': 'Volume IV', 'X': 'Vários livros'}
CAT = {'CON': 'Consistência interna', 'XLV': 'Entre livros', 'PTEN': 'PT × EN', 'MAT': 'Matemática dos dados', 'LAC': 'Lacuna de regra',
       'AMB': 'Ambiguidade', 'EQU': 'Equilíbrio', 'CAN': 'Cânone', 'FID': 'Fidelidade à obra', 'TER': 'Terminologia', 'REF': 'Remissão',
       'PRO': 'Progressão', 'EFE': 'Efeitos Beyonder', 'MES': 'Uso na mesa', 'EST': 'Estrutura', 'VIS': 'Visual e editorial'}
L.sort(key=lambda d: (ORD.get(d['grav'], 9), d['livro'], d['id']))

wb = Workbook()
cab = Font(bold=True, color='FFFFFF')
fundo = PatternFill('solid', fgColor='2C2A5E')
quebra = Alignment(wrap_text=True, vertical='top')

ws = wb.active
ws.title = 'Sugestões'
cols = ['ID', 'Livro', 'Gravidade', 'Categoria', 'Minha decisão', 'Problema', 'Sugestão (PT)', 'Sugestão (EN)', 'Por quê', 'Evidência',
        'Local', 'Idioma', 'Confiança', 'Impacto', 'Site', 'Liga com', 'Minha proposta', 'Motivo da proposta']
ws.append(cols)
for d in L:
    pt, _, en = d['sugestao'].partition(' / EN:')
    pt = pt.removeprefix('PT:').strip()
    ws.append([d['id'], LIV.get(d['livro'], d['livro']), d['grav'], CAT.get(d['cat'], d['cat']), None, d['problema'], pt, en.strip(),
               d['porque'], d['evidencia'], d['local'], d['idioma'], d['conf'], d['impacto'], d['site'], (d.get('liga') if isinstance(d.get('liga'), str) else ', '.join(d.get('liga') or [])),
               d['decisao'], d['motivo_decisao']])
larg = [10, 15, 11, 20, 16, 60, 60, 50, 50, 50, 40, 9, 10, 40, 10, 14, 13, 45]
for i, w in enumerate(larg):
    ws.column_dimensions[chr(65 + i)].width = w
n = len(L) + 1
for row in ws.iter_rows(min_row=2, max_row=n):
    for c in row:
        c.alignment = quebra
for c in ws[1]:
    c.font = cab; c.fill = fundo
dv = DataValidation(type='list', formula1='"aprovo,aprovo com ajuste,rejeito,adiar"', allow_blank=True)
ws.add_data_validation(dv); dv.add(f'E2:E{n}')
ws.freeze_panes = 'C2'
t = Table(displayName='Sugestoes', ref=f'A1:{chr(64+len(cols))}{n}')
t.tableStyleInfo = TableStyleInfo(name='TableStyleLight1', showRowStripes=True)
ws.add_table(t)

we = wb.create_sheet('Erratas')
ce = ['ID', 'Livro', 'Local', 'Minha decisão', 'Relato', 'Decisão proposta', 'Correção', 'Verificação', 'Autor do relato', 'Origem']
we.append(ce)
for e in E:
    we.append([e['id'], LIV.get(e['livro'], e['livro']), e['local'], None, e['relato'], e['decisao'], e.get('correcao', ''),
               e.get('verificacao', ''), e.get('autor', ''), e.get('origem', '')])
for i, w in enumerate([7, 15, 30, 16, 55, 16, 60, 55, 16, 30]):
    we.column_dimensions[chr(65 + i)].width = w
m = len(E) + 1
for row in we.iter_rows(min_row=2, max_row=m):
    for c in row:
        c.alignment = quebra
for c in we[1]:
    c.font = cab; c.fill = fundo
dv2 = DataValidation(type='list', formula1='"aprovo,aprovo com ajuste,rejeito"', allow_blank=True)
we.add_data_validation(dv2); dv2.add(f'D2:D{m}')
we.freeze_panes = 'B2'
t2 = Table(displayName='Erratas', ref=f'A1:{chr(64+len(ce))}{m}')
t2.tableStyleInfo = TableStyleInfo(name='TableStyleLight1', showRowStripes=True)
we.add_table(t2)

wr = wb.create_sheet('Resumo')
wr.append(['Contagens da lista de sugestões (gerado de livros-1000.jsonl)'])
wr.append([])
for titulo, chave, nomes in [('Por livro', 'livro', LIV), ('Por gravidade', 'grav', None), ('Por categoria', 'cat', CAT), ('Por proposta', 'decisao', None)]:
    wr.append([titulo, 'Itens'])
    for k, v in collections.Counter(d[chave] for d in L).most_common():
        wr.append([nomes.get(k, k) if nomes else k, v])
    wr.append([])
wr.append(['Total', len(L)])
wr.column_dimensions['A'].width = 28


out = os.path.join(B, 'verificacao', 'portao1.xlsx')
wb.save(out)
print(out, len(L), 'sugestões,', len(E), 'erratas')
