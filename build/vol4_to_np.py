"""Volume IV (Caminhos não padrão) → www/data/np-{en,pt}.json, lido pela aba “Não padrão” do compêndio (www/js/np.js).
Entrada: v4en.md e v4pt.md (texto dos Google Docs do Volume IV, EN 1BjN87ilQSf4Up3DtP9PHSrOGijWWSGhR13Ejhj8lUm0,
PT 1X2lgHfWN-oWZf7pWPuJVfIO4kbPJp8AI8Dm4ND6Us0U) na pasta passada como argumento. Cada capítulo vira uma lista de blocos
(h2, h3, h4, p, ul, table, box) com texto puro; o site escapa tudo e só aplica **negrito** e *itálico*."""
import re,json,sys,os
SRC=sys.argv[1] if len(sys.argv)>1 else '.'
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www','data')
def unesc(t):return t.replace('\\*','*').replace('\\[','[').replace('\\]',']').replace('\\&','&').replace('\\-','-').replace('\\\\','').replace('\\#','#').replace('\\.','.').strip()
def plain(t):return re.sub(r'\*{1,3}([^*]+)\*{1,3}',r'\1',unesc(t)).strip()
def conv(md):
  ch=[];cur=None;part=''
  lines=md.split('\n');i=0
  def add(b):
    if cur is not None:cur['b'].append(b)
  while i<len(lines):
    l=lines[i].rstrip();i+=1
    if not l.strip():continue
    m=re.match(r'^(#{1,4})\s+(.*)$',l)
    if m:
      lv=len(m.group(1));tx=plain(m.group(2))
      if lv==1:
        if re.match(r'^(PART|PARTE)\b',tx):part=tx;continue
        cur={'t':tx,'part':part,'b':[]};ch.append(cur);continue
      if cur is None:cur={'t':tx,'part':'','b':[]};ch.append(cur);continue
      add({'k':'h%d'%lv,'x':tx});continue
    if l.startswith('|'):
      rows=[l]
      while i<len(lines) and lines[i].startswith('|'):rows.append(lines[i]);i+=1
      R=[[unesc(c) for c in r.strip().strip('|').split('|')] for r in rows if not re.match(r'^\|\s*:?-',r)]
      R=[r for r in R if any(c.strip() for c in r)]
      if R and all(len(r)==1 for r in R):add({'k':'box','x':'\n'.join(r[0] for r in R)})
      elif R:add({'k':'table','r':R})
      continue
    if re.match(r'^\s*[-*] ',l) and not l.strip().startswith('**'):
      it=[unesc(re.sub(r'^\s*[-*] ','',l))]
      while i<len(lines) and re.match(r'^\s*[-*] ',lines[i]):it.append(unesc(re.sub(r'^\s*[-*] ','',lines[i])));i+=1
      add({'k':'ul','x':it});continue
    if cur is None:continue
    add({'k':'p','x':unesc(l)})
  return ch
for lang in ('en','pt'):
  md=open(os.path.join(SRC,f'v4{lang}.md'),encoding='utf8').read()
  C=conv(md)
  json.dump(C,open(os.path.join(OUT,f'np-{lang}.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
  print(lang,len(C),[c['t'][:40] for c in C][:30])
