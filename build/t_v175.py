"""bm-v157: pergunta de satisfação opcional e uma vez só, depois de 5 dias com campanha (997); termos do glossário nas páginas de regras (578)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'u_a',displayName:'Ana',email:'a@t'}}))")
    pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1500)
    ok(pg.locator('#satb').count()==0,T+' sem 5 dias de campanha, nada aparece')
    cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createCampaign('Mesa','')})()")
    pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_timeout(1500)
    pg.evaluate("(()=>{const a=JSON.parse(localStorage.getItem('bm-sat-days')||'[]');localStorage.setItem('bm-sat-days',JSON.stringify(['2026-12-01','2026-12-02','2026-12-03','2026-12-04',...a]))})()")
    pg.goto(B+'index.html#/campanhas');pg.wait_for_selector('#satb',timeout=10000)
    ok(pg.locator('#satb').is_visible(),T+' depois de 5 dias, a pergunta aparece na lista de campanhas (997)')
    pg.click('#satb button[type=submit]');pg.wait_for_timeout(300)
    ok(pg.locator('#satb').count()==1,T+' sem nota, não envia')
    pg.check('#satb input[value="4"]');pg.fill('#satc','Mais modelos de NPC');pg.click('#satb button[type=submit]');pg.wait_for_timeout(800)
    d=[v for k,v in pg.evaluate("JSON.parse(localStorage.getItem('FAKEFB'))").items() if k.startswith('diag/')]
    ok(len(d)==1 and d[0]['k']=='sat' and d[0]['n']==4 and 'uid' not in d[0],T+' a nota vai anônima',d)
    pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1200)
    ok(pg.locator('#satb').count()==0,T+' e não pergunta de novo')
    pg.goto(B+'index.html#/compendio/regras/1');pg.wait_for_timeout(2500)
    ok(pg.locator('#app .gl').count()>=3,T+' termos do glossário viram botões nas páginas de regras (578)')
    pg.locator('#app .gl').first.click();pg.wait_for_timeout(200)
    ok(('Glossário essencial' if lang=='pt' else 'Essential Glossary') in pg.locator('.glpop').text_content(),T+' com a definição do Glossário essencial')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# 877: tempo de resposta ao rolar e ao marcar dano, com o processador 4× mais lento (perto de um celular médio)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':1200,'height':900});pg=c.new_page()
  cdp=c.new_cdp_session(pg);cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.setItem('bm-stour','1');localStorage.setItem('bm-sheet-lang','pt')")
  pg.goto(B+'ficha.html#play');pg.wait_for_timeout(5000)
  pg.evaluate("window.__ev=[];new PerformanceObserver(l=>{for(const e of l.getEntries())if(e.interactionId)window.__ev.push([e.name,Math.round(e.duration)])}).observe({type:'event',buffered:true,durationThreshold:16})")
  for i in range(3):pg.locator('button:has-text("Investiga")').first.click();pg.wait_for_timeout(700)
  tr=pg.locator('[data-dmg], .trk button, .track button').first
  if tr.count():
    for i in range(3):tr.click();pg.wait_for_timeout(500)
  pg.wait_for_timeout(800);ev=pg.evaluate("window.__ev");mx=max([d for n,d in ev] or [0])
  ok(ev and mx<200,'interações da ficha abaixo de 200 ms com CPU 4× mais lenta (877)',mx)
  b.close()
