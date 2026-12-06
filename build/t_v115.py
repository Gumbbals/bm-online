"""bm-v115: atributos com dez pontos (vão até 10), bônus de Sequência à vista e teto marcado; subtítulo dos cartões no celular."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'C',path:'Fool',tier:'Mid Sequence'}}))")
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('.dots.d10',timeout=15000)
    ok(pg.locator('.dots.d10').count()==9 and all(n==10 for n in pg.evaluate("[...document.querySelectorAll('.dots.d10')].map(x=>x.children.length)")),f'[{lang}] nove atributos com dez pontos')
    st=pg.evaluate("(()=>{const r=[...document.querySelectorAll('.dots.d10')];return r.map(x=>[...x.querySelectorAll('i')].map(i=>i.className.trim()||'-').join(''))})()")
    ok(any('b' in s for s in st) and all('x' in s for s in st),f'[{lang}] bônus de Sequência e teto marcados',st[:3])
    pg.click('[data-dot="attr:Strength"][data-v="3"]');pg.wait_for_timeout(200)
    ok(pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).attr.Strength")==3,f'[{lang}] clicar define os pontos de criação')
    ok(pg.locator('[data-dot="attr:Strength"][data-v="6"]').is_disabled() and pg.locator('[data-dot="attr:Strength"][data-v="10"]').is_disabled(),f'[{lang}] acima do máximo de criação não dá para clicar')
    pg.close()
  pg=b.new_page(viewport={'width':360,'height':800})
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Mid Sequence'}))")
  pg.goto(B+'ficha.html#build');pg.wait_for_selector('.dots.d10',timeout=15000)
  ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  w=pg.evaluate("Math.min(...[...document.querySelectorAll('.card h2>.sm')].filter(x=>x.offsetParent).map(x=>x.getBoundingClientRect().width))");ok(w>200,'subtítulo dos cartões ocupa a linha no celular',w)
  ok(not errs,'sem erros',errs[:2]);b.close()
