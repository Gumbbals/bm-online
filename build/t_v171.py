"""bm-v154: perfil público com símbolo de Caminho como avatar e, se a pessoa quiser, as campanhas em que joga (744); selos opcionais (753, 754)."""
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
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}));localStorage.setItem('bm-authed','1')")
      pg.goto(B+'index.html'+where);pg.wait_for_timeout(900)
    login('u_gm','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Noites de Tingen','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    login('u_p1','Lane');pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
    pg.goto(B+'index.html#/perfil');pg.wait_for_selector('#ppt',timeout=15000);pg.click('#ppt');pg.wait_for_selector('#ppav',timeout=15000)
    pg.select_option('#ppav','Fool');pg.wait_for_timeout(500);pg.check('#ppcm');pg.wait_for_timeout(1200)
    d=pg.evaluate("JSON.parse(localStorage.getItem('FAKEFB'))['profiles/u_p1']")
    ok(d and d.get('av')=='Fool' and d.get('camps')==['Noites de Tingen'],T+' perfil público guarda o símbolo e as campanhas escolhidas (744)',d and (d.get('av'),d.get('camps')))
    login('u_x','Outra','#/u/u_p1');pg.wait_for_selector('h1',timeout=15000);pg.wait_for_timeout(800)
    ok(pg.locator('h1 svg.ppav').count()==1 and 'Noites de Tingen' in pg.locator('#app').inner_text(),T+' quem visita vê o símbolo e as campanhas')
    login('u_p1','Lane','#/perfil');pg.wait_for_selector('#ppcm',timeout=15000);pg.uncheck('#ppcm');pg.wait_for_timeout(1200)
    d=pg.evaluate("JSON.parse(localStorage.getItem('FAKEFB'))['profiles/u_p1']")
    ok(d.get('camps')==[],T+' desmarcar tira as campanhas do perfil')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# 753, 754: selos só com a lista do dono e a opção ligada pela pessoa
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    c.route('**/data/selos.json*',lambda r:r.fulfill(status=200,content_type='application/json',body='{"u_s":{"ap":1,"er":1}}'))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name,where='#/fichas'):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}));localStorage.setItem('bm-authed','1')")
      pg.goto(B+'index.html'+where);pg.wait_for_timeout(900)
    login('u_s','Sara','#/perfil');pg.wait_for_selector('#ppt',timeout=15000);pg.click('#ppt');pg.wait_for_selector('#ppsb',timeout=15000);pg.wait_for_timeout(600)
    login('u_x','Outra','#/u/u_s');pg.wait_for_selector('h1',timeout=15000);pg.wait_for_timeout(800)
    ok(pg.locator('.pfsb').count()==0,T+' sem a opção ligada, o selo não aparece (753, 754)')
    login('u_s','Sara','#/perfil');pg.wait_for_selector('#ppsb',timeout=15000);pg.check('#ppsb');pg.wait_for_timeout(1200)
    login('u_x','Outra','#/u/u_s');pg.wait_for_selector('h1',timeout=15000);pg.wait_for_timeout(800)
    tx=pg.locator('.pfsb').text_content() if pg.locator('.pfsb').count() else ''
    ok(('Apoiador' in tx and 'Relatou errata' in tx) if lang=='pt' else ('Supporter' in tx and 'Errata reporter' in tx),T+' com a opção ligada e na lista, os selos aparecem',tx)
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
