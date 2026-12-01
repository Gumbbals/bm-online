# Divide data/caminhos.json: um índice leve (sem as habilidades) + um arquivo por Caminho.
# A página inicial e a página de um Caminho baixam só o que mostram; a busca e as favoritas baixam tudo.
import json,os
W=os.path.join(os.path.dirname(__file__),'..','www','data')
D=json.load(open(os.path.join(W,'caminhos.json'),encoding='utf8'))
os.makedirs(os.path.join(W,'cam'),exist_ok=True)
idx=[]
for i,p in enumerate(D):
  json.dump(p,open(os.path.join(W,'cam',f'{i}.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
  q={k:v for k,v in p.items() if k!='seqs'};q['seqs']=[{k:v for k,v in s.items() if k!='h'}|{'nh':[sum(1 for h in s['h'] if h[0]==1),len(s['h'])]} for s in p['seqs']]
  idx.append(q)
json.dump(idx,open(os.path.join(W,'cam','idx.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(D),os.path.getsize(os.path.join(W,'cam','idx.json')))
