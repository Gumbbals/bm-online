"""bm-v141: aviso numa linha quando a nuvem não responde com a internet ligada (851); some quando uma gravação volta a dar certo."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'u1',displayName:'A',email:'a@t'}}))")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(900)
    sid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createSheet({name:'K',seq:9},{sv:2,name:'K',path:'Fool',tier:'Low Sequence'},'cloud')})()")
    pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_selector('iframe.frame',timeout=15000);pg.wait_for_timeout(2500)
    ok(pg.locator('#cdown').count()==0,T+' sem problema, sem aviso')
    pg.evaluate("window.FAKE_DOWN=true")
    fr=pg.frame_locator('iframe.frame');fr.locator('#nm').fill('Klein');pg.wait_for_timeout(3500)
    t=pg.locator('#cdown').text_content() if pg.locator('#cdown').count() else ''
    ok(('não está respondendo' if lang=='pt' else 'not responding') in t,T+' nuvem fora do ar com internet ligada: aviso numa linha no topo (851)',t[:60])
    pg.evaluate("window.FAKE_DOWN=false");fr.locator('#nm').fill('Klein M');pg.wait_for_timeout(3500)
    ok(pg.locator('#cdown').count()==0,T+' quando a gravação volta a dar certo, o aviso some')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
