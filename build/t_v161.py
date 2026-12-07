"""bm-v146: o Mestre mostra uma imagem de cena para todos (675), com crédito."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    c.route('https://example.org/**',lambda r:r.fulfill(status=200,content_type='image/svg+xml',body='<svg xmlns="http://www.w3.org/2000/svg" width="40" height="20"/>'))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name,where='#/fichas'):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html'+where);pg.wait_for_timeout(900)
    login('u_gm','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    login('u_p1','Lane');pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#csi',state='attached',timeout=15000)
    pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
    pg.fill('#csc','Cais de Backlund');pg.fill('#csi','javascript:alert(1)');pg.wait_for_timeout(1500)
    ok(not pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{r['id']}'].sceneImg"),T+' link que não é https não vira imagem')
    pg.fill('#csi','https://example.org/cais.png');pg.fill('#csic','Ana Ilustra');pg.wait_for_timeout(1800)
    login('u_p1','Lane','#/campanha/'+r['id']);pg.wait_for_selector('.scimg img',timeout=15000)
    a=pg.locator('.scimg img').get_attribute('alt');cap=pg.locator('.scimg figcaption').text_content()
    ok('Cais de Backlund' in a and 'Ana Ilustra' in cap,T+' os jogadores veem a imagem da cena, com descrição e crédito (675)',(a,cap))
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 708: documento agendado para o começo da próxima sessão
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
    login('u_p1','Lane');pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#chnx',state='attached',timeout=15000)
    pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
    pg.fill('#cht','Carta da viúva');pg.fill('#chd','Encontre-me no cais à meia-noite.');pg.check('#chnx');pg.wait_for_timeout(1800)
    C=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{r['id']}']")
    ok(C.get('handNext') is True and not C.get('handOn'),T+' agendado: ainda escondido dos jogadores (708)')
    login('u_p1','Lane','#/campanha/'+r['id']);pg.wait_for_selector('#cnote',state='attached',timeout=15000);pg.wait_for_timeout(800)
    ok(pg.locator('.handout').count()==0,T+' o jogador ainda não vê o documento')
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('[data-att-add]',timeout=15000);pg.click('[data-att-add]');pg.wait_for_timeout(1500)
    C=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{r['id']}']")
    ok(C.get('handOn') is True and not C.get('handNext'),T+' ao marcar Nova sessão, o documento é revelado')
    login('u_p1','Lane','#/campanha/'+r['id']);pg.wait_for_selector('.handout',timeout=15000)
    ok('Carta da viúva' in pg.locator('.handout').text_content(),T+' e o jogador passa a ver')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 707: fila de avanços pendentes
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
    for uid,nm,dig in (('u_p1','Lane',100),('u_p2','Liam',40)):
      login(uid,nm);pg.evaluate(f"""(async()=>{{const s=await import('/js/store.js');const sid=await s.createSheet({{name:'{nm}',seq:9}},{{sv:2,name:'{nm}',path:'Moon',tier:'Low Sequence',dig:{dig}}},'cloud');const cid=await s.joinCampaign('{r['code']}');const cs=await s.myCampaigns();await s.attachSheet(sid,cs.find(x=>x.id===cid))}})()""")
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#advq [data-adv]',timeout=15000)
    t=pg.locator('#advq').text_content()
    ok('Lane' in t and 'Liam' not in t and '8' in t,T+' só quem digeriu a poção entra na fila de avanços (707)',t)
    pg.click('#advq [data-adv]');pg.wait_for_timeout(1200)
    ok(pg.locator('#advq [data-adv]').count()==0,T+' aprovado, sai da fila')
    G=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{r['id']}'].give['u_p1']")
    ok(G and ('Sequência 8' in G[-1]['v'] or 'Sequence 8' in G[-1]['v']),T+' o jogador recebe o aviso de que pode beber a poção',G[-1]['v'] if G else None)
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
