"""bm-v151: orçamento do encontro pelo Livro de Regras, cap. 10, Calibrando a dificuldade (652); ações declaradas antes da rolagem (681)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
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
    for u,n in (('u_p1','Lane'),('u_p2','Ana')):
      login(u,n);pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}');const sid=await s.createSheet({{name:'{n}',path:'Fool',seq:7,seqName:'Magician',tier:'Mid Sequence',sum:{{}}}},{{name:'{n}',path:'Fool'}});await s.attachSheet(sid,{{id:'{r['id']}',gm:'u_gm'}})}})()")
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('[data-tadd]',timeout=15000);pg.wait_for_timeout(1500)
    for i in range(3):pg.click('[data-tadd]');pg.wait_for_timeout(150)
    for i,(nm,sq) in enumerate((('Capanga','M'),('Oficial','9'),('Feiticeiro','5'))):
      pg.fill(f'.th input[data-f="n"][data-i="{i}"]',nm);pg.select_option(f'.th select[data-f="sq"][data-i="{i}"]',sq);pg.wait_for_timeout(100)
    tx=pg.locator('#thbud').inner_text()
    # 2 jogadores na Seq. 7: 2×4=8 pontos; em cena 1+2+6=9 → entre 1× e 1,5× → Mortal
    ok('8' in tx and '9' in tx and ('Mortal' in tx if lang=='pt' else 'Deadly' in tx),T+' orçamento: 2 jogadores na Seq. 7 = 8 pontos; 9 em cena = Mortal (652)',tx)
    ok(('cap. 10' in tx if lang=='pt' else 'ch. 10' in tx),T+' cita o capítulo')
    pg.select_option('.th select[data-f="sq"][data-i="2"]','');pg.wait_for_timeout(200);tx=pg.locator('#thbud').inner_text()
    ok(('Fácil' in tx if lang=='pt' else 'Easy' in tx) and ('1 sem' in tx if lang=='pt' else '1 without' in tx),T+' sem Sequência marcada, a ameaça não conta e o aviso diz',tx[-80:])
    pg.wait_for_timeout(1200);login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('.th select[data-f="sq"]',timeout=15000);pg.wait_for_timeout(800)
    ok(pg.evaluate("document.querySelector('.th select[data-f=\"sq\"][data-i=\"1\"]').value")=='9',T+' a Sequência marcada fica salva')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 681: ações declaradas antes da rolagem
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
    for u,n in (('u_p1','Lane'),('u_p2','Ana')):
      login(u,n);pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
    login('u_p1','Lane','#/campanha/'+r['id']);pg.wait_for_timeout(1500)
    ok(pg.locator('#actt').count()==0,T+' sem ordem de iniciativa, não aparece a declaração')
    login('u_gm','Mestre');pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.updateCampaign('{r['id']}',{{ord:{{r:1,t:0,p:false,l:[{{n:'Ana',i:15}},{{n:'Cultista',i:12}},{{n:'Lane',i:9}}]}}}})}})()")
    for u,n,a in (('u_p1','Lane','Atiro no cultista'),('u_p2','Ana','Corro para a porta')):
      login(u,n,'#/campanha/'+r['id']);pg.wait_for_selector('#actt',timeout=15000);pg.fill('#actt',a);pg.click('#actf button[type=submit]');pg.wait_for_timeout(700)
    ok('Corro para a porta' in pg.locator('#actbox').inner_text(),T+' o jogador vê a própria ação declarada (681)')
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#actbox ol li',timeout=15000)
    li=pg.locator('#actbox ol li').all_inner_texts()
    ok(len(li)==2 and li[0].startswith('Ana') and li[1].startswith('Lane'),T+' o Mestre vê a fila na ordem de iniciativa',li)
    pg.click('#actclr');pg.wait_for_timeout(800)
    ok(pg.locator('#actbox ol li').count()==0,T+' e limpa ao virar a rodada')
    logs=[v.get('w') for k,v in pg.evaluate("JSON.parse(localStorage.getItem('FAKEFB')||'{}')").items() if k.startswith(f"campaigns/{r['id']}/log/")]
    ok('members' not in logs,T+' declarar ação não enche o registro de mudanças',logs)
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
