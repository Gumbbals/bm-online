"""bm-v53: ficha recém-criada abre na aba Jogo com a dica de rolar."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.evaluate("(()=>{const all={};all['Lnew']={name:'Nova',path:'Moon',seq:9,seqName:'',tier:'Low Sequence',sum:{},data:{sv:2,name:'Nova',path:'Moon',tier:'Low Sequence',attr:{},abil:{},bg:{}},v:1,rev:0,created:Date.now(),updated:Date.now()};localStorage.setItem('bm-site-sheets',JSON.stringify(all));sessionStorage.setItem('bm-new','Lnew');return 1})()")
    pg.goto(B+'index.html#/ficha/Lnew');pg.wait_for_selector('.newtip',timeout=15000);h=''
    for _ in range(60):
      try:h=pg.frames[1].evaluate('location.hash') if len(pg.frames)>1 else ''
      except Exception:h=''
      if h=='#play':break
      pg.wait_for_timeout(250)
    ok(h=='#play',f'[{lang}] abre na aba Jogo',h)
    pg.click('#ntx');ok(pg.locator('.newtip').count()==0,f'[{lang}] dica some com Entendi')
    pg.reload();pg.wait_for_timeout(2500);ok(pg.locator('.newtip').count()==0,f'[{lang}] dica só na primeira abertura')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
