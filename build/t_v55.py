"""bm-v55: aviso de nome repetido no último passo da criação guiada."""
from playwright.sync_api import sync_playwright
import json
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.evaluate("(()=>{const all={Lx:{name:'Klein Moretti',path:'Fool',seq:9,seqName:'',tier:'Low Sequence',sum:{},data:{name:'Klein Moretti'},v:1,rev:0,created:Date.now(),updated:Date.now()}};localStorage.setItem('bm-site-sheets',JSON.stringify(all));return 1})()")
    for nm,exp in [('Klein Moretti',True),('Audrey Hall',False)]:
      pg.goto(B+'robots.txt');pg.evaluate("n=>localStorage.setItem('bm-wiz',JSON.stringify({step:7,d:{sv:2,name:n,path:'Fool',tier:'Low Sequence',attr:{},abil:{},bg:{}}}))",nm)
      pg.goto(B+'index.html#/criar');pg.wait_for_selector('#fin',timeout=20000);pg.wait_for_timeout(1500)
      vis=pg.locator('#dupn').is_visible()
      ok(vis==exp,f'[{lang}] aviso de nome repetido para {nm}',vis)
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
