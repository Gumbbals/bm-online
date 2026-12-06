"""bm-v114: o Mestre pede uma rolagem a todos e o jogador rola na própria ficha com um clique."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch()
  for lang,W in [('pt',('O Mestre pede uma rolagem','Percepção','Investigação','Rolar na minha ficha')),('en',('The GM asks for a roll','Perception','Investigation','Roll on my sheet'))]:
    c=b.new_context(viewport={'width':1280,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1200)
    login('u_qg','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Pedido','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    login('u_qp','Jogadora')
    sid=pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}');return await s.createSheet({{name:'Audrey Hall',path:'Visionary',seq:9,tier:'Low Sequence'}},{{sv:2,name:'Audrey Hall',path:'Visionary',tier:'Low Sequence'}},'cloud')}})()")
    pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#ms',timeout=15000);pg.select_option('#ms',sid);pg.wait_for_timeout(1200)
    login('u_qg','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#rqa option',state='attached',timeout=15000)
    pg.select_option('#rqa','Perception');pg.select_option('#rqb','Athletics');pg.select_option('#rqd','7');pg.click('#rqgo');pg.wait_for_timeout(800)
    login('u_qp','Jogadora');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('.creq',timeout=15000)
    t=pg.locator('.creq').inner_text();ok(W[0] in t and W[1] in t and '7' in t,f'[{lang}] jogadora vê o pedido traduzido',t[:90])
    pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_selector('#cnb [data-rqroll]',timeout=20000)
    fr=pg.frame_locator('iframe.frame');pg.wait_for_timeout(2500)
    pg.click('#cnb [data-rqroll]');pg.wait_for_timeout(1500)
    out=fr.locator('#out').inner_text() if fr.locator('#out').count() else ''
    ok(('7' in out) and (W[1] in out or 'Perception' in out),f'[{lang}] um clique rola a parada pedida na ficha',out[:120])
    login('u_qg','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#rqx',timeout=15000);pg.wait_for_timeout(1500)
    rt=pg.locator('#rqres').inner_text();ok('Audrey Hall' in rt and '7' in rt,f'[{lang}] o Mestre vê as respostas ao pedido lado a lado (432)',rt[:120])
    pg.click('#rqx');pg.wait_for_timeout(800)
    login('u_qp','Jogadora');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_timeout(1500);ok(pg.locator('.creq').count()==0,f'[{lang}] encerrar o pedido tira o aviso')
    ok(not errs,f'[{lang}] sem erros',errs[:2]);c.close()
  b.close()
