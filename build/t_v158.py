"""bm-v141: aviso numa linha quando a nuvem não responde com a internet ligada (851); some quando uma gravação volta a dar certo."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'u1',displayName:'A',email:'a@t'}}))")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(900)
    sid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createSheet({name:'K',seq:9},{sv:2,name:'K',path:'Fool',tier:'Low Sequence'},'cloud')})()")
    pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_selector('iframe.frame',timeout=15000);pg.wait_for_timeout(2500)
    ok(pg.locator('#cdown').count()==0,T+' sem problema, sem aviso')
    pg.evaluate("window.FAKE_DOWN=true")
    fr=pg.frame_locator('iframe.frame');fr.locator('#nm').fill('Klein');pg.wait_for_timeout(3500)
    t=pg.locator('#cdown').text_content() if pg.locator('#cdown').count() else ''
    ok(('não está respondendo' if lang=='pt' else 'not responding') in t,T+' nuvem fora do ar com internet ligada: aviso numa linha no topo (851)',t[:60])
    pg.evaluate("window.FAKE_DOWN=false");fr.locator('#nm').fill('Klein M');pg.wait_for_timeout(3500)
    ok(pg.locator('#cdown').count()==0,T+' quando a gravação volta a dar certo, o aviso some')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 215: duas fichas lado a lado para o Mestre
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1400,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name,where='#/fichas'):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html'+where);pg.wait_for_timeout(900)
    login('u_gm','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    for uid,nm,pth in (('u_p1','Lane','Moon'),('u_p2','Liam','Sun'),('u_p3','Hector','Fool')):
      login(uid,nm);pg.evaluate(f"""(async()=>{{const s=await import('/js/store.js');const sid=await s.createSheet({{name:'{nm}',seq:9}},{{sv:2,name:'{nm}',path:'{pth}',tier:'Low Sequence'}},'cloud');const cid=await s.joinCampaign('{r['code']}');const cs=await s.myCampaigns();await s.attachSheet(sid,cs.find(x=>x.id===cid))}})()""")
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('[data-cmp]',timeout=15000)
    ok(pg.locator('#cmpgo').is_hidden(),T+' o botão só aparece com duas marcadas')
    for i in range(3):pg.locator('[data-cmp]').nth(i).check()
    ok(pg.locator('[data-cmp]:checked').count()==2 and pg.locator('#cmpgo').is_visible(),T+' marcar uma terceira desmarca a mais antiga')
    pg.click('#cmpgo');pg.wait_for_selector('.sbs iframe.frame',timeout=15000);pg.wait_for_timeout(1500)
    ok(pg.locator('.sbs iframe.frame').count()==2 and pg.locator('.sbh').count()==2,T+' abre as duas fichas lado a lado (215)',pg.locator('.sbh').all_text_contents())
    bx=pg.evaluate("[...document.querySelectorAll('.sbsc')].map(e=>e.getBoundingClientRect().x)")
    ok(len(bx)==2 and bx[1]>bx[0]+300,T+' no computador, uma ao lado da outra',bx)
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 205: imprimir várias fichas da campanha de uma vez
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt')")
  def login(uid,name,where='#/fichas'):
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
    pg.goto(B+'index.html'+where);pg.wait_for_timeout(900)
  login('u_gm','Mestre')
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
  for uid,nm in (('u_p1','Lane'),('u_p2','Liam')):
    login(uid,nm);pg.evaluate(f"""(async()=>{{const s=await import('/js/store.js');const sid=await s.createSheet({{name:'{nm}',seq:9}},{{sv:2,name:'{nm}',path:'Moon',tier:'Low Sequence'}},'cloud');const cid=await s.joinCampaign('{r['code']}');const cs=await s.myCampaigns();await s.attachSheet(sid,cs.find(x=>x.id===cid))}})()""")
  login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#prtall:not([hidden])',timeout=15000)
  pg.click('#prtall');pg.wait_for_selector('#prgo:not([disabled])',timeout=20000);pg.wait_for_timeout(1500)
  hs=pg.evaluate("[...document.querySelectorAll('.prl iframe.frame')].map(f=>f.getBoundingClientRect().height)")
  ok(len(hs)==2 and min(hs)>600,'Imprimir todas abre as fichas na aba de impressão, cada uma com a altura inteira (205)',hs)
  ok(pg.frame_locator('.prl iframe.frame').first.locator('header').first.is_hidden(),'sem o cabeçalho da ficha dentro da impressão')
  pg.emulate_media(media='print');pg.wait_for_timeout(300)
  ok(pg.locator('header.top').is_hidden() and pg.locator('#prgo').is_hidden(),'na impressão, só as fichas (sem o topo do site nem o botão)')
  ok(not errs,'sem erros',errs[:2]);b.close()
