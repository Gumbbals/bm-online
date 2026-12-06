"""bm-v63: registro de Atuações com data e aprovação do Mestre."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['en','pt']:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Fool',tier:'Low Sequence'}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('#actn',timeout=15000);pg.wait_for_timeout(500)
    ok(pg.locator('#actn').get_attribute('placeholder').startswith('e.g.' if lang=='en' else 'ex.:'),f'[{lang}] campo traduzido')
    pg.fill('#actn','Li a sorte na feira');pg.click('[data-act="addact"]');pg.wait_for_timeout(300)
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    ok(len(st.get('actl',[]))==1 and st['actl'][0]['t']=='Li a sorte na feira' and st['actl'][0]['at']>0,f'[{lang}] atuação registrada com data')
    pg.check('[data-actok="0"]');pg.wait_for_timeout(200)
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");ok(st['actl'][0]['ok'] is True,f'[{lang}] aprovação do Mestre guardada')
    pg.reload();pg.wait_for_selector('.actr',timeout=15000);ok(pg.locator('[data-actok="0"]').is_checked(),f'[{lang}] continua depois de recarregar')
    pg.click('[data-del="actl:0"]');pg.wait_for_timeout(200);ok(pg.locator('.actr').count()==0,f'[{lang}] remover')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
