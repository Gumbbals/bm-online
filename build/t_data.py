"""Conferência dos dados do site a cada build (sem navegador):
- todo Caminho com as Sequências 9 a 0 em ordem, Espiritualidade e Integridade numéricas e não decrescentes;
- habilidades com nome e texto nos dois idiomas;
- tabelas do livro com o mesmo número de tabelas, linhas e colunas em PT e EN;
- termos proibidos ("selamento" no lugar de "selagem");
- índice da busca e fórmulas de poção coerentes com os Caminhos."""
import json,os,re
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www','data')
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,str(x)[:200])
J=lambda f:json.load(open(os.path.join(W,f),encoding='utf8'))
C=J('caminhos.json')
ok(len(C)==22,'22 Caminhos',len(C))
bad=[c['en'] for c in C if [q['n'] for q in c['seqs']]!=list(range(9,-1,-1))];ok(not bad,'Sequências de 9 a 0 em ordem em todos os Caminhos',bad)
bad=[]
for c in C:
  e=[q['esp'] for q in c['seqs']];i=[q['int'] for q in c['seqs']]
  if not all(isinstance(x,(int,float)) for x in e+i) or any(e[k]>e[k+1] for k in range(9)) or any(i[k]>i[k+1] for k in range(9)):bad.append(c['en'])
ok(not bad,'Espiritualidade e Integridade numéricas e crescentes da 9 para a 0',bad)
bad=[(c['en'],q['n'],h[3][:30] if len(h)>3 else '?') for c in C for q in c['seqs'] for h in q['h'] if len(h)<5 or not all(str(h[k]).strip() for k in (1,2,3,4))]
ok(not bad,'toda habilidade com nome e texto em PT e EN',bad[:5])
bad=[(c['en'],q['n']) for c in C for q in c['seqs'] if not (q.get('pt') and q.get('en'))];ok(not bad,'toda Sequência com nome nos dois idiomas',bad[:5])
TP,TE=J('tables-pt.json'),J('tables-en.json')
ok(len(TP)==len(TE),'mesmo número de tabelas em PT e EN',(len(TP),len(TE)))
bad=[i for i,(a,b) in enumerate(zip(TP,TE)) if a['c']!=b['c'] or len(a['r'])!=len(b['r']) or [len(r) for r in a['r']]!=[len(r) for r in b['r']]]
ok(not bad,'tabelas PT e EN com as mesmas linhas, colunas e capítulos',bad[:10])
hits=[]
for f in ['caminhos.json','tables-pt.json','i18n-ui.json','i18n-long.json','sheet.json','busca.json','faq.json']:  # erratas.json fica de fora: ela registra a própria troca
  p=os.path.join(W,f)
  if os.path.exists(p):
    n=len(re.findall(r'[Ss]elamento',open(p,encoding='utf8').read()))
    if n:hits.append((f,n))
ok(not hits,'sem "selamento" nos textos (o termo do sistema é "selagem")',hits)
B=J('busca.json');ok(len(B['p'])==22 and len(B['s'])==220 and len(B['a'])==sum(len(q['h']) for c in C for q in c['seqs']),'índice da busca bate com os Caminhos',(len(B['p']),len(B['s']),len(B['a'])))
F=J('fd.json');keys={x[0] for x in B['p']}
ok(set(F['F'])<=keys and set(F['R'])<=keys,'fórmulas e rituais só de Caminhos que existem',set(F['F'])-keys)
ok(sorted(k for g in F['G'] for k in g[2])==sorted(keys),'cada Caminho em exatamente um grupo',sorted(keys-{k for g in F['G'] for k in g[2]}))
# Orçamento de peso (sem compressão; o Hosting entrega com brotli/gzip). Falha se um arquivo crescer além do limite.
R=os.path.join(W,'..')
BUD={'index.html':40e3,'ficha.html':432e3,'css/site.css':84e3,'js/app.js':82e3,'js/util.js':60e3,'js/eng.js':110e3,'js/comp.js':60e3,'js/x.js':40e3,'js/more.js':40e3,'js/camp.js':52e3,'js/wiki.js':12e3,'js/tjr.js':8e3,'js/inv.js':10e3,'js/wcfg.js':8e3,'js/demo.js':6e3,'js/osh.js':6e3,'js/acct.js':8e3,'js/off.js':6e3,'js/obs.js':4e3,'js/tel.js':4e3,'js/clog.js':4e3,'js/act.js':5e3,'js/xcamp.js':6e3,'js/s0.js':7e3,'js/notes.js':7e3,'js/gal.js':6e3,'js/map.js':7e3,'js/bk.js':5e3,'js/estilo.js':4e3,'js/rv.js':3e3,'js/sat.js':4e3,'js/cnew.js':4e3,'js/gls.js':6e3,'js/side.js':4e3,'js/prt.js':4e3,'js/prefs.js':4e3,
     'data/busca.json':220e3,'data/sym.json':230e3,'data/i18n-ui.json':320e3,'data/sheet.json':40e3,'data/pt.json':90e3,'js/ficha-data.js':260e3}
over=[(f,os.path.getsize(os.path.join(R,f)),int(v)) for f,v in BUD.items() if os.path.getsize(os.path.join(R,f))>v]
ok(not over,'orçamento de peso por arquivo',over)

# Nenhum segredo no código do cliente (item 959). A apiKey do Firebase Web é pública por desenho e fica de fora;
# webhooks do Discord, tokens de bot, chaves privadas, tokens do GitHub e chaves de serviço não podem aparecer em www/.
import os as _os,re as _re
_PAT=[('webhook do Discord',r'discord(?:app)?\.com/api/webhooks/\d+/[\w-]{20,}'),('token de bot do Discord',r'\b[MN][A-Za-z\d]{23,25}\.[\w-]{6}\.[\w-]{27,}\b'),
 ('chave privada',r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),('token do GitHub',r'\bgh[pousr]_[A-Za-z0-9]{36,}\b'),('conta de serviço',r'"private_key_id"\s*:'),('chave secreta',r'\bsk_(?:live|test)_[A-Za-z0-9]{16,}')]
_hits=[]
for _dp,_dn,_fn in _os.walk(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'..','www')):
  for _f in _fn:
    if not _f.endswith(('.js','.html','.json','.txt','.webmanifest','.css','.xml')):continue
    try:_t=open(_os.path.join(_dp,_f),encoding='utf8',errors='ignore').read()
    except Exception:continue
    for _n,_rx in _PAT:
      if _re.search(_rx,_t):_hits.append(f'{_n} em {_f}')
print('PASS' if not _hits else 'FAIL','nenhum segredo no código do cliente',_hits[:3])

# Nenhum teste com caminho absoluto desta máquina (quebrou o CI entre bm-v48 e bm-v55).
import glob as _g
_abs=[f for f in _g.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'*.py'))+_g.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'audit','*.py')) if '/home/'+'claude' in open(f,encoding='utf8').read()]
ok(not _abs,'testes sem caminho absoluto da máquina',_abs)

# Links relativos das páginas estáticas apontam para arquivos que existem (item 583).
import re as _re2
_W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www');_bad=[]
for _dp,_dn,_fn in os.walk(_W):
  for _f in _fn:
    if not _f.endswith('.html') or _dp==_W:continue
    _t=open(os.path.join(_dp,_f),encoding='utf8',errors='ignore').read()
    for _h in _re2.findall(r'href="([^"#:?]+)"',_t):
      if _h.startswith(('/','http','mailto')) or not _h.strip():continue
      _p=os.path.normpath(os.path.join(_dp,_h))
      if not (os.path.exists(_p) or os.path.exists(os.path.join(_p,'index.html'))):_bad.append(os.path.relpath(os.path.join(_dp,_f),_W)+' -> '+_h)
ok(not _bad,'páginas estáticas sem link quebrado',_bad[:5])

# Arte: toda imagem em img/art e img/gal precisa estar registrada no índice da pasta (que alimenta os créditos), e todo
# retrato de Caminho precisa ter entrada em ARTKEY (página de créditos). Arquivo solto, sem registro, barra o deploy (item 919).
import json as _j3,re as _re3
_I=os.path.join(_W,'img');_x=open(os.path.join(_W,'js','x.js'),encoding='utf8').read()
_ak=set(_re3.findall(r":'([a-z]+)'",_x[_x.index('ARTKEY={'):_x.index('}',_x.index('ARTKEY={'))]))
_art=_j3.load(open(os.path.join(_I,'art','index.json')));_gal={g['k'] for g in _j3.load(open(os.path.join(_I,'gal','index.json')))}
_loose=[]
for _f in os.listdir(os.path.join(_I,'art')):
  if _f.endswith('.webp') and _re3.sub(r'-\d+\.webp$','',_f) not in _art:_loose.append('art/'+_f)
for _f in os.listdir(os.path.join(_I,'gal')):
  if _f.endswith('.webp') and _re3.sub(r'-\d+\.webp$','',_f) not in _gal:_loose.append('gal/'+_f)
_nopw=[k for k in _art if k.startswith('pw_') and k[3:] not in _ak]
ok(not _loose and not _nopw,'toda arte registrada e com crédito',(_loose[:5],_nopw[:5]))

# Novidades: cada entrada é [data, [título PT, EN], [[item PT, item EN], ...]] e a lista vem da mais nova para a mais antiga.
# Um item fora desse formato vira lista de letras soltas na página Novidades (aconteceu no bm-v68 a v72).
import subprocess as _sp4,json as _j4
_nw=_j4.loads(_sp4.run(['node',os.path.join(os.path.dirname(os.path.abspath(__file__)),'check_news.js'),os.path.join(_W,'js','eng.js')],capture_output=True,text=True).stdout or '{"n":0,"bad":["sem saída"]}')
ok(_nw['n']>0 and not _nw['bad'],'Novidades no formato certo e em ordem',_nw['bad'][:5])

# CHANGELOG sem data de versão no futuro (as datas são a do dia da publicação).
import datetime as _dt5,re as _re5
_hoje=(_dt5.datetime.now(_dt5.timezone.utc)-_dt5.timedelta(hours=3)).date().isoformat()
_fut=[m for m in _re5.findall(r'^## (bm-v\d+ \((\d{4}-\d\d-\d\d)\))',open(os.path.join(os.path.dirname(_W),'CHANGELOG.md'),encoding='utf8').read(),_re5.M) if m[1]>_hoje]
ok(not _fut,'CHANGELOG sem data no futuro',[m[0] for m in _fut][:3])
