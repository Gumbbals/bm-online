"""bm-v54: lembrete de pausa do modo sessão (desligado por padrão)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context();c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u_pz',displayName:'M',email:'m@t'}))")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1500)
  cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createCampaign('Mesa Pausa','')})()")
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('#sessb',timeout=15000);pg.click('#sessb');pg.wait_for_selector('#sepz')
  ok(pg.locator('#sepz').input_value()=='0','lembrete desligado por padrão')
  pg.select_option('#sepz','60');pg.wait_for_timeout(300)
  # simula 61 minutos de sessão
  pg.evaluate("(()=>{const k='bm-sess';const v=JSON.parse(sessionStorage.getItem(k));v.t0-=61*60000;v.lp=v.t0;sessionStorage.setItem(k,JSON.stringify(v));return 1})()")
  pg.reload();pg.wait_for_selector('#sepz',timeout=15000);pg.wait_for_timeout(1800)
  tx=pg.evaluate("(document.getElementById('toast')||{}).textContent||''")
  ok('pausa' in tx.lower(),'aviso de pausa depois do intervalo',tx[:80])
  ok(pg.locator('#sepz').input_value()=='60','escolha lembrada')
  ok(not errs,'sem erros',errs[:2]);b.close()
