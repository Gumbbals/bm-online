"""bm-v68: marcador de hora nas notas do Mestre."""
from playwright.sync_api import sync_playwright
import re
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context();c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u_ts',displayName:'M',email:'m@t'}))")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1200)
  cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createCampaign('Mesa Hora','')})()")
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('#ntts',timeout=15000);pg.wait_for_timeout(800)
  pg.fill('#nt','Abertura no cais');pg.click('#ntts');pg.keyboard.type('Emboscada');pg.wait_for_timeout(1500)
  v=pg.input_value('#nt');ok(re.search(r'Abertura no cais\n\[\d\d:\d\d\] Emboscada$',v) is not None,'hora inserida numa linha nova, cursor depois dela',v)
  pg.reload();pg.wait_for_selector('#nt',timeout=15000);pg.wait_for_timeout(1200);ok('Emboscada' in pg.input_value('#nt'),'nota salva')
  ok(not errs,'sem erros',errs[:2]);b.close()
