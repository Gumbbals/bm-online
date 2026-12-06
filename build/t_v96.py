"""bm-v96: barra de Sequências fixa no computador; 472 já mostrado no resumo."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[];pg=b.new_page(viewport={'width':1440,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
  pg.goto(B+'index.html#/compendio/caminhos/Fool/7');pg.wait_for_selector('#sq button',timeout=20000);pg.wait_for_timeout(800)
  pg.evaluate("scrollTo(0,1200)");pg.wait_for_timeout(300)
  t=pg.evaluate("document.querySelector('.sqbar').getBoundingClientRect().top");ok(50<t<90,'barra de Sequências fica sob o topo ao rolar',t)
  pg.click('#sq [data-s="5"]');pg.wait_for_timeout(500);ok('5' in pg.locator('#crumb li').last.inner_text(),'troca de Sequência pela barra fixa')
  pg.set_viewport_size({'width':390,'height':844});pg.wait_for_timeout(200)
  ok(pg.evaluate("getComputedStyle(document.querySelector('.sqbar')).position")!='sticky','no celular a barra não fica fixa')
  ok(not errs,'sem erros',errs[:2]);b.close()
