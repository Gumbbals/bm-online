"""bm-v65: apagar campanha exige digitar o nome."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context();c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u_dl',displayName:'M',email:'m@t'}))")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1500)
  cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createCampaign('Mesa de Tingen','')})()")
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('#dz',timeout=15000);pg.click('#dz')
  ok(pg.locator('#dy').is_disabled(),'botão de apagar travado até digitar o nome')
  pg.fill('#dcn','Mesa errada');ok(pg.locator('#dy').is_disabled(),'nome errado não libera')
  pg.fill('#dcn','mesa de tingen ');ok(not pg.locator('#dy').is_disabled(),'nome certo libera (sem diferenciar maiúsculas)')
  ok('fichas dos jogadores continuam' in pg.locator('#danger').inner_text(),'aviso de que as fichas ficam')
  pg.click('#dn');pg.wait_for_timeout(200);ok(pg.locator('#dz').count()==1,'cancelar volta ao botão')
  ok(not errs,'sem erros',errs[:2]);b.close()
