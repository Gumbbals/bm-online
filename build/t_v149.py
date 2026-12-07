"""bm-v131: convite com validade, limite e aprovação do Mestre (605, 606). As regras do Firestore que garantem isso são testadas no emulador (build/rules_test)."""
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
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa de Tingen','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#invbox #ivf',timeout=15000)
    pg.select_option('#ive','1');pg.check('#iva');pg.fill('#ivm','4');pg.click('#ivf button[type=submit]');pg.wait_for_timeout(500)
    cd=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['codes/{r['code']}']")
    ok(cd.get('ap') is True and cd.get('max')==4 and cd.get('exp',0)>0 and cd.get('cn')=='Mesa de Tingen',T+' Mestre define validade de 24 h, limite 4 e aprovação no convite (605, 606)',cd)
    ok(('Vale até' if lang=='pt' else 'Valid until') in pg.locator('#ivs').text_content(),T+' mostra até quando o convite vale')
    login('u_p1','Lane','#/campanhas');pg.fill('#jc',r['code']);pg.click('#fj button[type=submit]');pg.wait_for_selector('.pendc',timeout=8000)
    t=pg.locator('.pendc').text_content()
    ok('Mesa de Tingen' in t and ('Aguardando aprovação' if lang=='pt' else 'Waiting for the GM') in t,T+' com aprovação, a pessoa vê o pedido pendente, sem entrar',t)
    m=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{r['id']}'].members||{{}}")
    ok('u_p1' not in m,T+' o pedido não põe a pessoa em members')
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#ivrq [data-ivy]',timeout=15000)
    ok('Lane' in pg.locator('#ivrq').text_content(),T+' o Mestre vê o pedido')
    pg.click('#ivrq [data-ivy]');pg.wait_for_timeout(800)
    m=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{r['id']}'].members||{{}}")
    ok('u_p1' in m and pg.locator('#ivrq [data-ivy]').count()==0,T+' aprovar põe a pessoa na mesa e tira o pedido')
    login('u_p1','Lane','#/campanhas');pg.wait_for_timeout(600)
    ok(pg.locator('.pendc').count()==0 and pg.locator(f'a[href="#/campanha/{r["id"]}"]').count()==1,T+' aprovada, a campanha aparece normal para o jogador')
    login('u_p2','Liam','#/campanhas');pg.fill('#jc',r['code']);pg.click('#fj button[type=submit]');pg.wait_for_selector('.pendc',timeout=8000)
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#ivrq [data-ivn]',timeout=15000);pg.click('#ivrq [data-ivn]');pg.wait_for_timeout(600)
    login('u_p2','Liam','#/campanhas');pg.wait_for_timeout(600)
    ok(pg.locator('.pendc').count()==0,T+' recusado, o pedido some da lista do jogador')
    pg.evaluate(f"(()=>{{const a=JSON.parse(localStorage.getItem('FAKEFB'));a['codes/{r['code']}'].exp=Date.now()-1000;a['codes/{r['code']}'].ap=false;localStorage.setItem('FAKEFB',JSON.stringify(a))}})()")
    pg.goto(B+'index.html#/campanhas');pg.wait_for_selector('#jc');pg.fill('#jc',r['code']);pg.click('#fj button[type=submit]');pg.wait_for_timeout(600)
    ok(('venceu' if lang=='pt' else 'expired') in pg.locator('#je').text_content(),T+' convite vencido avisa e não entra',pg.locator('#je').text_content())
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Itens 734 e 740: uso de dados da campanha numa linha
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context();c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';");pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u_gm',displayName:'Mestre',email:'g@t'}))")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(900)
  cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createCampaign('Mesa','')})()")
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('#ivu',timeout=15000);pg.wait_for_timeout(300)
  t=pg.locator('#ivu').text_content()
  ok('Dados da campanha' in t and 'KB de 1.024 KB' in t and 'Perto do limite' not in t,'Mestre vê o uso de dados da campanha numa linha (740)',t)
  pg.evaluate(f"(()=>{{const a=JSON.parse(localStorage.getItem('FAKEFB'));a['campaigns/{cid}'].wiki=Array.from({{length:40}},(_,i)=>({{id:'p'+i,t:'P'+i,x:'x'.repeat(22000)}}));localStorage.setItem('FAKEFB',JSON.stringify(a))}})()")
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('#ivu',timeout=15000);pg.wait_for_timeout(5500)
  t=pg.locator('#ivu').text_content()
  ok('Perto do limite' in t,'perto de 1 MB, avisa o Mestre (734)',t)
  ok(not errs,'sem erros',errs[:2]);b.close()
