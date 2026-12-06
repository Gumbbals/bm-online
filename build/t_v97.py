"""bm-v97: Visão Espiritual com indicador."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,w in [('en','Spirit Vision · active'),('pt','Visão Espiritual · ativa')]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Fool',tier:'Low Sequence'}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="svis"]',timeout=15000);pg.click('[data-act="svis"]');pg.wait_for_timeout(300)
    ok(w in pg.locator('[data-act="svis"]').inner_text() or w.upper() in pg.locator('[data-act="svis"]').inner_text().upper(),f'[{lang}] indicador ativa',pg.locator('[data-act="svis"]').inner_text())
    ok(pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).svis") is True,f'[{lang}] estado salvo')
    pg.evaluate("scrollTo(0,1500)");pg.wait_for_timeout(300);ok(pg.locator('#vit .svtag').is_visible(),f'[{lang}] faixa fixa mostra a Visão ativa')
    pg.click('[data-act="svis"]');pg.wait_for_timeout(200);ok(pg.locator('#vit .svtag').count()==0,f'[{lang}] desligar')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
