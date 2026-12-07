"""bm-v150: excluir a campanha apaga também o que fica dentro dela, e os jogadores recebem um aviso (833); painel do Mestre no tablet sem rolagem lateral (723)."""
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
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Noites de Tingen','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    login('u_p1','Lane');pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}');await s.addJournal('{r['id']}','Chegamos a Tingen','');await s.addRoll('{r['id']}','Percepção: 3 sucessos','')}})()")
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_timeout(1500)
    keys=lambda:pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('FAKEFB')||'{}'))")
    ok(any(k.startswith(f"campaigns/{r['id']}/journal/") for k in keys()),T+' antes: a campanha tem diário e rolagens')
    pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)");pg.click('#dz');pg.fill('#dcn','Noites de Tingen');pg.click('#dy');pg.wait_for_timeout(2000)
    left=[k for k in keys() if k.startswith(f"campaigns/{r['id']}")]
    ok(not left,T+' excluir apaga a campanha e tudo dentro dela (833)',left[:3])
    login('u_p1','Lane','#/campanhas');pg.wait_for_selector('.cgone',timeout=15000)
    tx=pg.locator('.cgone').inner_text()
    ok('Noites de Tingen' in tx,T+' o jogador vê o aviso com o nome da campanha',tx[:90])
    pg.click('[data-gone]');pg.wait_for_timeout(800);pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1500)
    ok(pg.locator('.cgone').count()==0,T+' depois de “Entendi”, o aviso não volta')
    c.close()
  # 723: painel do Mestre no tablet, nas duas orientações
  for vw,vh in ((820,1180),(1180,820),(768,1024)):
    c=b.new_context(viewport={'width':vw,'height':vh},has_touch=True);c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';");pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u_gm',displayName:'Mestre',email:'u_gm@t'}))")
    pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1000)
    cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createCampaign('Mesa','')})()")
    pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('#thr',state='attached',timeout=15000);pg.wait_for_timeout(1200)
    w=pg.evaluate("[document.documentElement.scrollWidth,innerWidth]")
    small=pg.evaluate("[...document.querySelectorAll('#app button,#app a.btn')].filter(e=>e.offsetParent&&e.getBoundingClientRect().height<32).length")
    ok(w[0]<=w[1],f'painel do Mestre sem rolagem lateral em {vw}×{vh} (723)',w)
    ok(small==0,f'botões com altura de toque em {vw}×{vh}',small)
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
