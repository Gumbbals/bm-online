"""Extrai as tabelas do Livro de Regras (.docx exportado do Google Docs) para JSON: python3 book_tables.py livro.docx saida.json.
Depois o passo de montagem em data/tables-<pt|en>.json descarta as caixas de 1 célula (dicas) e normaliza capítulo, seção e título."""
import docx,json,sys,re
from docx.table import Table
from docx.text.paragraph import Paragraph
def run(fn,out):
  d=docx.Document(fn);body=d.element.body
  H={};last=[];res=[]
  for el in body.iterchildren():
    tag=el.tag.split('}')[1]
    if tag=='p':
      p=Paragraph(el,d);t=p.text.strip();st=p.style.name if p.style is not None else ''
      m=re.match(r'Heading (\d)',st)
      if m and t:
        lv=int(m.group(1));H={k:v for k,v in H.items() if k<lv};H[lv]=t;last=[]
      elif t:last=(last+[t])[-2:]
    elif tag=='tbl':
      tb=Table(el,d);rows=[]
      for r in tb.rows:
        cells=[];prev=None
        for c in r.cells:
          if c._tc is prev:continue
          prev=c._tc;cells.append(re.sub(r'\s+',' ',c.text).strip())
        rows.append(cells)
      res.append({'h':dict(H),'cap':last[-1] if last else '','rows':rows})
  json.dump(res,open(out,'w'),ensure_ascii=False,indent=0);return res
r=run(sys.argv[1],sys.argv[2])
print(len(r))
for i,t in enumerate(r[:400]):
  print(i,'|',' > '.join(t['h'].get(k,'')[:28] for k in sorted(t['h'])),'|',t['cap'][:50],'|',len(t['rows']),'x',max(len(x) for x in t['rows']) if t['rows'] else 0,'|',' / '.join(t['rows'][0])[:70] if t['rows'] else '')
