"""bm-v50: busca e modo compacto no painel do Mestre (Firebase falso)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':1280,'height':900})
  c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt')")
  def login(uid,name):
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1500)
  login('u_gmc','Mestre')
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Busca','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
  for uid,nm in [('u_c1','Lane'),('u_c2','Liam')]:
    login(uid,nm)
    pg.evaluate(f"""(async()=>{{const s=await import('/js/store.js');const sid=await s.createSheet({{name:'{nm}'}},{{sv:2,name:'{nm}',path:'Moon',tier:'Low Sequence',attr:{{}},abil:{{}},bg:{{}}}},'cloud');const cid=await s.joinCampaign('{r['code']}');const cs=await s.myCampaigns();await s.attachSheet(sid,cs.find(x=>x.id===cid));return sid}})()""")
  login('u_gmc','Mestre')
  pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.updateCampaign('{r['id']}',{{wiki:[{{id:'w1',t:'Rua Narciso',x:'casa do Klein'}},{{id:'w2',t:'Catedral',x:'sede'}}]}})}})()")
  pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#cards > .panel',timeout=15000);pg.wait_for_timeout(1000)
  pg.fill('#cq','liam');pg.wait_for_timeout(300)
  ok(pg.locator('#cards > .panel:not([hidden])').count()==1 and 'Liam' in pg.locator('#cards > .panel:not([hidden])').text_content(),'busca filtra as fichas da mesa')
  pg.fill('#cq','klein');pg.wait_for_timeout(300)
  ok(pg.locator('.wlist li:not([hidden])').count()==1,'busca acha página da wiki pelo texto',pg.locator('.wlist li:not([hidden])').count())
  pg.fill('#cq','');pg.click('#ccmp');pg.wait_for_timeout(300)
  ok(pg.locator('#cards').get_attribute('class').find('compact')>=0 and not pg.locator('#cards .pn').first.is_visible(),'modo compacto esconde detalhes')
  pg.reload();pg.wait_for_selector('#ccmp',timeout=15000);ok(pg.locator('#ccmp').get_attribute('aria-pressed')=='true','modo compacto lembrado')
  ok(not errs,'sem erros',errs[:2]);b.close()
