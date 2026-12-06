"""bm-v69: presença por sessão (só o Mestre)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context();c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt')")
  def login(uid,name):
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1200)
  login('u_at','Mestre')
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Presença','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
  for uid,nm in [('u_a1','Lane'),('u_a2','Liam')]:
    login(uid,nm);pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
  login('u_at','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('[data-att-add]',timeout=15000);pg.wait_for_timeout(800)
  pg.click('[data-att-add]');pg.wait_for_timeout(200)
  ok(pg.locator('.attf input[type=checkbox]').count()==2,'nova sessão lista os jogadores, todos marcados',pg.locator('.attf input:checked').count())
  pg.locator('.attf input[type=checkbox]').nth(1).uncheck();pg.wait_for_timeout(1200)
  ok('1 de 2' in pg.locator('.attf legend').first.inner_text(),'contagem de presença')
  pg.reload();pg.wait_for_selector('.attf',timeout=15000);pg.wait_for_timeout(800)
  ok(pg.locator('.attf input:checked').count()==1,'presença guardada')
  login('u_a1','Lane');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_timeout(2500);ok(pg.locator('#att').count()==0,'jogador não vê a presença')
  ok(not errs,'sem erros',errs[:2]);b.close()
