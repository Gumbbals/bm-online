"""bm-v58: blocos recolhíveis na ficha."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['en','pt']:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence'}}))")
    pg.goto(B+'ficha.html#journal');pg.wait_for_selector('#vjournal .card>h2 .fold',timeout=15000);pg.wait_for_timeout(600)
    n=pg.locator('#vjournal .card>h2 .fold').count();ok(n>=2,f'[{lang}] botão de recolher em cada bloco',n)
    lab=pg.locator('#vjournal .card>h2 .fold').first.get_attribute('aria-label');ok(lab==('Collapse block' if lang=='en' else 'Recolher bloco'),f'[{lang}] rótulo traduzido',lab)
    first=pg.locator('#vjournal .card').first
    pg.locator('#vjournal .card>h2 .fold').first.click();pg.wait_for_timeout(200)
    ok('folded' in first.get_attribute('class'),f'[{lang}] bloco recolhido')
    pg.reload();pg.wait_for_selector('#vjournal .card>h2 .fold',timeout=15000);pg.wait_for_timeout(400)
    ok('folded' in pg.locator('#vjournal .card').first.get_attribute('class'),f'[{lang}] recolhido continua depois de recarregar')
    pg.locator('#vjournal .card>h2 .fold').first.click();pg.wait_for_timeout(200)
    ok('folded' not in pg.locator('#vjournal .card').first.get_attribute('class'),f'[{lang}] expandir de novo')
    pg.goto(B+'ficha.html#play');pg.wait_for_timeout(1200);ok(pg.locator('#vplay .card.folded').count()==0,f'[{lang}] nada recolhido por padrão')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
