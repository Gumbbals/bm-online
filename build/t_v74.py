"""bm-v74: livro-caixa com data e motivo."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,lab in [('en','Ledger'),('pt','Livro-caixa')]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence',cash:2400}}))")
    pg.goto(B+'ficha.html#gear');pg.wait_for_selector('#amtw',timeout=15000)
    pg.fill('#amt','2');pg.select_option('#unit','240');pg.fill('#amtw','Revólver');pg.click('[data-act="spend"]');pg.wait_for_timeout(300)
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    ok(st['cash']==1920 and st['mny'][0]['v']==-480 and st['mny'][0]['w']=='Revólver',f'[{lang}] gasto lançado com motivo',st.get('mny'))
    pg.locator('details.trl summary',has_text=lab).click();ok('Revólver' in pg.locator('details.trl[open]').inner_text(),f'[{lang}] livro-caixa mostra o lançamento')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
