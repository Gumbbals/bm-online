"""bm-v30: Desfazer no aviso depois de arquivar e de excluir."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("""()=>{localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');const all={};for(let i=0;i<2;i++)all['Lu'+i]={name:'Und '+i,path:'Moon',seq:9,seqName:'',tier:'Low Sequence',sum:{},data:{name:'Und '+i,path:'Moon',tier:'Low Sequence'},v:1,rev:0,created:1,updated:2+i};localStorage.setItem('bm-site-sheets',JSON.stringify(all))}""")
  pg.goto(B+'index.html#/fichas');pg.wait_for_selector('[data-arc="Lu0"]',timeout=15000)
  rec=lambda k:pg.evaluate(f"JSON.parse(localStorage.getItem('bm-site-sheets')).{k}")
  pg.locator('[data-arc="Lu0"]').click();pg.wait_for_selector('#toast .tact',timeout=5000);ok(rec('Lu0').get('archived'),'arquivou')
  pg.locator('#toast .tact').click();pg.wait_for_timeout(1200);ok(not rec('Lu0').get('archived') and pg.locator('#list [data-arc="Lu0"]').count()==1,'Desfazer desarquiva')
  pg.locator('[data-del="Lu1"]').click();pg.locator('[data-delok="Lu1"]').click();pg.wait_for_selector('#toast .tact',timeout=5000);ok(rec('Lu1').get('trashed'),'excluiu (lixeira)')
  pg.locator('#toast .tact').click();pg.wait_for_timeout(1200);ok(not rec('Lu1').get('trashed'),'Desfazer restaura da lixeira')
  ok(not errs,'sem erros',errs[:2]);b.close()
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page()
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
  pg.goto(B+'index.html#/compendio/caminhos/Fool');pg.wait_for_selector('#cards .acard p',timeout=20000)
  f0=pg.evaluate("parseFloat(getComputedStyle(document.querySelector('#cards .acard p')).fontSize)")
  pg.locator('[data-rfs="1"]').click();pg.locator('[data-rlh]').click();pg.wait_for_timeout(200)
  f1=pg.evaluate("parseFloat(getComputedStyle(document.querySelector('#cards .acard p')).fontSize)")
  ok(f1>f0,'compêndio: aumentar o texto',(f0,f1))
  pg.reload();pg.wait_for_selector('#cards .acard p',timeout=20000)
  ok(pg.evaluate("document.querySelector('#cards').dataset.fs")=='1' and pg.locator('[data-rlh]').get_attribute('aria-pressed')=='true','preferências de leitura lembradas')
  b.close()
