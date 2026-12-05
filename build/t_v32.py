"""bm-v31: aviso do Mestre e link do Discord da campanha, na campanha e na ficha vinculada (Firebase falso)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':1280,'height':900})
  c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';try{localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')}catch(e){}")
  pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt')")
  def login(uid,name):
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@test'}}))")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(2000)
  login('u_gm','Mestre')
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Aviso','');const cs=await s.myCampaigns();const c=cs.find(x=>x.id===id)||cs[0];return {id,code:c&&c.code}})()")
  pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#cno',timeout=15000)
  pg.fill('#clk','https://evil.example/x');pg.wait_for_timeout(1500);ok('Discord' in pg.locator('#cns').text_content(),'link que não é do Discord é recusado',pg.locator('#cns').text_content())
  pg.fill('#cno','Sexta às 18h, tragam a ficha.');pg.fill('#clk','https://discord.com/channels/1/2');pg.wait_for_timeout(2000)
  ok('Sexta às 18h' in pg.locator('#cnote').text_content() and pg.locator('#cnote a[href="https://discord.com/channels/1/2"]').count()==1,'aviso e link aparecem na campanha')
  login('u_p1','Jogadora')
  sid=pg.evaluate(f"""(async()=>{{const s=await import('/js/store.js');const sid=await s.createSheet({{name:'Lane'}},{{sv:2,name:'Lane',path:'Moon',tier:'Low Sequence',attr:{{}},abil:{{}},bg:{{}}}},'cloud');const cid=await s.joinCampaign('{r['code']}');const cs=await s.myCampaigns();await s.attachSheet(sid,cs.find(x=>x.id===cid));return sid}})()""")
  pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_selector('#cnb .cnote',timeout=15000)
  ok('Sexta às 18h' in pg.locator('#cnb').text_content(),'aviso do Mestre no topo da ficha do jogador')
  ok(not errs,'sem erros',errs[:3]);b.close()
# próxima sessão no fuso de quem vê
with sync_playwright() as p:
  b=p.chromium.launch()
  c=b.new_context(viewport={'width':1280,'height':900},timezone_id='America/Sao_Paulo')
  c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';try{localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')}catch(e){}")
  pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u_gm2',displayName:'Mestre',email:'g@t'}))")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1500)
  cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createCampaign('Mesa Data','')})()")
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('#cnx',timeout=15000)
  pg.fill('#cnx','2030-01-10T18:00');pg.locator('#cnx').dispatch_event('change');pg.wait_for_timeout(2000)
  t=pg.locator('#cnote').text_content();ok('18:00' in t and 'janeiro' in t,'próxima sessão no horário do aparelho (São Paulo)',t[:120])
  nx=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{cid}'].next")
  ok(nx==1894309200000,'guardado como instante único (18:00 em São Paulo = 21:00 UTC)',nx)
  ok(not errs,'sem erros',errs[:2]);b.close()
# lista de campanhas mostra a próxima sessão
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(timezone_id='America/Sao_Paulo')
  c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page()
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u_gm4',displayName:'Mestre',email:'g@t'}))")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1500)
  pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Lista','');await s.updateCampaign(id,{next:1894309200000});return id})()")
  pg.goto(B+'index.html#/campanhas');pg.wait_for_selector('.nxt',timeout=15000);ok('18:00' in pg.locator('.nxt').first.text_content(),'lista de campanhas mostra a próxima sessão',pg.locator('.nxt').first.text_content())
  b.close()
