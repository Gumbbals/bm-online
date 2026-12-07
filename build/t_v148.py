"""bm-v130: páginas da wiki só do Mestre até serem reveladas (665), guardadas no documento que só o Mestre lê."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(900)
    login('u_gm','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    login('u_p1','Lane');pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
    login('u_gm','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#wiki #wn',timeout=15000)
    def newpage(t,x,hidden):
      pg.click('#wiki #wn');pg.fill('#wt',t);pg.fill('#wx',x)
      if hidden:pg.check('#wh')
      pg.click('#wf button[type=submit]');pg.wait_for_timeout(500);pg.click('#wb');pg.wait_for_timeout(200)
    newpage('Tingen','Cidade. Veja [[Segredo do Clube]].',False)
    newpage('Segredo do Clube','O dono é um Beyonder.',True)
    t=pg.locator('#wiki .wlist').text_content()
    ok('Tingen' in t and 'Segredo do Clube' in t and ('Só o Mestre' if lang=='pt' else 'GM only') in t,T+' Mestre vê a página oculta com selo',t)
    camp=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{r['id']}']")
    gmw=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{r['id']}/gm/wiki']")
    ok(all(x['t']!='Segredo do Clube' for x in camp.get('wiki',[])) and gmw and gmw['pages'][0]['t']=='Segredo do Clube',T+' a oculta fica só no documento do Mestre, não no da campanha')
    login('u_p1','Lane');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#wiki .wlist',timeout=15000);pg.wait_for_timeout(500)
    t=pg.locator('#wiki').text_content()
    ok('Tingen' in t and 'Segredo do Clube' not in t,T+' jogador não vê a página oculta',t[:120])
    pg.click('#wiki [data-wp]');pg.wait_for_timeout(200)
    ok(pg.locator('#wiki .wtx [data-wp]').count()==0 and ('ainda não escrita' if lang=='pt' else 'not written yet') in pg.locator('#wiki .wtx').text_content(),T+' o link para a oculta não abre nada para o jogador')
    login('u_gm','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#wiki .wlist',timeout=15000);pg.wait_for_timeout(600)
    pg.locator('#wiki [data-wp]',has_text='Segredo').click();pg.wait_for_selector('#wr');pg.click('#wr');pg.wait_for_timeout(600)
    ok(pg.locator('#wiki .whb').count()==0,T+' revelar tira o selo')
    login('u_p1','Lane');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#wiki .wlist',timeout=15000);pg.wait_for_timeout(500)
    ok('Segredo do Clube' in pg.locator('#wiki').text_content(),T+' depois de revelada, o jogador vê')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 666: Diário da mesa
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(900)
    login('u_gm','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    for uid,nm in (('u_p1','Lane'),('u_p2','Liam')):
      login(uid,nm);pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
    login('u_p1','Lane');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#tjx',timeout=15000)
    pg.click('#tjf button[type=submit]');pg.wait_for_timeout(200)
    ok(pg.locator('.tje').count()==0,T+' vazio não publica')
    pg.fill('#tjx','Chegamos a Tingen.\n\nO clube tem um porão.');pg.click('#tjf button[type=submit]');pg.wait_for_selector('.tje',timeout=5000)
    ok(pg.locator('.tje p').count()>=2 and 'Lane' in pg.locator('.tje small').text_content(),T+' jogador publica no Diário da mesa, com autor e parágrafos (666)')
    ok(pg.locator('#tjx').input_value()=='',T+' o campo limpa depois de publicar')
    login('u_p2','Liam');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('.tje',timeout=15000)
    ok('porão' in pg.locator('.tjl').text_content() and pg.locator('[data-tjd]').count()==0,T+' outro jogador lê, mas não apaga a entrada alheia')
    pg.fill('#tjx','Teoria: o dono é um Beyonder.');pg.click('#tjf button[type=submit]');pg.wait_for_timeout(600)
    ok(pg.locator('.tje').count()==2 and pg.locator('[data-tjd]').count()==1,T+' cada um apaga só o seu')
    login('u_gm','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('.tje',timeout=15000);pg.wait_for_timeout(400)
    ok(pg.locator('[data-tjd]').count()==2,T+' o Mestre pode apagar qualquer entrada')
    pg.locator('[data-tjd]').first.click();pg.locator('[data-tjy]').click();pg.wait_for_timeout(600)
    ok(pg.locator('.tje').count()==1,T+' apagar pede confirmação e apaga')
    if lang=='pt':
      pg.set_viewport_size({'width':360,'height':800});pg.wait_for_timeout(200)
      ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 180: entrada do Diário da ficha é privada; compartilhar manda uma cópia ao Diário da mesa
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(900)
    login('u_gm','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    login('u_p1','Lane')
    sid=pg.evaluate(f"""(async()=>{{const s=await import('/js/store.js');const sid=await s.createSheet({{name:'Lane',seq:9}},{{sv:2,name:'Lane',path:'Moon',tier:'Low Sequence',jr:[{{t:'Sessão 1',x:'Achamos o porão.'}},{{t:'Notas',x:'Segredo meu.'}}]}},'cloud');const cid=await s.joinCampaign('{r['code']}');const cs=await s.myCampaigns();await s.attachSheet(sid,cs.find(x=>x.id===cid));return sid}})()""")
    pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_selector('iframe.frame',timeout=15000);pg.wait_for_timeout(2500)
    fr=pg.frame_locator('iframe.frame');fr.locator('#tj').click();pg.wait_for_timeout(500)
    ok(fr.locator('[data-act="jrshare"]').count()==2,T+' na campanha, cada entrada do Diário tem Compartilhar com a mesa (180)')
    fr.locator('[data-act="jrshare"][data-js="0"]').click();pg.wait_for_timeout(1200)
    ok(fr.locator('.jrsh .tag').count()==1,T+' a entrada compartilhada fica marcada')
    jr=pg.evaluate(f"Object.entries(JSON.parse(localStorage.getItem('FAKEFB'))).filter(([k])=>k.startsWith('campaigns/{r['id']}/journal/')).map(([k,v])=>v.text)")
    ok(len(jr)==1 and 'Achamos o porão' in jr[0] and 'Segredo' not in jr[0],T+' só a entrada escolhida vai ao Diário da mesa; a outra continua privada',jr)
    c.close()
  q=b.new_page();q.on('pageerror',lambda e:errs.append(str(e)));q.goto(B+'robots.txt');q.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',jr:[{t:'a',x:'b'}]}))")
  q.goto(B+'ficha.html#journal');q.wait_for_selector('.jre',timeout=15000)
  ok(q.locator('[data-act="jrshare"]').count()==0,'fora de campanha, não aparece o botão')
  ok(not errs,'sem erros',errs[:2]);b.close()
