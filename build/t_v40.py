"""bm-v39: wiki da mesa (Firebase falso): Mestre cria páginas ligadas por [[Título]]; jogador lê e não edita."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':1280,'height':900})
  c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';try{localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')}catch(e){}")
  pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt')")
  def login(uid,name):
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1500)
  login('u_gmw','Mestre')
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Wiki','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
  pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#wn',timeout=15000)
  pg.click('#wn');pg.fill('#wt','Tingen');pg.fill('#wx','Cidade do Reino de Loen.\n\nSede dos [[Falcões da Noite]] locais.');pg.click('#wf button[type=submit]');pg.wait_for_timeout(1500)
  ok('Tingen' in pg.locator('#wiki').text_content() and 'página ainda não escrita' in pg.locator('#wiki').text_content(),'página criada; link para página que não existe fica marcado')
  pg.click('#wb');pg.click('#wn');pg.fill('#wt','Falcões da Noite');pg.fill('#wx','Equipe da Igreja da Deusa da Noite Eterna.');pg.click('#wf button[type=submit]');pg.wait_for_timeout(1500)
  pg.click('#wb');pg.locator('#wiki [data-wp]',has_text='Tingen').click();pg.wait_for_timeout(300)
  pg.locator('#wiki .wtx [data-wp]').click();pg.wait_for_timeout(300);ok('Deusa da Noite Eterna' in pg.locator('#wiki').text_content(),'[[Título]] leva à outra página')
  login('u_pw','Jogadora')
  pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}');return 1}})()")
  pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#wiki [data-wp]',timeout=15000)
  ok(pg.locator('#wiki [data-wp]').count()==2 and pg.locator('#wn').count()==0,'jogadora lê a wiki e não edita')
  ok(not errs,'sem erros',errs[:2]);b.close()
