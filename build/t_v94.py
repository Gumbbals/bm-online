"""bm-v94: estatística da sessão e vibração opcional."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,w in [('en','Rolls: 2'),('pt','Rolagens: 2')]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script("window.__vib=0;navigator.vibrate=()=>{window.__vib++;return true}")
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence'}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('.sstat',timeout=15000);pg.wait_for_timeout(300)
    ok(pg.locator('.sstat').get_attribute('open') is None,f'[{lang}] estatística escondida por padrão')
    pg.locator('[data-act="roll"]').first.click();pg.wait_for_timeout(200);ok(pg.evaluate("window.__vib")==0,f'[{lang}] sem vibração por padrão')
    pg.check('#vibck');pg.locator('[data-act="roll"]').first.click();pg.wait_for_timeout(300);ok(pg.evaluate("window.__vib")==1,f'[{lang}] vibra quando ligado')
    pg.locator('.sstat summary').click();pg.wait_for_timeout(400);ok(w in pg.locator('.sstat').inner_text(),f'[{lang}] conta as rolagens',pg.locator('.sstat').inner_text())
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
