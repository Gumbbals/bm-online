"""bm-v156: cópias na nuvem das 10 últimas versões de cada ficha e restauração como ficha nova (762, 763); escalonar ameaça pelo método dos blocos (648); histórico do Caminho (588), guia de estilo (929) e aviso de revisão (235)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'u_a',displayName:'Ana',email:'a@t'}}));localStorage.setItem('bm-authed','1')")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1200)
    # três gravações espaçadas (o relógio é adiantado 31 min entre elas)
    sid=pg.evaluate("""(async()=>{const s=await import('/js/store.js');const id=await s.createSheet({name:'Ana',path:'Fool',seq:9,seqName:'Seer',tier:'Low Sequence',sum:{}},{name:'Ana',path:'Fool',who:'v1'});
      let rev=0;const real=Date.now;let off=0;Date.now=()=>real()+off;
      for(const w of ['v1','v2','v3']){rev=await s.saveSheet(id,{name:'Ana',path:'Fool',seq:9,seqName:'Seer',tier:'Low Sequence'},{name:'Ana',path:'Fool',who:w},{rev});off+=31*60e3;await new Promise(r=>setTimeout(r,200))}
      for(let i=0;i<12;i++){rev=await s.saveSheet(id,{name:'Ana',path:'Fool'},{name:'Ana',path:'Fool',who:'x'+i},{rev});off+=31*60e3;await new Promise(r=>setTimeout(r,120))}
      Date.now=real;return id})()""")
    h=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['users/u_a/meta/bk-{sid}'].h")
    ok(len(h)==10 and h[-1]['d']['who']=='x11',T+' guarda as 10 últimas versões, a mais nova por último (762)',[x['d']['who'] for x in h])
    pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_selector('a[href^="#/copias/"]',timeout=15000)
    pg.click('a[href^="#/copias/"]');pg.wait_for_selector('[data-bkr]',timeout=15000)
    ok(pg.locator('[data-bkr]').count()==10,T+' a página de cópias lista as versões com prévia')
    pg.click('[data-bkr="9"]');pg.wait_for_timeout(1500)
    h2=pg.evaluate("location.hash");nid=h2.split('/')[-1]
    db=pg.evaluate("JSON.parse(localStorage.getItem('FAKEFB'))")
    ok(nid!=sid and db.get('sheets/'+nid,{}).get('data',{}).get('who')==h[0]['d']['who'],T+' restaurar cria uma ficha nova com aquela versão (763)',(nid,db.get('sheets/'+nid,{}).get('data',{}).get('who')))
    ok(db['sheets/'+sid]['data']['who']=='x11',T+' sem mexer na ficha atual')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# 648: ajustar a ameaça à Sequência pelo método dos blocos (Livro de Regras, cap. 10)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'u_gm',displayName:'M',email:'m@t'}}))")
    pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1000)
    cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createCampaign('Mesa','')})()")
    pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('[data-tadd]',timeout=15000);pg.click('[data-tadd]');pg.wait_for_timeout(300)
    pg.fill('.th input[data-f="n"][data-i="0"]','Capanga');pg.select_option('.th select[data-f="sq"][data-i="0"]','6');pg.wait_for_timeout(400)
    ok(pg.input_value('.th input[data-f="m"][data-i="0"]')=='10',T+' Seq. 6 ganha Integridade 10, a do patamar Médio (648)',pg.input_value('.th input[data-f="m"][data-i="0"]'))
    pg.select_option('.th select[data-f="sq"][data-i="0"]','3');pg.wait_for_timeout(400)
    ok(pg.input_value('.th input[data-f="m"][data-i="0"]')=='15',T+' escalonar para Seq. 3 recalcula para 15')
    pg.uncheck('[data-thblk]');pg.wait_for_timeout(200);pg.select_option('.th select[data-f="sq"][data-i="0"]','9');pg.wait_for_timeout(400)
    ok(pg.input_value('.th input[data-f="m"][data-i="0"]')=='15',T+' com a opção desligada, a Integridade não muda')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# 588: histórico de mudanças do Caminho, tirado das Erratas
with sync_playwright() as p:
  b=p.chromium.launch()
  for lang,k,w in (('pt','Darkness','Cavaleiro da Desgraça'),('en','Darkness','Knight of Misfortune')):
    pg=b.new_page();pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-lang','{lang}')")
    pg.goto(B+'index.html#/compendio/caminhos/'+k+'/1');pg.wait_for_selector('.pwlog',state='attached',timeout=15000)
    ok(w in pg.locator('.pwlog').text_content(),f'[{lang}] o Caminho mostra o histórico de mudanças das Erratas (588)')
    pg.goto(B+'index.html#/compendio/caminhos/Sun/9');pg.wait_for_timeout(2500)
    ok(all(('Caminho do Sol' if lang=='pt' else 'Sun Pathway') in t for t in pg.locator('.pwlog li').all_text_contents()),f'[{lang}] só entram as erratas daquele Caminho')
    pg.close()
  b.close()
# 929: guia de estilo interno; 235: aviso de Caminho revisado depois da última edição
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'u_a',displayName:'Ana',email:'a@t'}}));localStorage.setItem('bm-authed','1')")
    pg.goto(B+'index.html#/estilo');pg.wait_for_timeout(1500)
    ok(pg.locator('#app code').count()>20 and pg.locator('#app .btn').count()>=2,T+' guia de estilo com cores e componentes (929)')
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1000)
    sid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createSheet({name:'Ana',path:'Fool',seq:9,seqName:'Seer',tier:'Low Sequence',sum:{}},{name:'Ana',path:'Fool'})})()")
    pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_timeout(2500)
    ok(pg.locator('.rvn').count()==0,T+' ficha editada depois da revisão: sem aviso')
    pg.evaluate(f"(()=>{{const d=JSON.parse(localStorage.getItem('FAKEFB'));d['sheets/{sid}'].updated=1700000000000;localStorage.setItem('FAKEFB',JSON.stringify(d))}})()")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(500);pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_selector('.rvn',timeout=10000)
    ok(('Caminho do Tolo' if lang=='pt' else 'Fool Pathway') in pg.locator('.rvn').text_content(),T+' ficha antiga: avisa que o Caminho foi revisado e leva ao histórico (235)')
    pg.click('.rvn button');pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(500);pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_timeout(2500)
    ok(pg.locator('.rvn').count()==0,T+' depois de “Entendi”, não volta para a mesma revisão')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
