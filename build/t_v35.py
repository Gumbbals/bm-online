"""bm-v34: copiar o registro da mesa para o Discord; errata planejada de "selagem"."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':1280,'height':900})
  c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';window.__clip='';try{Object.defineProperty(navigator,'clipboard',{value:{writeText:t=>{window.__clip=t;return Promise.resolve()}},configurable:true})}catch(e){}")
  pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u_gm3',displayName:'Mestre',email:'g@t'}))")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1500)
  cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Log','');for(let i=0;i<60;i++){await s.addRoll(id,`Teste ${i}: 7 3 9 vs 6 → 2`,'Lane');await new Promise(r=>setTimeout(r,3))}return id})()")
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('#flog',timeout=15000);pg.wait_for_timeout(1500)
  pg.click('#flog')
  for _ in range(100):
    tx=pg.evaluate('window.__clip')
    if tx:break
    pg.wait_for_timeout(250)
  ok(tx.startswith('**Mesa Log**') and len(tx)<=2000 and 'Teste 59' in tx,'registro em texto, dentro do limite do Discord',len(tx))
  ok(tx.find('Teste 58')<tx.find('Teste 59'),'em ordem, da mais antiga para a mais nova')
  pg.goto(B+'index.html#/erratas');pg.wait_for_selector('.err-e',timeout=15000);ok('selagem' in pg.locator('main').text_content(),'errata planejada: selagem')
  ok(not errs,'sem erros',errs[:2]);b.close()
