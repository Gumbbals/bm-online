"""Livro de Regras → www/data/rb/{en,pt}-{i}.json (um arquivo por capítulo) e www/data/rb/{en,pt}-idx.json, lidos pela aba
“Livro de Regras” do compêndio (www/js/rb.js). Entrada: rb_en.md e rb_pt.md (texto dos Google Docs do Livro de Regras 0.1,
EN 1pTejc57nMnV4biq7Ur8mnlvNWTiTPrDAn8g9A8tmt3M, PT 1st_zvTM2zIeOqoP9X3u5smEl1y6Ca7G8qBgshA5jVfA) na pasta passada como argumento.
Usa o mesmo conversor do Volume IV (build/vol4_to_np.py): blocos h2, h3, h4, p, ul, table, box com texto puro."""
import json,sys,os,re
SRC=sys.argv[1] if len(sys.argv)>1 else '.'
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,'vol4_to_np.py'),encoding='utf8').read()
ns={'__name__':'rbconv','__file__':os.path.join(HERE,'vol4_to_np.py')};exec(src.split('for lang in')[0].replace("SRC=sys.argv[1] if len(sys.argv)>1 else '.'","SRC='.'"),ns)
conv=ns['conv']
# Livro de Regras (padrão) ou Volume III (argumento v3: só os capítulos de regras, sem os catálogos, que já estão na aba Artefatos)
BOOK=sys.argv[2] if len(sys.argv)>2 else 'rb'
OUT=os.path.join(HERE,'..','www','data',BOOK);os.makedirs(OUT,exist_ok=True)
for lang in ('en','pt'):
  md=open(os.path.join(SRC,f'{"rb_" if BOOK=="rb" else "v3"}{lang}.md'),encoding='utf8').read()
  C=conv(md)
  if BOOK=='v3':C=[c for c in C if not re.match(r'^(CHAPTER|CAPÍTULO) [4-8]\b',re.sub(r'\*','',c['t']).strip())]
  idx=[]
  for i,c in enumerate(C):
    t=re.sub(r'\s+',' ',c['t']).strip()
    if i==0 and BOOK=='rb':t='Credits' if lang=='en' else 'Créditos'
    hs=[b['x'] for b in c['b'] if b['k']=='h2']
    idx.append({'t':t,'part':c.get('part',''),'h':hs})
    json.dump({'t':t,'b':c['b']},open(os.path.join(OUT,f'{lang}-{i}.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
  json.dump(idx,open(os.path.join(OUT,f'{lang}-idx.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
  print(lang,len(C),[x['t'][:28] for x in idx])
