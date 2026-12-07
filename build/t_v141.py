"""bm-v112: Livro de Regras inteiro no compêndio, com selo do capítulo, link por seção, exemplos recolhidos e busca no capítulo (534, 505, 506, 32, 910)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    pg.goto(B+'index.html#/compendio/regras/6');pg.wait_for_selector('.rbc h2',timeout=20000)
    ok(pg.locator('.nptoc li').count()==12,T+' doze partes no sumário')
    h=pg.locator('.rbc h2').inner_text();ok(('MYSTICISM' in h) if lang=='en' else ('MISTICISMO' in h),T+' capítulo 6',h)
    ok(pg.locator('.rbin li').count()>=5,T+' “neste capítulo” lista as seções')
    ok(pg.locator('.rbch').first.inner_text().endswith(('Ch. 6','Cap. 6')),T+' cada seção tem o selo do capítulo',pg.locator('.rbch').first.inner_text())
    pg.locator('.rbin a').nth(1).click();pg.wait_for_timeout(1200)
    ok('/compendio/regras/6/s-' in pg.url,T+' link direto da seção',pg.url)
    ok(pg.locator('details.rbex').count()>=1 and not pg.locator('details.rbex').first.get_attribute('open'),T+' exemplos de mesa recolhidos')
    pg.fill('.rbq','convergence' if lang=='en' else 'convergência');pg.wait_for_timeout(500)
    ok(pg.locator('.rbn').inner_text()[:1].isdigit(),T+' busca dentro do capítulo',pg.locator('.rbn').inner_text())
    w=pg.evaluate("(()=>{const a=document.querySelector('.rbc'),p=document.createElement('span');p.style.cssText='display:block;width:75ch;position:absolute;visibility:hidden';a.append(p);const r=[a.getBoundingClientRect().width,p.getBoundingClientRect().width];p.remove();return r})()");ok(w[0]<=w[1]+1,T+' largura de leitura limitada (75ch)',w)
    pg.set_viewport_size({'width':360,'height':800});pg.wait_for_timeout(200);ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),T+' 360 px sem rolagem lateral')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# busca global acha seções do Livro de Regras
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt')")
  pg.goto(B+'index.html#/');pg.wait_for_timeout(1200);pg.keyboard.press('Control+k');pg.wait_for_timeout(400)
  pg.keyboard.type('Lei da Convergência');pg.wait_for_timeout(1500)
  t=pg.evaluate("document.body.innerText");ok('Livro de Regras' in t,'grupo Livro de Regras na busca')
  link=pg.locator('a[href^="#/compendio/regras/6/s-lei-da-convergencia"]')
  ok(link.count()>=1,'leva à seção certa do capítulo 6',link.count())
  if link.count():link.first.click();pg.wait_for_timeout(1500);ok(pg.evaluate("document.activeElement&&document.activeElement.id")=='s-lei-da-convergencia','abre a seção com foco')
  ok(not errs,'sem erros',errs[:2]);b.close()
