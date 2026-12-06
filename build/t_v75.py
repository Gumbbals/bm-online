"""bm-v75: arma carregada conta na carga; item guardado não vira arma; ficha antiga com w:'home' migra."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[];pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("()=>{localStorage.clear();localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Ana',tier:'Low Sequence',path:'Fool',inv:[{n:'Rifle',q:1,s:2,w:3},{n:'Trunk',q:1,s:3,w:'home'}]}))}")
  pg.goto(B+'ficha.html#gear');pg.wait_for_selector('select[data-iv="inv:1:st"]',timeout=15000);pg.wait_for_timeout(400)
  st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).inv")
  ok(st[1].get('st')==1 and 'w' not in st[1] and st[0].get('w')==3,'ficha antiga migrada: baú guardado, arma intacta',st)
  ok(' 2 of ' in pg.locator('h2:has-text("Load")').first.text_content(),'arma carregada conta na carga, baú guardado não',pg.locator('h2:has-text("Load")').first.text_content())
  ok(pg.locator('select[data-iv="inv:0:st"]').input_value()=='','arma aparece como carregada')
  pg.goto(B+'ficha.html#play');pg.wait_for_timeout(1200)
  opts=pg.evaluate("[...document.querySelectorAll('select')].flatMap(s=>[...s.options].map(o=>o.textContent)).join('|')")
  ok('Trunk' not in opts,'baú guardado não aparece como arma')
  ok(not errs,'sem erros',errs[:2]);b.close()
