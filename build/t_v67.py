"""bm-v67: Digestão e Atuações pendentes no painel do Mestre."""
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
  login('u_dg','Mestre')
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Dig','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
  for uid,nm,dig,act in [('u_d1','Lane',100,[]),('u_d2','Liam',40,[{'t':'a','at':1,'ok':False},{'t':'b','at':2,'ok':True}])]:
    login(uid,nm)
    pg.evaluate(f"""(async()=>{{const s=await import('/js/store.js');const sid=await s.createSheet({{name:'{nm}',seq:9}},{{sv:2,name:'{nm}',path:'Moon',tier:'Low Sequence',dig:{dig},actl:{str(act).replace('False','false').replace('True','true')}}},'cloud');const cid=await s.joinCampaign('{r['code']}');const cs=await s.myCampaigns();await s.attachSheet(sid,cs.find(x=>x.id===cid))}})()""")
  login('u_dg','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#cards > .panel',timeout=15000);pg.wait_for_timeout(1200)
  tx=pg.locator('#cards').text_content()
  ok('Pronto para avançar' in tx,'personagem com 100 de Digestão aparece pronto',tx[:200])
  ok('Digestão 40/100' in tx,'Digestão parcial mostrada')
  ok('1 Atuação para conferir' in tx,'Atuações pendentes contadas')
  ok(not errs,'sem erros',errs[:2]);b.close()
