"""bm-v113: enquetes rápidas no registro da mesa (voto de cada membro pela chave rx, regra atual)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch()
  for lang,W in [('pt',('Enquete','1 voto','seu voto','pelo menos 2')),('en',('Poll','1 vote','your vote','at least 2'))]:
    c=b.new_context();c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1200)
    login('u_vg','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Voto','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#pnew',timeout=15000)
    pg.click('#pnew');pg.fill('#pq','Próxima sessão: qual dia?');pg.fill('#po','Sexta');pg.click('#pform button[type=submit]');pg.wait_for_timeout(300)
    ok(W[3] in pg.locator('#pst').inner_text(),f'[{lang}] pede pelo menos 2 opções')
    pg.fill('#po','Sexta 18h\nSábado 15h\nDomingo');pg.click('#pform button[type=submit]');pg.wait_for_selector('.poll',timeout=10000)
    ok(pg.locator('.popt').count()==3 and pg.locator('#pform').is_hidden(),f'[{lang}] enquete publicada com 3 opções')
    login('u_vp','Jogador');pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
    pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('.popt',timeout=15000)
    pg.locator('.popt').nth(1).click();pg.wait_for_timeout(800)
    t=pg.locator('.popt').nth(1).inner_text();ok(W[1] in t and W[2] in t,f'[{lang}] voto do jogador contado',t)
    pg.locator('.popt').nth(2).click();pg.wait_for_timeout(800)
    ok(W[1] in pg.locator('.popt').nth(2).inner_text() and W[1] not in pg.locator('.popt').nth(1).inner_text(),f'[{lang}] trocar o voto move a contagem')
    login('u_vg','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('.popt',timeout=15000);pg.wait_for_timeout(500)
    ok(W[1] in pg.locator('.popt').nth(2).inner_text(),f'[{lang}] Mestre vê o resultado')
    ok(not errs,f'[{lang}] sem erros',errs[:2]);c.close()
  b.close()
