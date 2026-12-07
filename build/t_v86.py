"""bm-v86: menu fecha ao tocar fora; ícones com dica. (bm-v117: o menu de três traços vale de 641 a 1100 px; abaixo disso, barra inferior.)"""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[];pg=b.new_page(viewport={'width':800,'height':844});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
  pg.goto(B+'index.html#/fichas');pg.wait_for_selector('#menu',timeout=15000);pg.wait_for_timeout(800)
  pg.click('#menu');ok(pg.locator('#nav.open').count()==1,'menu abre')
  pg.mouse.click(200,700);pg.wait_for_timeout(200);ok(pg.locator('#nav.open').count()==0,'toque fora fecha')
  pg.click('#menu');pg.keyboard.press('Escape');pg.wait_for_timeout(200);ok(pg.locator('#nav.open').count()==0,'Esc fecha')
  n=pg.evaluate("[...document.querySelectorAll('button[aria-label]')].filter(b=>(!b.textContent.trim()||b.textContent.trim().length<=2)&&!b.title).length");ok(n==0,'botões só de ícone com dica',n)
  ok(not errs,'sem erros',errs[:2]);b.close()
