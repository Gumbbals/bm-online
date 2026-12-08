"""bm-v153: sessão zero guiada e registro privado de consentimento, entre jogador e Mestre (695, 699)."""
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
      login(u,n);pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
    login('u_p1','Lane','#/campanha/'+r['id']);pg.wait_for_selector('#s0box',state='attached',timeout=15000)
    pg.evaluate("document.querySelector('#s0box').open=true")
    pg.check('#s0f input[name=tom][value="1"]');pg.check('#s0f input[name=hor][value="2"]');pg.fill('#s0li','Nada com crianças em perigo');pg.fill('#s0ve','Tortura');pg.check('#s0f input[name=ok][value="3"]')
    pg.click('#s0f button[type=submit]');pg.wait_for_timeout(800)
    d=[v for k,v in pg.evaluate("JSON.parse(localStorage.getItem('FAKEFB'))").items() if k.startswith(f"campaigns/{r['id']}/secret/")]
    ok(len(d)==1 and d[0]['kind']=='s0' and d[0]['s0']['li']=='Nada com crianças em perigo' and d[0]['s0']['ok']==[3],T+' respostas guardadas como mensagem privada ao Mestre (695, 699)',d and d[0].get('s0'))
    pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#s0box',state='attached',timeout=15000);pg.wait_for_timeout(800)
    ok(pg.input_value('#s0li')=='Nada com crianças em perigo' and pg.locator('.s0last').inner_text()!='',T+' ao voltar, o formulário traz a última resposta')
    login('u_p2','Ana','#/campanha/'+r['id']);pg.wait_for_selector('#s0box',state='attached',timeout=15000);pg.wait_for_timeout(500)
    ok(pg.input_value('#s0li')=='',T+' outro jogador não vê as respostas de Lane')
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#s0box',state='attached',timeout=15000)
    pg.evaluate("document.querySelector('#s0box').open=true");pg.wait_for_timeout(800);tx=pg.locator('#s0box .s0l').inner_text()
    ok('Lane' in tx and 'crianças' in tx and ('Horror cósmico' in tx if lang=='pt' else 'Cosmic horror' in tx),T+' o Mestre vê as respostas de cada jogador',tx[:100])
    ok(('não aceita' in tx if lang=='pt' else 'does not accept' in tx),T+' com o que o jogador não aceita destacado')
    pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)");pg.wait_for_timeout(300)
    ok('crianças' not in (pg.locator('#gxs').inner_text() if pg.locator('#gxs').count() else ''),T+' e as respostas não se misturam às mensagens secretas')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
