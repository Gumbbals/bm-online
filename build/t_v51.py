"""bm-v51: próxima sessão no início, lida do aparelho (sem Firebase)."""
from playwright.sync_api import sync_playwright
import time
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    t=int(time.time()*1000)+2*86400000;old=int(time.time()*1000)-5*86400000
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-next',JSON.stringify({{a1:{{n:'Mesa de Tingen',t:{t}}},a0:{{n:'Antiga',t:{old}}}}}))")
    pg.goto(B+'index.html');pg.wait_for_selector('.nxs',timeout=15000)
    tx=pg.locator('.nxs').inner_text()
    ok('Tingen' in tx and 'Antiga' not in tx,f'[{lang}] início mostra a próxima sessão futura',tx[:90])
    ok(pg.locator('.nxs a').get_attribute('href')=='#/campanha/a1',f'[{lang}] link para a campanha')
    ok(not pg.evaluate("[...document.scripts].some(s=>/firebase/i.test(s.src))") ,f'[{lang}] início sem Firebase')
    pg.close()
  # a página da campanha grava a data
  c=b.new_context();c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';");pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u_nx',displayName:'M',email:'m@t'}))")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1500)
  nx=int(time.time()*1000)+86400000
  cid=pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Datada','');await s.updateCampaign(id,{{next:{nx}}});return id}})()")
  pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(2500)
  m=pg.evaluate("JSON.parse(localStorage.getItem('bm-next')||'{}')")
  ok(cid in m and m[cid]['t']==nx,'lista de campanhas guarda a próxima sessão',m)
  ok(not errs,'sem erros',errs[:2]);b.close()
