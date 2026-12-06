"""bm-v46: item guardado fora da carga."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[];pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("()=>{localStorage.clear();localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Ana',tier:'Low Sequence',path:'Fool',inv:[{n:'Rifle',q:1,s:2},{n:'Trunk',q:1,s:3}]}))}")
  pg.goto(B+'ficha.html#gear');pg.wait_for_selector('select[data-iv="inv:1:w"]',timeout=15000)
  h=lambda:pg.locator('h2:has-text("Load")').first.text_content()
  before=h();pg.select_option('select[data-iv="inv:1:w"]','home');pg.wait_for_timeout(500);after=h()
  ok(' 5 of ' in before and ' 2 of ' in after,'item guardado sai da carga',(before,after))
  ok(pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).inv[1].w")=='home' and pg.locator('input[data-iv="inv:1:n"]').count()==1,'continua na lista')
  ok(not errs,'sem erros',errs[:2]);b.close()
