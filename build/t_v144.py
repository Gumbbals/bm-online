"""bm-v126: central de notificações das campanhas, só no site (836, 837, 839, 840, 842, 843, 844, 845)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1280,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  # Mestre cria a campanha e o jogador entra
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'gm1',displayName:'Mestre',email:'m@t'}))")
  pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1200)
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Tingen','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
  pg.evaluate("localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'p1',displayName:'Klein',email:'k@t'}))");pg.goto(B+'robots.txt');pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1500)
  pg.evaluate("c=>import('/js/store.js').then(s=>s.joinCampaign(c))",r['code']);pg.goto(B+'robots.txt');pg.goto(B+'index.html#/fichas');pg.wait_for_selector('#ntfb',timeout=15000);pg.wait_for_timeout(1200)
  ok(pg.locator('#ntfb .ntfn').inner_text()=='','primeira visita não enche de avisos antigos')
  # o Mestre marca sessão e escreve aviso
  pg.evaluate("id=>import('/js/store.js').then(s=>s.updateCampaign(id,{next:Date.now()+864e5,notice:'Sessão extra!'}))",r['id'])
  pg.evaluate("import('/js/notif.js').then(m=>m._t.refresh())");pg.wait_for_timeout(800)
  ok(pg.locator('#ntfb .ntfn').inner_text()=='2','sessão marcada e aviso novo: 2 notificações',pg.locator('#ntfb .ntfn').inner_text())
  pg.click('#ntfb');pg.wait_for_selector('#ntfp .ntfl li');t=pg.locator('#ntfp').inner_text();ok('Sessão marcada' in t and 'Aviso novo' in t,'a central lista as duas',t[:120])
  pg.evaluate("import('/js/notif.js').then(m=>m._t.refresh())");pg.wait_for_timeout(500);ok(pg.locator('#ntfp .ntfl li').count()==2,'uma notificação por evento, sem repetir')
  pg.locator('#ntfp .ntfl a').first.click();pg.wait_for_timeout(1500);ok(pg.locator('#ntfb .ntfn').inner_text()=='','abrir a campanha marca como lido')
  pg.evaluate("id=>import('/js/store.js').then(s=>s.updateCampaign(id,{recap:'Fomos ao cais'}))",r['id']);pg.evaluate("import('/js/notif.js').then(m=>m._t.refresh())");pg.wait_for_timeout(500)
  pg.click('#ntfb');pg.locator('[data-nmute]').first.click();pg.wait_for_timeout(300);ok(pg.locator('#ntfb .ntfn').inner_text()=='','silenciar a campanha tira os avisos dela')
  ok('Tingen' in pg.locator('.ntfs').text_content(),'campanhas silenciadas aparecem em Configurar, com “Voltar a avisar”')
  ok(not errs,'sem erros',errs[:2]);b.close()
