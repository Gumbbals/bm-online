"""bm-v112: cartões das habilidades da Sequência atual para imprimir (63 × 88 mm), com opção de imprimir só eles."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,W in [('en','Ability cards'),('pt','Cartões de habilidade')]:
    pg=b.new_page(viewport={'width':1000,'height':1300});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Fool',tier:'Low Sequence'}}))")
    pg.goto(B+'ficha.html#print');pg.wait_for_selector('[data-ck="_pcards"]',timeout=15000)
    ok(pg.locator('.pcard').count()==0 and not pg.locator('[data-ck="_ponly"]').is_enabled(),f'[{lang}] cartões desligados por padrão')
    ok(W in pg.locator('[data-ck="_pcards"]').locator('xpath=..').inner_text(),f'[{lang}] opção traduzida')
    pg.check('[data-ck="_pcards"]');pg.wait_for_timeout(300);n=pg.locator('.pcard').count();ok(n>=5,f'[{lang}] um cartão por habilidade',n)
    pg.emulate_media(media='print');pg.wait_for_timeout(200)
    bx=pg.locator('.pcard').first.bounding_box();ok(abs(bx['width']-238)<3 and bx['height']>=330,f'[{lang}] tamanho de baralho na impressão',bx)
    over=pg.evaluate("[...document.querySelectorAll('.pct')].some(e=>e.scrollHeight>e.clientHeight+1)");ok(not over,f'[{lang}] nenhum texto cortado')
    ok(pg.locator('.pv').is_visible(),f'[{lang}] ficha continua impressa junto')
    pg.emulate_media(media='screen');pg.check('[data-ck="_ponly"]');pg.wait_for_timeout(300);pg.emulate_media(media='print');pg.wait_for_timeout(200)
    ok(not pg.locator('.pv').is_visible() and pg.locator('.pcard').first.is_visible(),f'[{lang}] “só os cartões” esconde a ficha na impressão')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
