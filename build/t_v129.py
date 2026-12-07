"""bm-v94: rolagem secreta da ficha e do Mestre (390, 431, 453, 622), Cartão X anônimo (692), perguntas e ações de interlúdio
respondidas pelo Mestre (703, 704). As regras ficam em www/firestore.rules e são testadas no emulador pelo CI (737)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    T=f'[{lang}]';c=b.new_context(viewport={'width':1280,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1200)
    login('u_sg','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Segredo','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    login('u_sp','Jogador')
    sid=pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}');return await s.createSheet({{name:'Derrick Berg',path:'Sun',seq:9,tier:'Low Sequence'}},{{sv:2,name:'Derrick Berg',path:'Sun',tier:'Low Sequence'}},'cloud')}})()")
    pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#ms',timeout=15000);pg.select_option('#ms',sid);pg.wait_for_timeout(1500)
    # jogador: pergunta, ação de interlúdio e Cartão X
    pg.wait_for_selector('#pbox details',timeout=15000)
    pg.locator('#pbox summary').first.click();pg.fill('#pat','Posso visitar a biblioteca?' if lang=='pt' else 'Can I visit the library?');pg.click('#pas');pg.wait_for_timeout(500)
    pg.select_option('#pak','i');pg.fill('#pat','Comprar ingredientes' if lang=='pt' else 'Buy ingredients');pg.click('#pas');pg.wait_for_timeout(500)
    pg.locator('#pbox summary').nth(1).click();pg.fill('#pxn','aranhas' if lang=='pt' else 'spiders');pg.click('#pxs');pg.wait_for_timeout(600)
    # jogador: rolagem secreta pela ficha
    pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_selector('iframe.frame',timeout=15000);pg.wait_for_timeout(3000)
    fr=pg.frame_locator('iframe.frame');fr.locator('#tp').click();pg.wait_for_timeout(800)
    fr.locator('[data-ck="_sec"]').check();pg.wait_for_timeout(300);fr.locator('[data-act="roll"]').click();pg.wait_for_timeout(2500)
    sec=pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');return await new Promise(r=>{{const u=s.watchSecret('{r['id']}',true,x=>{{r(x)}})}})}})()")
    rol=pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');return await new Promise(r=>{{s.watchRolls('{r['id']}',x=>r(x))}})}})()")
    ok(len(sec)==1 and 'Derrick' in sec[0].get('char',''),T+' rolagem secreta da ficha vai só para a área secreta',len(sec))
    ok(not any('🔒' in x.get('text','') or x.get('text','')==sec[0].get('text') for x in rol),T+' e não aparece no registro da mesa')
    # Mestre
    login('u_sg','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#gxbox h3',timeout=15000);pg.wait_for_timeout(2000)
    gx=pg.locator('#gxbox').inner_text()
    ok(('Cartão X' in gx or 'X-card' in gx) and ('aranhas' in gx or 'spiders' in gx) and 'Jogador' not in pg.locator('#gxx').inner_text(),T+' Mestre recebe o Cartão X sem o nome de quem tocou')
    ok('Derrick Berg' in pg.locator('#gxs').inner_text(),T+' Mestre vê a rolagem secreta do jogador')
    ok(('biblioteca' in gx or 'library' in gx) and ('ingredientes' in gx or 'ingredients' in gx),T+' Mestre vê a pergunta e a ação de interlúdio')
    pg.locator('#gxa textarea').first.fill('Sim' if lang=='pt' else 'Yes');pg.locator('#gxa [data-gxok]').first.click();pg.wait_for_timeout(600)
    pg.locator('#gxx [data-gxd]').first.click();pg.wait_for_timeout(600)
    ok(pg.locator('#gxx .notice').count()==0,T+' “Visto” tira o aviso do Cartão X')
    pg.check('#qsec');pg.fill('#qp','3');pg.click('#qr button[type=submit]');pg.wait_for_timeout(1000)
    ok(pg.locator('#gxs .pc').count()==2,T+' rolagem secreta do Mestre fica só na área secreta',pg.locator('#gxs .pc').count())
    login('u_sp','Jogador');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#pam',state='attached',timeout=15000);pg.wait_for_timeout(1500)
    pm=pg.locator('#pam').text_content();ok(('Sim' in pm or 'Yes' in pm) and ('Esperando' in pm or 'Waiting' in pm),T+' jogador vê a resposta do Mestre e o que ainda espera',pm[:120])
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
