"""bm-v23: rolador avulso, referência rápida, glossário, erratas, versão, 'Continuar de onde parei' no início e 404 com atalhos."""
from playwright.sync_api import sync_playwright
import json
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,vp in [('pt',{'width':1200,'height':900}),('en',{'width':360,'height':800})]:
    c=b.new_context(viewport=vp);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    # rolador do compêndio (#/rolar leva até ele): lembra a parada, repete, histórico no aparelho, dados comuns
    pg.goto(B+'index.html#/rolar');pg.wait_for_selector('#rf #pool',timeout=15000)
    ok('compendio/rolador' in pg.url,f'[{lang}] #/rolar abre o rolador do compêndio')
    pg.fill('#pool','8');pg.click('#difs .chip[data-d="8"]');pg.fill('#why','porta');pg.click('#rf button[type=submit]');pg.wait_for_timeout(1500)
    ok(pg.locator('#res .die').count()==8,f'[{lang}] rolador rola 8 dados')
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-roll'))");ok(st['pool']==8 and st['dif']==8 and st['why']=='porta',f'[{lang}] parada lembrada',st)
    pg.click('#again');pg.wait_for_timeout(1500);ok(len(pg.evaluate("JSON.parse(localStorage.getItem('bm-roll-h'))"))==2,f'[{lang}] repetir a última rolagem')
    pg.click('#free .chip[data-f="20"]');ok(pg.locator('#freeo').inner_text().startswith('1d20:'),f'[{lang}] dado comum 1d20')
    pg.reload();pg.wait_for_selector('#rf #pool',timeout=15000);ok(pg.input_value('#pool')=='8' and pg.locator('#hi div').count()>=2,f'[{lang}] parada e histórico continuam depois de recarregar')
    ok(pg.evaluate("import('./js/comp.js').then(m=>m.d10s(400).every(x=>x>=1&&x<=10))"),f'[{lang}] d10 entre 1 e 10 (crypto)')
    ok(pg.evaluate("document.documentElement.scrollWidth-innerWidth")<=0,f'[{lang}] rolador sem rolagem horizontal')
    # referência rápida = Escudo do Narrador, agora com as tabelas do livro
    pg.goto(B+'index.html#/referencia');pg.wait_for_selector('#scr .scp',timeout=15000)
    n=pg.locator('#scr .scp').count();ok(n>=11 and 'compendio/escudo' in pg.url,f'[{lang}] escudo com as tabelas do livro',n)
    ok(pg.locator('#scr small.muted').count()>=6,f'[{lang}] tabelas do livro citam o capítulo')
    # glossário: busca nos dois sentidos
    pg.goto(B+'index.html#/glossario');pg.wait_for_selector('#gb tr',timeout=15000)
    tot=pg.locator('#gb tr').count();pg.fill('#gq','Seer');pg.wait_for_timeout(150)
    ok(pg.locator('#gb').inner_text().find('Vidente')>=0,f'[{lang}] buscar Seer acha Vidente')
    pg.fill('#gq','defeito');pg.wait_for_timeout(150);ok('Flaw' in pg.locator('#gb').inner_text(),f'[{lang}] buscar defeito (sem acento) acha Flaw')
    ok(tot>300,f'[{lang}] glossário com o dicionário oficial',tot)
    # erratas e versão
    pg.goto(B+'index.html#/erratas');pg.wait_for_selector('.err-e',timeout=15000);ok(pg.locator('.err-e').count()>=4,f'[{lang}] página de erratas')
    pg.goto(B+'index.html#/versao');pg.wait_for_selector('code',timeout=15000);ok(pg.locator('code').inner_text().startswith('bm-v'),f'[{lang}] versão do site visível',pg.locator('code').inner_text())
    # 404 com atalhos
    pg.goto(B+'index.html#/nao-existe');pg.wait_for_timeout(1500);ok(pg.locator('#nfq').count()==1 and pg.locator('.emptyart .chip').count()>=5,f'[{lang}] 404 com busca e atalhos')
    # continuar de onde parei: abre uma ficha e volta ao início
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1500);pg.click('#blank');pg.wait_for_timeout(2500)
    pg.goto(B+'index.html#/');pg.wait_for_selector('#cont .rcard',timeout=15000)
    ok(pg.locator('#cont .rcard').count()==1 and pg.locator('#cont a.btn').count()==1,f'[{lang}] início mostra Continuar e a ficha recente')
    pg.evaluate("localStorage.removeItem('bm-recent');localStorage.removeItem('bm-wiz')");pg.goto(B+'index.html#/rolar');pg.goto(B+'index.html#/');pg.wait_for_timeout(2000)
    ok(pg.locator('#cont').count()==0,f'[{lang}] sem fichas recentes o bloco some')
    c.close()
  ok(not errs,'sem erros de página',errs[:2]);b.close()
# rotas com endereço real no Hosting: /fichas e /compendio/... caem no index.html, que leva à rota com #
import os
fb=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www','firebase.json')))
ok(all(any('fichas' in r['source'] and r['destination']=='/index.html' for r in h.get('rewrites',[])) for h in fb['hosting'] if h['site']!='bm-online-invitation'),'Hosting reescreve endereços reais nos dois domínios')
ok(any(h['site']=='bm-online-invitation' and h['redirects'][0]['destination'].endswith('/discord/') for h in fb['hosting']),'Endereço do convite leva à página do Discord')
# ficha em português: abre com a parte curta da tradução e recebe os textos longos em seguida
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':900});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-lang','pt');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Q',tier:'Low Sequence',path:'Sun'}))")
  reqs=[];pg.on('request',lambda r:reqs.append(r.url))
  def until(js,ms):
    for _ in range(ms//250):
      if pg.evaluate(js):return True
      pg.wait_for_timeout(250)
    return False
  pg.goto(B+'ficha.html#play');until("!document.documentElement.classList.contains('bm-ptwait')",20000)
  ok(not any(u.endswith('/data/i18n.json') for u in reqs),'ficha PT não baixa o i18n.json inteiro')
  ok(until("!!(window.BM_PT&&Object.keys(window.BM_PT.A).length>6000)",30000),'textos longos chegam depois e entram no dicionário')
  ok('Rolagens rápidas' in pg.evaluate("document.querySelector('main .card h2').textContent"),'ficha PT traduzida')
  ok(not errs,'ficha sem erros',errs[:2]);b.close()
