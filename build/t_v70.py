"""bm-v70: origem dos Pontos de Transgressão."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,exp in [('en','Added by hand'),('pt','Acrescentado à mão')]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Fool',tier:'Low Sequence'}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_timeout(1500)
    btn=pg.locator('[data-st="trans"][data-d="1"]')
    n=btn.count()
    if not n:
      h=pg.evaluate("(()=>{const r=[...document.querySelectorAll('.row')].find(x=>/Transgress/.test(x.textContent));return r?r.innerHTML.slice(0,400):''})()");print('debug',h)
    btn.first.click();pg.wait_for_timeout(300)
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    ok(st.get('trans')==1 and st.get('trl',[{}])[0].get('w')=='Added by hand',f'[{lang}] origem guardada',st.get('trl'))
    pg.locator('details.trl summary').click();ok(exp in pg.locator('details.trl').inner_text(),f'[{lang}] origem mostrada e traduzida',pg.locator('details.trl').inner_text()[:80])
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
