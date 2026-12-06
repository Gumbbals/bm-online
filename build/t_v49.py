"""bm-v49: nota do Mestre por personagem no painel (Firebase falso)."""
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
  login('u_gmn','Mestre')
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Notas','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
  login('u_pn','Jogadora')
  sid=pg.evaluate(f"""(async()=>{{const s=await import('/js/store.js');const sid=await s.createSheet({{name:'Lane'}},{{sv:2,name:'Lane',path:'Moon',tier:'Low Sequence',attr:{{}},abil:{{}},bg:{{}}}},'cloud');const cid=await s.joinCampaign('{r['code']}');const cs=await s.myCampaigns();await s.attachSheet(sid,cs.find(x=>x.id===cid));return sid}})()""")
  login('u_gmn','Mestre')
  pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#cards .pn',timeout=15000)
  pg.locator(f'#cards .pn[data-pn="{sid}"]').fill('Devendo resposta sobre o pacto');pg.wait_for_timeout(2000)
  m=pg.evaluate(f"(JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{r['id']}/gm/pnotes']||{{}}).m")
  ok(m and m.get(sid)=='Devendo resposta sobre o pacto','nota guardada na área só do Mestre',m)
  pg.reload();pg.wait_for_selector('#cards .pn',timeout=15000);pg.wait_for_timeout(1500)
  ok(pg.locator(f'#cards .pn[data-pn="{sid}"]').input_value()=='Devendo resposta sobre o pacto','nota volta ao reabrir')
  ok(not errs,'sem erros',errs[:2]);b.close()
