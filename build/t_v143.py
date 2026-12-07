"""bm-v123: campanhas recrutando: o Mestre publica na vitrine pública; qualquer um vê, filtra por idioma e fala no Discord (611, 944, 716, 717, 835)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'gm1',displayName:'Mestre',email:'m@t'}))")
  pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1000)
  cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createCampaign('Tingen Noturna','')})()")
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('#rcon',timeout=15000)
  pg.fill('#rcw','sábados, 20h');pg.fill('#rcp','Vidente, Morte');pg.click('#rcon');pg.wait_for_timeout(300)
  ok(pg.get_attribute('#rck','aria-invalid')=='true','sem link do Discord não publica')
  pg.fill('#rck','https://discord.gg/abc');pg.fill('#rcd','Horror em Tingen');pg.click('#rcon');pg.wait_for_timeout(800)
  ok(pg.locator('#rcoff').count()==1,'publicado, com botão para tirar da lista')
  pg.goto(B+'index.html#/recrutamento');pg.wait_for_selector('.rec',timeout=15000)
  t=pg.locator('.rec').first.text_content();ok('Tingen Noturna' in t and 'sábados, 20h' in t and 'Vidente, Morte' in t and '2 vagas' in t and 'Sequência 9' in t,'a vitrine mostra nome, horário, vagas, Sequência máxima e Caminhos que faltam',t[:200])
  ok(pg.locator('.rec a[href="https://discord.gg/abc"]').count()==1 and pg.locator('.rec [data-report]').count()==1,'link do Discord e “Relatar abuso”')
  pg.select_option('#rl','en');pg.wait_for_timeout(200);ok(pg.locator('.rec').count()==0,'filtro por idioma')
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('#rcoff',timeout=15000);pg.click('#rcoff');pg.wait_for_timeout(600)
  pg.goto(B+'index.html#/recrutamento');pg.wait_for_timeout(1500);ok(pg.locator('.rec').count()==0,'tirar da lista some da vitrine')
  pg.set_viewport_size({'width':360,'height':800});pg.wait_for_timeout(200);ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  ok(not errs,'sem erros',errs[:2]);b.close()
