"""bm-v52: arquivar e reabrir campanha (Firebase falso)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context();c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u_ar',displayName:'M',email:'m@t'}))")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1500)
  ids=pg.evaluate("(async()=>{const s=await import('/js/store.js');const a=await s.createCampaign('Mesa Ativa','');const b=await s.createCampaign('Mesa Encerrada','');return [a,b]})()")
  pg.goto(B+'index.html#/campanha/'+ids[1]);pg.wait_for_selector('#darc',timeout=15000)
  pg.click('#darc');pg.wait_for_timeout(800)
  ok(pg.locator('.carc').count()==1,'aviso de campanha arquivada')
  ok(pg.locator('#darc').text_content().startswith('Reabrir'),'botão vira Reabrir')
  pg.goto(B+'index.html#/campanhas');pg.wait_for_selector('.arcd',timeout=15000)
  ok(pg.locator('.arcd .sc').count()==1 and 'Encerrada' in pg.locator('.arcd').text_content(),'arquivada vai para o bloco Arquivadas')
  ok('Mesa Ativa' in pg.locator('.grid').first.inner_text(),'ativa continua na lista principal')
  pg.goto(B+'index.html#/campanha/'+ids[1]);pg.wait_for_selector('#darc',timeout=15000);pg.click('#darc');pg.wait_for_timeout(800)
  ok(pg.locator('.carc').count()==0,'reabrir tira o aviso')
  ok(not errs,'sem erros',errs[:2]);b.close()
