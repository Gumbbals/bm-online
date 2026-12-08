"""bm-v28: guias com as tabelas do Livro de Regras."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html#/guia');pg.wait_for_selector('.gcard',timeout=15000);ok(pg.locator('.gcard[href^="#/guia/"]').count()==11,f'[{lang}] onze guias (954 acrescentou Seu primeiro Mestre)')
    for k,n in [('pocao',4),('perda',6),('mestre',5),('altas',5),('ritual',5),('artefatos',6),('mundo',4),('ameacas',8),('seguranca',1),('troca',1)]:
      pg.goto(B+'index.html#/guia/'+k);pg.wait_for_selector('.gsec',timeout=15000)
      ok(pg.locator('.gsec').count()==n and pg.locator('.gsec table').count()==n,f'[{lang}] guia {k}: {n} tabelas do livro',pg.locator('.gsec').count())
    ok(('Sequência 3' in pg.locator('.head').text_content()) or ('Sequence 3' in pg.locator('.head').text_content()),f'[{lang}] troca de caminho cita a exceção do Senhor dos Mistérios')
    pg.close()
  ok(not errs,'sem erros de página',errs[:2]);b.close()
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
  pg.goto(B+'index.html#/compendio/caminhos/Sun/7');pg.wait_for_selector('#sum .sn',timeout=20000);pg.wait_for_timeout(500)
  pg.goto(B+'index.html#/');pg.wait_for_selector('#cont a[href*="caminhos/Sun/7"]',timeout=15000)
  ok(pg.locator('#cont a[href*="caminhos/Sun/7"]').count()==1,'início: continuar lendo o compêndio')
  ok(not errs,'sem erros',errs[:2]);b.close()
