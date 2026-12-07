"""Índice leve da busca (Ctrl K), gerado de www/data/caminhos.json: só nomes de Caminhos, Sequências e habilidades.
A busca abre na hora com ele (~poucos KB) e só baixa o caminhos.json inteiro se a pessoa buscar no texto das habilidades."""
import json,os,re,unicodedata
H=os.path.dirname(os.path.abspath(__file__));W=os.path.join(H,'..','www')
S=json.load(open(os.path.join(W,'data','sheet.json'),encoding='utf8'));C=json.load(open(os.path.join(W,'data','caminhos.json'),encoding='utf8'))
def slug(v):
  v=unicodedata.normalize('NFD',str(v or '').lower());v=re.sub(r'[̀-ͯ]','',v);v=re.sub(r'[^a-z0-9]+','-',v).strip('-');return v[:60]
P=[];Q=[];A=[]
for c in C:
  key=next((p for p in S['P'] if c['en'].lower()==(p[0]+' Pathway').lower() or c['en'].lower().startswith((p[0]+' Pathway').lower())),None);pk=key[0] if key else c['en'].replace(' Pathway','')
  P.append([pk,c['pt'],c['en']])
  for q in c['seqs']:
    Q.append([pk,q['n'],q['pt'],q['en']])
    for h in q['h']:A.append([pk,q['n'],h[1],h[3],slug(h[3])])
# Artefatos Selados do Volume III (aba Artefatos), se os dados existirem
R=[]
try:
  AE=json.load(open(os.path.join(W,'data','art-en.json'),encoding='utf8'));AP=json.load(open(os.path.join(W,'data','art-pt.json'),encoding='utf8'))
  R=[[e['k'],e['id'],p['n'],e['n']] for e,p in zip(AE,AP)]
except FileNotFoundError:pass
out={'p':P,'s':Q,'a':A,'r':R}
open(os.path.join(W,'data','busca.json'),'w',encoding='utf8').write(json.dumps(out,ensure_ascii=False,separators=(',',':')))
print('busca.json',len(P),'caminhos',len(Q),'sequências',len(A),'habilidades',os.path.getsize(os.path.join(W,'data','busca.json'))//1024,'KB')
