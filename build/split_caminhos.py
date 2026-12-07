# Divide data/caminhos.json: um índice leve (sem as habilidades) + um arquivo por Caminho.
# A página inicial e a página de um Caminho baixam só o que mostram; a busca e as favoritas baixam tudo.
import json,os,hashlib,subprocess,datetime
# Item 497: data da última revisão de cada Caminho. O conteúdo de cada um tem um hash guardado em docs/cam-rev.json;
# quando o hash muda, a data vira a de hoje. Na primeira vez, usa a data do último commit do arquivo do Caminho.
R=os.path.join(os.path.dirname(__file__),'..','docs','cam-rev.json')
try:REV=json.load(open(R,encoding='utf8'))
except Exception:REV={}
W=os.path.join(os.path.dirname(__file__),'..','www','data')
D=json.load(open(os.path.join(W,'caminhos.json'),encoding='utf8'))
os.makedirs(os.path.join(W,'cam'),exist_ok=True)
idx=[]
for i,p in enumerate(D):
  p.pop('rev',None);h=hashlib.sha1(json.dumps(p,ensure_ascii=False,sort_keys=True).encode()).hexdigest()[:16];k=p['key']
  if k not in REV or REV[k][0]!=h:
    d=''
    if k not in REV:
      try:d=subprocess.run(['git','log','-1','--format=%cs','--',f'www/data/cam/{i}.json'],capture_output=True,text=True,cwd=os.path.join(W,'..','..')).stdout.strip()
      except Exception:pass
    REV[k]=[h,d or datetime.date.today().isoformat()]
  p['rev']=REV[k][1]
  json.dump(p,open(os.path.join(W,'cam',f'{i}.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
  q={k:v for k,v in p.items() if k!='seqs'};q['seqs']=[{k:v for k,v in s.items() if k!='h'}|{'nh':[sum(1 for h in s['h'] if h[0]==1),len(s['h'])]} for s in p['seqs']]
  idx.append(q)
json.dump(idx,open(os.path.join(W,'cam','idx.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(D),os.path.getsize(os.path.join(W,'cam','idx.json')))
# o arquivo completo (busca, favoritas) leva a mesma data
C=os.path.join(W,'caminhos.json');raw=open(C,encoding='utf8').read();json.dump(D,open(C,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':') if '\n' not in raw.strip() else None)
json.dump(REV,open(R,'w',encoding='utf8'),ensure_ascii=False,indent=0,sort_keys=True)
