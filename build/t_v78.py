"""bm-v78: treino de regras."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html#/guia');pg.wait_for_selector('a[href="#/treino"]',timeout=15000);pg.click('a[href="#/treino"]')
    pg.wait_for_selector('.quiz li',timeout=15000)
    for _ in range(40):
      if pg.locator('.quiz li').count()==10:break
      pg.wait_for_timeout(250)
    ok(pg.locator('.quiz li').count()==10,f'[{lang}] dez perguntas')
    pg.click('[data-q="0"][data-o="1"]');ok(pg.locator('.quiz li').first.locator('.qe').count()==1 and pg.locator('[data-q="0"].qok').count()==1,f'[{lang}] resposta certa explicada')
    pg.click('[data-q="1"][data-o="0"]');ok(pg.locator('[data-q="1"].qno').count()==1 and pg.locator('[data-q="1"].qok').count()==1,f'[{lang}] resposta errada mostra a certa')
    for k in range(2,10):pg.click(f'[data-q="{k}"][data-o="0"]')
    ok(pg.locator('.qs').count()==1,f'[{lang}] placar no fim',pg.locator('.qs').inner_text() if pg.locator('.qs').count() else '')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
