"""bm-v106: sessão nº para os jogadores, NPC oculto na ordem, pausa da mesa, “é a sua vez” e status pronto."""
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
  login('u_sg','Mestre')
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Seis','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
  login('u_sp','Jogadora')
  sid=pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}');const id=await s.createSheet({{name:'Audrey Hall',path:'Visionary',seq:9,tier:'Low Sequence'}},{{sv:2,name:'Audrey Hall',path:'Visionary',tier:'Low Sequence'}},'cloud');return id}})()")
  pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#ms',timeout=15000);pg.select_option('#ms',sid);pg.wait_for_timeout(1200)
  login('u_sg','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('[data-att-add]',timeout=15000)
  pg.click('[data-att-add]');pg.wait_for_timeout(300);pg.click('[data-att-add]');pg.wait_for_timeout(1200)
  for n,i,h in [('Audrey Hall',9,False),('Espião',8,True),('Cultista',5,False)]:
    pg.click('[data-tadd]');pg.wait_for_timeout(150);k=pg.locator('.th').count()-1
    pg.fill(f'.th >> nth={k} >> [data-f="n"]',n);pg.fill(f'.th >> nth={k} >> [data-f="ini"]',str(i))
    if h:pg.check(f'[data-th="{k}"]')
  pg.click('[data-tsort]');pg.check('[data-tpub]');pg.wait_for_timeout(1300)
  login('u_sp','Jogadora');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('.ordp',timeout=15000);pg.wait_for_timeout(800)
  ok('Sessão nº 2' in pg.locator('#cnote').inner_text(),'jogadora vê o número da sessão',pg.locator('.clive').inner_text() if pg.locator('.clive').count() else '')
  li=pg.locator('.ordp li').all_inner_texts();ok(len(li)==2 and not any('Espião' in x for x in li),'NPC oculto não aparece para os jogadores',li)
  ok(pg.locator('.yourturn').count()==1,'“é a sua vez” para a dona da ficha da vez')
  pg.click('#rdy');pg.wait_for_timeout(1200);ok('Pronto para a sessão' in pg.locator('#feed').inner_text(),'status pronto aparece no registro da mesa')
  login('u_sg','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('[data-tpz]',timeout=15000)
  pg.click('[data-tnext]');pg.wait_for_timeout(300);pg.click('[data-tpz]');pg.wait_for_timeout(300);t0=pg.locator('.th.cur [data-f="n"]').input_value()
  pg.click('[data-tnext]');pg.wait_for_timeout(300);ok(pg.locator('.th.cur [data-f="n"]').input_value()==t0,'pausa congela a vez',t0);pg.wait_for_timeout(1200)
  login('u_sp','Jogadora');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('.ordp',timeout=15000);pg.wait_for_timeout(500)
  t=pg.locator('.ordp').inner_text();ok('Mesa em pausa' in t and 'Vez de' not in t,'jogadora vê a mesa em pausa',t[:60])
  ok(not errs,'sem erros',errs[:2]);b.close()
