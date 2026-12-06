"""bm-v92: cor estável por jogador na campanha."""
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
  login('u_pc','Mestre')
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Cor','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
  for uid,nm in [('u_p1','Lane'),('u_p2','Liam')]:
    login(uid,nm)
    pg.evaluate(f"""(async()=>{{const s=await import('/js/store.js');const sid=await s.createSheet({{name:'{nm}',seq:9}},{{sv:2,name:'{nm}',path:'Moon',tier:'Low Sequence'}},'cloud');const cid=await s.joinCampaign('{r['code']}');const cs=await s.myCampaigns();await s.attachSheet(sid,cs.find(x=>x.id===cid));await s.addRoll(cid,'Rolagem de {nm}','{nm}')}})()""")
  login('u_pc','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#cards > .panel',timeout=15000);pg.wait_for_timeout(1500)
  col=lambda sel:pg.evaluate(f"[...document.querySelectorAll('{sel}')].map(e=>e.style.getPropertyValue('--pc'))")
  mc=col('#mem .pc');cc=col('#cards > .pcb');fc=col('#feed .pc')
  ok(len(set(mc))==2 and set(mc)==set(cc),'mesma cor por jogador nos membros e no painel',(mc,cc))
  ok(set(fc)<=set(mc) and len(fc)>=2,'mesma cor no registro de rolagens',fc)
  ok(not errs,'sem erros',errs[:2]);b.close()
