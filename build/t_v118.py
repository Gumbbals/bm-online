"""bm-v86: a ficha na nuvem mostra a data e o aparelho da última sincronização (761)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
UA_A='Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Mobile Safari/537.36'
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  def ctx(ua=None,lang='pt'):
    c=b.new_context(viewport={'width':1280,'height':900},**({'user_agent':ua} if ua else {}));c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'u_ls',displayName:'Klein',email:'k@t'}}))")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1200);return c,pg
  c,pg=ctx(UA_A)
  sid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createSheet({name:'Klein Moretti',path:'Fool',seq:9,tier:'Low Sequence'},{sv:2,name:'Klein Moretti',path:'Fool',tier:'Low Sequence'},'cloud')})()")
  pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_selector('iframe.frame',timeout=15000);pg.wait_for_timeout(2500)
  fr=pg.frame_locator('iframe.frame');fr.locator('#snote').first.fill('anotação') if fr.locator('#snote').count() else None
  fr.locator('input[type=text]').first.fill('Klein M.');pg.wait_for_timeout(3500)
  t=pg.locator('#lsync').inner_text()
  ok('Última sincronização' in t and 'Android' in t and 'Chrome' in t,'depois de salvar mostra data e aparelho',t)
  dev=pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');return (await s.getSheet('{sid}')).dev}})()")
  ok(dev=='Chrome, Android','o aparelho fica gravado na ficha',dev)
  pg.click('#lang-en') if pg.locator('#lang-en').count() else pg.evaluate("import('/js/util.js').then(u=>u.setLang('en'))")
  pg.wait_for_timeout(600);ok('Last sync' in pg.locator('#lsync').inner_text(),'troca de idioma traduz o rótulo',pg.locator('#lsync').inner_text())
  p2=c.new_page();p2.on('pageerror',lambda e:errs.append(str(e)));p2.add_init_script("Object.defineProperty(navigator,'userAgent',{get:()=>'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Firefox/133.0'})")
  p2.goto(B+'robots.txt');p2.evaluate("localStorage.setItem('bm-lang','pt')");p2.goto(B+'index.html#/ficha/'+sid);p2.wait_for_selector('iframe.frame',timeout=15000);p2.wait_for_timeout(800)
  t=p2.locator('#lsync').inner_text();ok('Android' in t and 'Última sincronização' in t,'ao abrir em outro aparelho, mostra onde foi salva por último',t)
  p2.set_viewport_size({'width':360,'height':800});p2.wait_for_timeout(300)
  ok(p2.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
