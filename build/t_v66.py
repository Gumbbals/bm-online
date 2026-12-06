"""bm-v66: resumo da última sessão e Linhas e Véus, visíveis para os jogadores."""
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
  login('u_rg','Mestre')
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Segura','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
  pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#crc',timeout=15000)
  pg.fill('#crc','O grupo achou o diário do capitão.');pg.fill('#cli','violência contra crianças');pg.fill('#cve','tortura');pg.wait_for_timeout(1800)
  login('u_rp','Jogadora');pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
  pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('.recap',timeout=15000)
  ok('diário do capitão' in pg.locator('.recap').inner_text(),'jogadora vê o resumo da última sessão')
  tx=pg.locator('.lv').inner_text();ok('violência contra crianças' in tx and 'tortura' in tx,'jogadora vê Linhas e Véus')
  ok(pg.locator('#crc').count()==0,'jogadora não edita')
  ok(not errs,'sem erros',errs[:2]);b.close()
