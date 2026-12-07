"""bm-v137: texto alternativo com descrição curta da cena nas artes que são conteúdo (821); as que enfeitam um nome continuam com alt vazio."""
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
