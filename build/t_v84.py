"""bm-v84: desligar todas as dicas."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[];pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt')")
  pg.goto(B+'index.html');pg.wait_for_selector('#notips',timeout=15000)
  if pg.locator('#tour').count():pg.keyboard.press('Escape')
  ok(pg.locator('.hintro').is_visible(),'dica visível por padrão')
  pg.wait_for_timeout(600)
  if pg.locator('#tour').count():pg.keyboard.press('Escape')
  pg.evaluate("document.getElementById('notips').click()");pg.wait_for_timeout(200)
  ok(not pg.locator('.hintro').is_visible(),'dicas somem')
  st=pg.evaluate("[localStorage.getItem('bm-notips'),localStorage.getItem('bm-tour-done'),localStorage.getItem('bm-tarot-seen')]");ok(st==['1','1','1'],'tour e tarô marcados como vistos',st)
  pg.reload();pg.wait_for_selector('#notips',timeout=15000);ok(not pg.locator('.hintro').is_visible() and pg.locator('#tour').count()==0,'continua desligado ao recarregar')
  pg.evaluate("document.getElementById('notips').click()");pg.wait_for_timeout(200);ok(pg.locator('.hintro').is_visible(),'religar')
  ok(not errs,'sem erros',errs[:2]);b.close()
