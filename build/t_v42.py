"""bm-v41: ajuda contextual nas telas principais."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
  for r,h in [('#/compendio','#/guia'),('#/fichas','#/faq/lost')]:
    pg.goto(B+'index.html'+r);pg.wait_for_selector('a.help',timeout=15000)
    ok(pg.locator('a.help').first.get_attribute('href')==h and pg.locator('a.help').first.get_attribute('aria-label')=='Ajuda desta tela',f'{r}: ajuda leva a {h}')
  pg.goto(B+'index.html#/faq/lost');pg.wait_for_selector('#q-lost[open]',timeout=15000);ok(True,'pergunta da ajuda abre direto')
  ok(not errs,'sem erros',errs[:2]);b.close()
