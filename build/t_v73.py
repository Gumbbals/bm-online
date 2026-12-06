"""bm-v73: origem dos itens do inventário."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,ph in [('en','Where it came from'),('pt','De onde veio')]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    inv=[{'n':'Item %d'%i,'q':1,'s':1} for i in range(13)]
    import json
    pg.goto(B+'robots.txt');pg.evaluate("s=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',s[0]);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Caio',path:'Sun',tier:'Low Sequence',inv:s[1]}))}",[lang,inv])
    pg.goto(B+'ficha.html#gear');pg.wait_for_selector('.invo',timeout=15000);pg.wait_for_timeout(400)
    ok(pg.locator('.invo').first.get_attribute('placeholder').startswith(ph),f'[{lang}] campo de origem traduzido')
    pg.locator('.invo').nth(3).fill('porão da Rua Ironcross');pg.wait_for_timeout(300)
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");ok(st['inv'][3].get('o')=='porão da Rua Ironcross',f'[{lang}] origem salva')
    pg.fill('#invq','ironcross');pg.wait_for_timeout(300)
    ok(pg.locator('.invr:not([hidden])').count()==1,f'[{lang}] busca acha pela origem',pg.locator('.invr:not([hidden])').count())
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
