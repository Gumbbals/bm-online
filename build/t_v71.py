"""bm-v71: motivo de cada descida na Escada."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['en','pt']:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Fool',tier:'Low Sequence',trans:9}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_timeout(1500)
    pg.locator('[data-st="trans"][data-d="1"]').first.click();pg.wait_for_timeout(300)
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    ok(st.get('rung')==1 and st.get('rgl') and '10 Transgression' in st['rgl'][0]['w'],f'[{lang}] descida por 10 Pontos de Transgressão registrada com o motivo',st.get('rgl'))
    pg.select_option('select[data-rs2="rung"]','2');pg.wait_for_timeout(300)
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");ok(st['rgl'][0]['w']=='Changed by hand' and st['rgl'][0]['r']==2,f'[{lang}] descida à mão registrada')
    pg.locator('details.trl summary',has_text='Why' if lang=='en' else 'Por que').click()
    ok(len(pg.locator('details.trl[open] div').all())>=2,f'[{lang}] lista visível')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
