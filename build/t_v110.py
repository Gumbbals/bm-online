"""bm-v110: alto contraste e fonte de leitura fácil (Atkinson Hyperlegible), guardados no aparelho."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
def lum(c):
  import re;r,g,b=[int(x)/255 for x in re.findall(r'\d+',c)[:3]];f=lambda v:v/12.92 if v<=.03928 else ((v+.055)/1.055)**2.4;return .2126*f(r)+.7152*f(g)+.0722*f(b)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,W in [('pt',('Alto contraste','Fonte de leitura fácil')),('en',('High contrast','Easy-reading font'))]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html#/faq');pg.wait_for_selector('#hcb',state='attached',timeout=15000);pg.wait_for_timeout(500)
    ok(W[0] in pg.locator('#hcb').text_content() and W[1] in pg.locator('#easyb').text_content(),f'[{lang}] botões no rodapé')
    c0=pg.evaluate("getComputedStyle(document.querySelector('.prose p, p')).color")
    pg.evaluate("document.getElementById('hcb').click()");pg.wait_for_timeout(200)
    c1=pg.evaluate("getComputedStyle(document.querySelector('.prose p, p')).color")
    ok(pg.evaluate("document.documentElement.classList.contains('hc')") and lum(c1)>=lum(c0),f'[{lang}] alto contraste clareia o texto',(c0,c1))
    pg.evaluate("document.getElementById('easyb').click()");pg.wait_for_timeout(600)
    ff=pg.evaluate("getComputedStyle(document.querySelector('.prose p, p')).fontFamily");ok('Atkinson' in ff,f'[{lang}] fonte de leitura fácil',ff)
    ok(pg.evaluate("document.fonts.check('16px \"Atkinson Hyperlegible\"')"),f'[{lang}] fonte carregada do próprio site')
    pg.reload();pg.wait_for_timeout(800)
    ok(pg.evaluate("['hc','easyf'].every(k=>document.documentElement.classList.contains(k))") and pg.locator('#hcb').get_attribute('aria-pressed')=='true',f'[{lang}] preferências guardadas ao recarregar')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# G abre o glossário (858), mas não dentro de um campo
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page()
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
  pg.goto(B+'index.html#/faq');pg.wait_for_timeout(1200);pg.keyboard.press('g');pg.wait_for_timeout(500)
  ok(pg.evaluate("location.hash")=='#/glossario','G abre o glossário')
  pg.goto(B+'index.html#/');pg.wait_for_timeout(1000);pg.keyboard.press('Control+k');pg.wait_for_timeout(300);pg.keyboard.type('g');pg.wait_for_timeout(300)
  ok(pg.evaluate("location.hash")=='#/','G digitado na busca não muda de página')
  b.close()
