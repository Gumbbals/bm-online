"""bm-v90: o Mestre trava a aba Construção das fichas da campanha durante a sessão (388)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1280,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt')")
  def login(uid,name):
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1200)
  login('u_lg','Mestre')
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Trava','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
  login('u_lp','Jogador')
  sid=pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}');return await s.createSheet({{name:'Leonard Mitchell',path:'Darkness',seq:9,tier:'Low Sequence'}},{{sv:2,name:'Leonard Mitchell',path:'Darkness',tier:'Low Sequence'}},'cloud')}})()")
  pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#ms',timeout=15000);pg.select_option('#ms',sid);pg.wait_for_timeout(1200)
  login('u_lg','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#clkb',timeout=15000)
  pg.check('#clkb');pg.wait_for_timeout(1500)
  login('u_lp','Jogador');pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_selector('iframe.frame',timeout=15000);pg.wait_for_timeout(3500)
  fr=pg.frame_locator('iframe.frame')
  t=fr.locator('.lockn').inner_text() if fr.locator('.lockn').count() else ''
  ok('Mestre travou' in t,'com a trava do Mestre, a Construção mostra o aviso',t)
  ok(fr.locator('#vbuild .dots button').first.is_disabled(),'e os pontos não podem ser mudados')
  login('u_lg','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#clkb',timeout=15000);pg.uncheck('#clkb');pg.wait_for_timeout(1500)
  login('u_lp','Jogador');pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_selector('iframe.frame',timeout=15000);pg.wait_for_timeout(3500)
  ok(fr.locator('.lockn').count()==0 and not fr.locator('#vbuild .dots button').first.is_disabled(),'sem a trava, a Construção volta ao normal')
  ok(not errs,'sem erros',errs[:2]);c.close();b.close()
