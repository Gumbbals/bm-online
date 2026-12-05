"""Separa www/data/i18n.json (≈3 MB) em duas partes para a ficha em português abrir rápido:
- i18n-ui.json: dicionário N, frases T/B e as traduções curtas de A (< 160 caracteres): rótulos, itens, nomes. ≈250 KB.
- i18n-long.json: os textos longos de A (descrições de habilidades), carregados logo depois, em segundo plano.
O i18n.json inteiro continua publicado para quem já o usa."""
import json,os
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www','data')
d=json.load(open(os.path.join(W,'i18n.json'),encoding='utf8'))
CUT=160
ui={'N':d['N'],'T':d['T'],'B':d['B'],'A':{k:v for k,v in d['A'].items() if len(v)<CUT}}
lg={'A':{k:v for k,v in d['A'].items() if len(v)>=CUT}}
for n,o in (('i18n-ui.json',ui),('i18n-long.json',lg)):
  open(os.path.join(W,n),'w',encoding='utf8').write(json.dumps(o,ensure_ascii=False,separators=(',',':')))
print('i18n: ui',round(os.path.getsize(os.path.join(W,'i18n-ui.json'))/1024),'KB · long',round(os.path.getsize(os.path.join(W,'i18n-long.json'))/1024),'KB')
