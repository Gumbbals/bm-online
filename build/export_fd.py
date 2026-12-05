"""Publica as fórmulas de poção (FD.F: ingredientes e método de atuação, Sequências 9–5) e os rituais de avanço (FD.R, 4–0)
da ficha, e os grupos de Caminhos (GRP), em www/data/fd.json, para o compêndio mostrar por Sequência. Fonte única: sheet/src/data/FD.js (Volumes I e II)."""
import json,os,re
H=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(H,'..','sheet','src','data','FD.js'),encoding='utf8').read().strip()
s=re.sub(r'^const FD=','',s).rstrip(';')
d=json.loads(s)
# Grupos de Caminhos (mesma tabela GRP da ficha): [lugar, Grande Antigo, [Caminhos]]
sh=open(os.path.join(H,'..','sheet','src','ficha.shell.html'),encoding='utf8').read()
m=re.search(r"const GRP=(\[\[.*?\]\]\]);",sh);d['G']=json.loads(m.group(1).replace("'",'"'))
open(os.path.join(H,'..','www','data','fd.json'),'w',encoding='utf8').write(json.dumps(d,ensure_ascii=False,separators=(',',':')))
print('fd.json',len(d['F']),'Caminhos,',len(d['G']),'grupos')
