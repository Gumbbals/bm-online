"""bm-v149: no celular, as abas da ficha aberta sozinha ficam numa barra no rodapé (891); filtro dos Caminhos por perfil e atributo primário (483)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    T=f'[{lang}]'
    c=b.new_context(viewport={'width':390,'height':844});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-stour','1');localStorage.setItem('bm-sheet-lang','{lang}')")
    pg.goto(B+'ficha.html');pg.wait_for_selector('.tabs a',timeout=20000);pg.wait_for_timeout(600)
    r=pg.evaluate("(()=>{const t=document.querySelector('.tabs').getBoundingClientRect();return [Math.round(t.bottom),Math.round(t.height),innerHeight]})()")
    ok(abs(r[0]-r[2])<=1 and r[1]>=44,T+' abas no rodapé, com alvo de toque de 48 px (891)',r)
    pg.evaluate("scrollTo(0,document.body.scrollHeight)");pg.wait_for_timeout(300)
    last=pg.evaluate("(()=>{const els=[...document.querySelectorAll('main *')].filter(e=>e.offsetParent&&e.getBoundingClientRect().height>0);const t=document.querySelector('.tabs').getBoundingClientRect().top;const m=document.querySelector('main').getBoundingClientRect().bottom;return m<=t+1})()")
    ok(last,T+' o fim da ficha não fica escondido atrás da barra')
    pg.click('.tabs a[href="#play"]');pg.wait_for_timeout(500)
    ok(pg.evaluate("document.querySelector('.tabs a.on').getAttribute('href')")=='#play',T+' trocar de aba pela barra funciona')
    c.close()
    # no computador, nada muda
    c=b.new_context(viewport={'width':1200,'height':900});pg=c.new_page()
    pg.goto(B+'robots.txt');pg.evaluate("localStorage.setItem('bm-stour','1')");pg.goto(B+'ficha.html');pg.wait_for_selector('.tabs a',timeout=20000)
    ok(pg.evaluate("getComputedStyle(document.querySelector('.tabs')).position")!='fixed',T+' no computador as abas continuam no topo')
    c.close()
    # dentro do site, a barra do site continua; as abas da ficha não sobem para cima dela
    c=b.new_context(viewport={'width':390,'height':844});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-stour','1');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(2000)
    sid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createSheet({name:'T',path:'Fool',seq:9,seqName:'Seer',tier:'Low Sequence',sum:{}},{name:'T',path:'Fool'})})()")
    pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_timeout(3500)
    pos=pg.frame_locator('iframe.frame').locator('.tabs').evaluate("e=>getComputedStyle(e).position")
    ok(pos!='fixed',T+' dentro do site, as abas ficam no topo da ficha',pos)
    c.close()
    c=b.new_context(viewport={'width':1200,'height':900});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    pg.goto(B+'index.html#/compendio/cartas');pg.wait_for_selector('#cfp',timeout=15000)
    pg.select_option('#cfp',index=1);pg.wait_for_timeout(200);v=pg.evaluate("document.querySelector('#cfp').value")
    vis=pg.evaluate("[...document.querySelectorAll('.flip')].filter(f=>!f.hidden).map(f=>f.dataset.pf)")
    ok(vis and all(x==v for x in vis) and len(vis)<22,T+' filtro por perfil mostra só os Caminhos daquele perfil (483)',(v,len(vis)))
    pg.select_option('#cfp',index=0);pg.select_option('#cfa',index=1);a=pg.evaluate("document.querySelector('#cfa').value")
    vis=pg.evaluate("[...document.querySelectorAll('.flip')].filter(f=>!f.hidden).map(f=>f.dataset.pa)")
    ok(vis and all(x==a for x in vis),T+' e por atributo primário',(a,len(vis)))
    ok(pg.locator('#cfn').inner_text().strip()!='',T+' com a contagem anunciada')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
