"""bm-v56: modo leitura do compêndio."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    pg=b.new_page(viewport={'width':1400,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html#/compendio/caminhos/Fool/9');pg.wait_for_selector('[data-rfo]',timeout=20000);pg.wait_for_timeout(800)
    pg.click('[data-rfo]');pg.wait_for_timeout(300)
    ok(not pg.locator('header.top').is_visible(),f'[{lang}] topo escondido no modo leitura')
    w=pg.evaluate("document.getElementById('cards').getBoundingClientRect().width");ok(w<900,f'[{lang}] largura de leitura confortável',w)
    pg.reload();pg.wait_for_selector('[data-rfo]',timeout=20000);pg.wait_for_timeout(500)
    ok(pg.locator('[data-rfo]').get_attribute('aria-pressed')=='true',f'[{lang}] modo leitura lembrado')
    pg.goto(B+'index.html#/');pg.wait_for_timeout(800);ok(pg.locator('header.top').is_visible(),f'[{lang}] fora do compêndio o topo volta')
    pg.goto(B+'index.html#/compendio/caminhos/Fool/9');pg.wait_for_selector('[data-rfo]',timeout=20000);pg.click('[data-rfo]');pg.wait_for_timeout(300)
    ok(pg.locator('header.top').is_visible(),f'[{lang}] desligar volta o topo')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
