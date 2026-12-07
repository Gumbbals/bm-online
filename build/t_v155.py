"""bm-v137 e bm-v138: texto alternativo com descrição curta da cena nas artes que são conteúdo (821); as que enfeitam um nome continuam com alt vazio."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    pg.goto(B+'index.html#/compendio/caminhos/Fool');pg.wait_for_selector('.pw-art',timeout=15000)
    a=pg.locator('.pw-art').get_attribute('alt')
    ok(a==('Figura de cartola, rosto na sombra, sentada num trono em meio à névoa.' if lang=='pt' else 'A top-hatted figure, face in shadow, seated on a throne in the fog.'),T+' arte do Caminho no compêndio com descrição da cena (821)',a)
    pg.goto(B+'index.html#/creditos');pg.wait_for_selector('.credgrid img',timeout=15000)
    alts=pg.evaluate("[...document.querySelectorAll('.credgrid img')].map(i=>i.alt)")
    ok(len(alts)>=21 and all(len(x)>15 for x in alts),T+' créditos: todas as artes dos Caminhos descritas',len(alts))
    pg.goto(B+'index.html#/criar');pg.wait_for_timeout(800);pg.evaluate("localStorage.setItem('bm-wiz',JSON.stringify({step:1,d:{tier:'Low Sequence',path:'Fool',buy:0,det:1,detT:1}}))");pg.goto(B+'index.html#/fichas');pg.goto(B+'index.html#/criar');pg.wait_for_selector('.pcard img',timeout=15000)
    ok(pg.evaluate("[...document.querySelectorAll('.pcard img')].every(i=>i.alt==='')"),T+' na escolha do Caminho, a arte enfeita o botão com nome: alt vazio')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Itens 484 e 928: crédito sob a arte do Caminho e na ilustração da lista de campanhas vazia
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';");pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'u1',displayName:'A',email:'a@t'}}))")
    pg.goto(B+'index.html#/compendio/caminhos/Fool');pg.wait_for_selector('.pwfig .artcr',timeout=15000)
    t=pg.locator('.pwfig .artcr').text_content()
    ok('Qidian' in t and pg.locator('.pwfig .artcr').get_attribute('href')=='#/creditos',T+' arte do Caminho no topo com crédito (484)',t)
    pg.goto(B+'index.html#/compendio/caminhos/Paragon');pg.wait_for_selector('.pwfig .artcr',timeout=15000)
    ok(('autor a confirmar' if lang=='pt' else 'author to be confirmed') in pg.locator('.pwfig .artcr').text_content(),T+' a arte da comunidade diz que o autor está a confirmar')
    pg.goto(B+'index.html#/campanhas');pg.wait_for_selector('.empty2 .artcr',timeout=15000)
    ok(pg.locator('.empty2 img').get_attribute('alt')!='' and 'Qidian' in pg.locator('.empty2 .artcr').text_content(),T+' campanhas vazias: ilustração com descrição e crédito (928)')
    pg.set_viewport_size({'width':360,'height':800});pg.wait_for_timeout(200)
    ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),T+' 360 px sem rolagem lateral')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 320: símbolo do Caminho em cada habilidade de quem tem mais de um Caminho
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Ana',tier:'High Sequence',path:'Door',gain:2,perm:[{from:'Fool',to:'Door',at:3,ok:true,c:true}]}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('.abtx',timeout=15000,state='attached');pg.wait_for_timeout(1500)
  n=pg.locator('.u-my8-10 .rsym').count();h=pg.locator('h3 .rsym').count()
  ok(n>=5 and h>=2,'com dois Caminhos, cada habilidade e cada grupo levam o símbolo do Caminho (320)',(n,h))
  q=b.new_page();q.on('pageerror',lambda e:errs.append(str(e)));q.goto(B+'robots.txt');q.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'B',tier:'Low Sequence',path:'Sun'}))");q.goto(B+'ficha.html#play');q.wait_for_selector('.abtx',timeout=15000,state='attached');q.wait_for_timeout(800)
  ok(q.locator('.u-my8-10 .rsym').count()==0,'com um Caminho só, sem símbolo repetido')
  ok(not errs,'sem erros',errs[:2]);b.close()
