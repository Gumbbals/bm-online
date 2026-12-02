"""Monta ficha/ficha.html a partir de src/ficha.shell.html + src/data/*.js (dados do jogo separados da lógica).
Uso: python3 assemble.py            -> gera ficha.html
     python3 assemble.py --split    -> (uma vez) separa os dados do ficha.html atual em src/
Proteção: se ficha.html foi editado à mão depois da última montagem, para com aviso em vez de sobrescrever."""
import os,re,sys,hashlib
H=os.path.dirname(os.path.abspath(__file__));SRC=os.path.join(H,'src');OUT=os.path.join(H,'ficha.html');STAMP=os.path.join(SRC,'.last_build')
DATA=['ABL','FD','ADV','ACEIL','SEQ','EFX','EFXR','ARCH','MYTH','AUTH','SOCV','P']
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
if '--split' in sys.argv:
  s=open(OUT,encoding='utf8').read();lines=s.split('\n');os.makedirs(os.path.join(SRC,'data'),exist_ok=True);n=0
  for i,l in enumerate(lines):
    m=re.match(r'^(\s*)const ([A-Z]+)=',l)
    if m and m.group(2) in DATA and len(l)>400:
      open(os.path.join(SRC,'data',m.group(2)+'.js'),'w',encoding='utf8').write(l[len(m.group(1)):]);lines[i]=m.group(1)+'//@include data/'+m.group(2)+'.js';n+=1
  open(os.path.join(SRC,'ficha.shell.html'),'w',encoding='utf8').write('\n'.join(lines))
  open(STAMP,'w').write(sha(s));print('separados',n,'blocos de dados')
  sys.exit(0)
if os.path.exists(OUT) and os.path.exists(STAMP) and sha(open(OUT,encoding='utf8').read())!=open(STAMP).read().strip():
  sys.exit('ficha.html foi editado à mão depois da última montagem. Leve a mudança para src/ficha.shell.html (ou src/data/) e rode de novo.')
shell=open(os.path.join(SRC,'ficha.shell.html'),encoding='utf8').read()
out=re.sub(r'^(\s*)(?://@include|<!--@include) ([\w/.-]+?)(?: -->)?$',lambda m:m.group(1)+open(os.path.join(SRC,m.group(2)),encoding='utf8').read(),shell,flags=re.M)
open(OUT,'w',encoding='utf8').write(out);open(STAMP,'w').write(sha(out));print('ficha.html montada',len(out))
