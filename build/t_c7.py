"""Campanha ponta a ponta (Firebase falso): Mestre cria, jogador entra com o código e vincula a ficha, Mestre vê a ficha e as rolagens."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':1280,'height':900})
  c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';try{localStorage.setItem('bm-tour-done','1')}catch(e){}")
  pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-lang','pt')")
  def login(uid,name):
    pg.goto(B+'robots.txt')
    pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@test'}}))")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(2000)
  login('u_gm','Mestre')
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa de Teste','');const cs=await s.myCampaigns();const c=cs.find(x=>x.id===id)||cs[0];return {id,code:c&&c.code}})()")
  ok(r['id'] and r['code'],'Mestre cria campanha com código',r)
  login('u_p1','Jogadora')
  r2=pg.evaluate(f"""(async()=>{{const s=await import('/js/store.js');const sid=await s.createSheet({{name:'Lane',dname:'Lane'}},{{sv:2,name:'Lane',path:'Moon',tier:'Low Sequence',attr:{{}},abil:{{}},bg:{{}}}},'cloud');
    const cid=await s.joinCampaign('{r['code']}');const cs=await s.myCampaigns();const camp=cs.find(x=>x.id===cid);await s.attachSheet(sid,camp);await s.addRoll(cid,'Percepção + Investigação: 7 3 9 vs 6 → 2 (Sucesso)','Lane');return {{sid,cid}}}})()""")
  ok(r2['cid']==r['id'],'jogadora entra pelo código e vincula a ficha',r2)
  login('u_gm','Mestre')
  pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_timeout(3500)
  t=pg.inner_text('main')
  ok('Lane' in t,'Mestre vê a ficha da jogadora na campanha')
  ok('Jogadora' in t,'Mestre vê a jogadora entre os membros')
  ok('Percepção + Investigação' in t,'rolagem aparece no registro da mesa')
  pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(2000);ok('Mesa de Teste' in pg.inner_text('main'),'campanha listada para o Mestre')
  ok(not errs,'sem erros',errs[:3])
  b.close()
