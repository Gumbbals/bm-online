"""bm-v107: planejamento do Mestre — cenas, pistas, fios, NPCs, lugares, organizações, artefatos, dívidas, linha do tempo e Transgressão."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch()
  for lang,W in [('pt',('Planejamento do Mestre','Cenas planejadas','Pontos de Transgressão','Jogada')),('en',('GM planning','Planned scenes','Transgression Points','Played'))]:
    c=b.new_context();c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1200)
    login('u_pg','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Plano','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#plan [data-pa="scenes"]',timeout=15000)
    ok(W[0] in pg.locator('#plan').inner_text() and pg.locator('#plan details.plist').count()==10,f'[{lang}] dez listas no planejamento')
    pg.click('[data-pa="scenes"]');pg.fill('[data-pk="scenes"][data-pf="t"]','Leilão no Clube Quelaag');pg.select_option('[data-pk="scenes"][data-pf="s"]','2')
    pg.locator('[data-pl="npcs"] summary').click();pg.click('[data-pa="npcs"]');pg.fill('[data-pk="npcs"][data-pf="t"]','Dunn Smith');pg.fill('[data-pk="npcs"][data-pf="g"]','Nighthawks, aliado');pg.click('[data-pc="npcs"]');pg.click('[data-pc="npcs"]')
    pg.locator('[data-pl="trans"] summary').click()
    for w,n in [('Audrey',2),('Audrey',1),('Klein',1)]:
      pg.click('[data-pa="trans"]');k=pg.locator('[data-pk="trans"][data-pf="w"]').count()-1
      pg.locator('[data-pk="trans"][data-pf="w"]').nth(k).fill(w);pg.locator('[data-pk="trans"][data-pf="p"]').nth(k).fill(str(n));pg.locator('[data-pk="trans"][data-pf="p"]').nth(k).dispatch_event('change')
    pg.wait_for_timeout(300);ok('Audrey: 3' in pg.locator('.ptot').inner_text() and 'Klein: 1' in pg.locator('.ptot').inner_text(),f'[{lang}] Transgressão somada por jogador',pg.locator('.ptot').inner_text())
    pg.fill('#plan .pq','quelaag');pg.wait_for_timeout(200)
    ok(pg.locator('[data-pk="scenes"][data-pf="t"]').count()==1 and pg.locator('[data-pk="npcs"][data-pf="t"]').count()==0,f'[{lang}] busca filtra todas as listas')
    pg.fill('#plan .pq','');pg.wait_for_timeout(1500)
    pg.reload();pg.wait_for_selector('#plan [data-pk="scenes"]',state='attached',timeout=15000);pg.wait_for_timeout(500)
    ok(pg.locator('[data-pk="scenes"][data-pf="t"]').input_value()=='Leilão no Clube Quelaag' and pg.locator('[data-pk="scenes"][data-pf="s"]').input_value()=='2',f'[{lang}] planejamento salvo e recarregado')
    ok(pg.evaluate("document.querySelector('[data-pl=\"npcs\"] .pseen b').textContent")=='2',f'[{lang}] contador de aparições do NPC')
    login('u_pp','Jogador');pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
    pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#cnote',state='attached',timeout=15000);pg.wait_for_timeout(800)
    ok(pg.locator('#plan').count()==0 and 'Quelaag' not in pg.content(),f'[{lang}] jogador não vê o planejamento')
    ok(not errs,f'[{lang}] sem erros',errs[:2]);c.close()
  b.close()
