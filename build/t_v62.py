"""bm-v62: números vitais fixos na faixa e destaque quando mudam."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['en','pt']:
    pg=b.new_page(viewport={'width':390,'height':844});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence',det:2,detT:2}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('.wound .box',timeout=15000);pg.wait_for_timeout(600)
    ok(not pg.locator('#vit').is_visible(),f'[{lang}] faixa sem números com o topo à vista')
    pg.evaluate("scrollTo(0,1200)");pg.wait_for_timeout(400)
    ok(pg.locator('#vit').is_visible(),f'[{lang}] números aparecem na faixa ao rolar')
    tx=pg.locator('#vit').inner_text();ok('Caio' in tx and ('Integrity' in tx if lang=='en' else 'Integridade' in tx),f'[{lang}] nome e Integridade na faixa',tx[:80])
    pg.locator('.wound .box').first.click();pg.wait_for_timeout(150)
    n=pg.locator('[data-v="int"].chg').count();ok(n>=1,f'[{lang}] destaque quando a Integridade muda',n)
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
