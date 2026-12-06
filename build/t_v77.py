"""bm-v77: equipar arma do inventário."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[];pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("()=>{localStorage.clear();localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Ana',tier:'Low Sequence',path:'Fool',inv:[{n:'Rope',q:1,s:1},{n:'Rifle',q:1,s:2,w:3}]}))}")
  pg.goto(B+'ficha.html#gear');pg.wait_for_timeout(1200)
  ok(pg.locator('[data-equip]').count()==1,'só a arma tem Equipar')
  pg.click('[data-equip="1"]');pg.wait_for_timeout(300)
  ok(pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))._wi")==1 and pg.locator('[data-equip="1"]').get_attribute('aria-pressed')=='true','arma equipada')
  pg.goto(B+'ficha.html#play');pg.wait_for_timeout(1200)
  sel=pg.evaluate("(()=>{const s=[...document.querySelectorAll('select')].find(x=>[...x.options].some(o=>/Rifle/.test(o.textContent)));return s?s.options[s.selectedIndex].textContent:''})()")
  ok('Rifle' in sel,'ataque rápido usa a arma equipada',sel)
  ok(not errs,'sem erros',errs[:2]);b.close()
