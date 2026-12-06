"""bm-v81: acessibilidade e roteiro."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html');pg.wait_for_selector('a[href="#/acessibilidade"]',timeout=15000);pg.click('a[href="#/acessibilidade"]')
    pg.wait_for_selector('article h2',timeout=15000)
    for _ in range(100):
      if pg.locator('article h2').count()==3 and pg.locator('article [data-discord]').count()==1:break
      pg.wait_for_timeout(100)
    ok(pg.locator('article h2').count()==3 and pg.locator('article [data-discord]').count()==1,f'[{lang}] página de acessibilidade com o que falta e como relatar')
    pg.goto(B+'index.html#/roteiro')
    # a rota pode ser desenhada de novo quando o login carrega; espera a tabela estável com as 10 linhas
    for _ in range(200):
      if pg.locator('table.lt tbody tr').count()==10:
        pg.wait_for_timeout(300)
        if pg.locator('table.lt tbody tr').count()==10:break
      pg.wait_for_timeout(100)
    ok(pg.locator('table.lt tbody tr').count()==10,f'[{lang}] roteiro com as 10 áreas',pg.locator('table.lt tbody tr').count())
    ok(('Guided creation' in pg.locator('tbody').inner_text()) if lang=='en' else ('Criação guiada' in pg.locator('tbody').inner_text()),f'[{lang}] áreas no idioma certo')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();e2=[];pg.on('pageerror',lambda e:e2.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt')")
  pg.goto(B+'index.html#/compendio/gerador');pg.wait_for_selector('#wxgo',timeout=20000)
  for _ in range(20):
    if pg.locator('#nml [data-nm]').count():break
    pg.wait_for_timeout(250)
  pg.click('#wxgo');pg.wait_for_timeout(200);ok(pg.locator('#wxo dd').count()==2,'clima e hora de Backlund sorteados')
  ok(not e2,'sem erros no gerador',e2[:2]);b.close()
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page()
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1')")
  pg.goto(B+'index.html');pg.wait_for_selector('.bkver',timeout=15000)
  ok('1.2' in pg.locator('.bkver').inner_text() and pg.locator('.bkver').get_attribute('href')=='#/erratas','versão dos livros no rodapé leva às Erratas');b.close()
