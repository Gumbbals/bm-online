"""bm-v154: galeria da campanha com crédito obrigatório, incluindo retratos de NPC (668, 655); mapa com marcadores (659)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
IMG='https://upload.wikimedia.org/x.png'
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    c.route('https://upload.wikimedia.org/**',lambda r:r.fulfill(status=200,content_type='image/svg+xml',body='<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10"/>'))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name,where='#/fichas'):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html'+where);pg.wait_for_timeout(900)
    login('u_gm','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    login('u_p1','Lane');pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#galbox',state='attached',timeout=15000)
    pg.evaluate("document.querySelector('#galbox').open=true");pg.fill('#galt','Azik');pg.fill('#galu',IMG+'?a');pg.click('#galf button[type=submit]');pg.wait_for_timeout(500)
    G=lambda:pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{r['id']}'].gal||[]")
    ok(len(G())==0,T+' sem crédito, a imagem não entra (655)')
    pg.fill('#galc','Artista X, Pixiv');pg.click('#galf button[type=submit]');pg.wait_for_timeout(800)
    ok(len(G())==1 and G()[0]['t']=='Azik' and G()[0]['c']=='Artista X, Pixiv',T+' com crédito, o retrato entra na galeria',G())
    pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.updateCampaign('{r['id']}',{{sceneImg:'{IMG}?b',sceneCr:'Fotógrafo Y',scene:'Cais de Tingen'}})}})()");pg.wait_for_timeout(1200)
    ok(len(G())==2 and G()[1]['c']=='Fotógrafo Y',T+' a imagem de cena com crédito entra sozinha (668)',G())
    login('u_p1','Lane','#/campanha/'+r['id']);pg.wait_for_selector('#galbox',state='attached',timeout=15000);pg.evaluate("document.querySelector('#galbox').open=true");pg.wait_for_timeout(500)
    tx=pg.locator('#galbox').inner_text()
    ok('Artista X, Pixiv' in tx and 'Fotógrafo Y' in tx and pg.locator('#galbox [data-grm]').count()==0 and pg.locator('#galf').count()==0,T+' o jogador vê a galeria com os créditos, sem editar')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# 659: mapa com marcadores
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    c.route('https://upload.wikimedia.org/**',lambda r:r.fulfill(status=200,content_type='image/svg+xml',body='<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300"><rect width="400" height="300" fill="#345"/></svg>'))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name,where='#/fichas'):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html'+where);pg.wait_for_timeout(900)
    login('u_gm','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    login('u_p1','Lane');pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
    pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_timeout(2000)
    ok(pg.locator('#mapbox').is_hidden() or pg.locator('#mapbox').count()==0,T+' sem mapa, o jogador não vê o bloco')
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#mapbox',state='attached',timeout=15000)
    pg.evaluate("document.querySelector('#mapbox').open=true");pg.fill('#mapu',IMG+'?m');pg.click('#mapf button[type=submit]');pg.wait_for_timeout(400)
    ok(pg.locator('.mapi').count()==0,T+' mapa sem crédito não entra')
    pg.fill('#mapc','Mapa de Backlund, fã-arte de Z');pg.click('#mapf button[type=submit]');pg.wait_for_selector('.mapi',timeout=5000);pg.wait_for_timeout(500)
    bx=pg.locator('.mapi').bounding_box();pg.mouse.click(bx['x']+bx['width']*.5,bx['y']+bx['height']*.25);pg.wait_for_selector('#mapn');pg.fill('#mapn','Catedral');pg.click('#mappf button[type=submit]');pg.wait_for_timeout(800)
    m=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{r['id']}'].map")
    ok(m and m['c'].startswith('Mapa de Backlund') and m['p'][0]['t']=='Catedral' and abs(m['p'][0]['x']-50)<2 and abs(m['p'][0]['y']-25)<2 and m['p'][0]['h'],T+' clicar marca o lugar onde clicou, oculto (659)',m and m['p'])
    login('u_p1','Lane','#/campanha/'+r['id']);pg.wait_for_selector('#mapbox',state='attached',timeout=15000);pg.evaluate("document.querySelector('#mapbox').open=true");pg.wait_for_timeout(400)
    ok('Catedral' not in pg.locator('#mapbox').inner_text(),T+' marcador oculto não aparece ao jogador')
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#mapbox',state='attached',timeout=15000);pg.evaluate("document.querySelector('#mapbox').open=true");pg.click('[data-mh="0"]');pg.wait_for_timeout(800)
    login('u_p1','Lane','#/campanha/'+r['id']);pg.wait_for_selector('#mapbox',state='attached',timeout=15000);pg.evaluate("document.querySelector('#mapbox').open=true");pg.wait_for_timeout(400)
    ok('Catedral' in pg.locator('#mapbox').inner_text() and 'Backlund' in pg.locator('#mapbox').inner_text(),T+' revelado, o jogador vê o marcador e o crédito')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# 537: itens e Artefatos revelados
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name,where='#/fichas'):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html'+where);pg.wait_for_timeout(900)
    login('u_gm','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    login('u_p1','Lane');pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}');const sid=await s.createSheet({{name:'Lane',path:'Fool',seq:9,seqName:'Seer',tier:'Low Sequence',sum:{{}}}},{{name:'Lane',path:'Fool'}});await s.attachSheet(sid,{{id:'{r['id']}',gm:'u_gm'}})}})()")
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#gvgo',state='attached',timeout=15000);pg.wait_for_timeout(1500)
    pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
    pg.select_option('#gvk','item');pg.fill('#gvv','0-08 Pena Antiga');pg.click('#gvgo');pg.wait_for_timeout(1000)
    login('u_p1','Lane','#/campanha/'+r['id']);pg.wait_for_selector('#revbox',state='attached',timeout=15000);pg.wait_for_timeout(500)
    pg.evaluate("document.querySelector('#revbox').open=true")
    ok('0-08 Pena Antiga' in pg.locator('#revbox').inner_text(),T+' a mesa vê a lista do que o Mestre já revelou (537)')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
