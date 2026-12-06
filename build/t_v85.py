"""bm-v85: lembrete de Atuação no Interlúdio."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,none,some in [('en','No acting recorded','Actings recorded this session: 1'),('pt','Nenhuma Atuação registrada','Atuações registradas nesta sessão: 1')]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Fool',tier:'Low Sequence'}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="interlude"]',timeout=15000);pg.wait_for_timeout(400)
    pg.locator('[data-act="interlude"]').first.click();pg.wait_for_selector('#i_dg',timeout=5000);pg.wait_for_timeout(200)
    ok(none in pg.locator('body').inner_text(),f'[{lang}] pergunta quando não há Atuação')
    pg.click('[data-act="close"]');pg.fill('#actn','Li a sorte');pg.click('[data-act="addact"]');pg.wait_for_timeout(200)
    pg.locator('[data-act="interlude"]').first.click();pg.wait_for_selector('#i_dg',timeout=5000);pg.wait_for_timeout(200)
    ok(some in pg.locator('body').inner_text(),f'[{lang}] conta as Atuações da sessão')
    pg.click('[data-act="doint"]');pg.wait_for_timeout(300);pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
