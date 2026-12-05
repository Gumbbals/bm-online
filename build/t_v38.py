"""bm-v37: página pública do Caminho pronta para imprimir."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  for path,lab in [('caminhos/paragon/','Imprimir este Caminho'),('en/pathways/fool/','Print this Pathway')]:
    pg.goto(B+path);pg.wait_for_timeout(800)
    ok(pg.locator('button',has_text=lab).count()==1,f'{path}: botão de imprimir')
    pg.emulate_media(media='print')
    ok(pg.evaluate("getComputedStyle(document.querySelector('header')).display")=='none' and pg.evaluate("getComputedStyle(document.body).backgroundColor") in ('rgb(255, 255, 255)',),f'{path}: impressão em papel branco, sem cabeçalho')
    pg.emulate_media(media='screen')
  ok(pg.evaluate("document.querySelector('.hero2 img')?.getAttribute('height')")=='451','arte com a proporção real')
  ok(not errs,'sem erros',errs[:2]);b.close()
