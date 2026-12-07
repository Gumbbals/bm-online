"""bm-v108: marca d'água do Caminho na ficha, desligável (212)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Sun',tier:'Low Sequence'}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('#wmk svg',timeout=15000)
  ok(pg.get_attribute('#wmk','data-p')=='Sun','marca d’água do Caminho do Sol')
  ok(pg.evaluate("getComputedStyle(document.getElementById('wmk')).pointerEvents")=='none','não atrapalha cliques')
  pg.uncheck('#wmck');pg.wait_for_timeout(200);ok(pg.locator('#wmk').count()==0,'desligar tira a marca')
  pg.reload();pg.wait_for_timeout(1500);ok(pg.locator('#wmk').count()==0,'a escolha fica salva no aparelho')
  pg.emulate_media(media='print')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 148: retrato com moldura e símbolo
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  px='data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=='
  pg.goto(B+'robots.txt');pg.evaluate("p=>{localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Moon',tier:'Low Sequence',ico:p}))}",px)
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('#avb .avsym svg',timeout=15000)
  ok(pg.locator('#avb.has').count()==1,'retrato com moldura e o símbolo do Caminho no canto')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 138: campo de marcas e mudanças
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Moon',tier:'Low Sequence'}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('#mkt',timeout=15000);pg.fill('#mkt','Olhos dourados desde a Semelhança 6');pg.wait_for_timeout(800)
  ok(pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).mkt")=='Olhos dourados desde a Semelhança 6','marcas físicas guardadas na ficha')
  ok(not errs,'sem erros',errs[:2]);b.close()
