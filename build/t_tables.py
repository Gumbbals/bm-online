"""Compêndio → Tabelas: as 236 tabelas do Livro de Regras, PT e EN, com busca e filtro por capítulo."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,w,vp in [('pt','dificuldade',{'width':1200,'height':900}),('en','difficulty',{'width':360,'height':800})]:
    c=b.new_context(viewport=vp);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html#/compendio/tabelas');pg.wait_for_timeout(2500)
    n=pg.locator('details.tbx').count();ok(n==236,f'[{lang}] 236 tabelas do livro',n)
    pg.locator('details.tbx').first.locator('summary').click();pg.wait_for_timeout(300)
    ok(pg.locator('details.tbx').first.locator('table tr').count()>1,f'[{lang}] abrir uma tabela mostra as linhas')
    pg.fill('#tq',w);pg.wait_for_timeout(600);m=pg.locator('details.tbx').count()
    ok(0<m<236 and pg.locator('details.tbx table').count()==m,f'[{lang}] busca filtra e já abre as tabelas',m)
    pg.fill('#tq','');pg.select_option('#tc','8');pg.wait_for_timeout(400)
    ok(pg.locator('.tbch').count()==1 and pg.locator('details.tbx').count()==33,f'[{lang}] filtro por capítulo (cap. 8: 33 tabelas)',pg.locator('details.tbx').count())
    ok(pg.evaluate("document.documentElement.scrollWidth-innerWidth")<=0,f'[{lang}] sem rolagem horizontal')
    c.close()
  ok(not errs,'sem erros de página',errs[:2]);b.close()
