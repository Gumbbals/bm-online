"""bm-v57: etiquetas livres nas fichas e filtro por etiqueta."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.evaluate("(()=>{const all={};['A','B','C'].forEach((n,i)=>{all['L'+n]={name:'Pers '+n,path:'Sun',seq:9,seqName:'',tier:'Low Sequence',sum:{},data:{name:'Pers '+n},v:1,rev:3,created:Date.now(),updated:Date.now()+i}});localStorage.setItem('bm-site-sheets',JSON.stringify(all));return 1})()")
    pg.goto(B+'index.html#/fichas');pg.wait_for_selector('[data-tags="LA"]',timeout=15000)
    pg.click('[data-tags="LA"]');pg.fill('.tgform input','principal, one-shot,  ');pg.click('.tgform button[type=submit]');pg.wait_for_timeout(800)
    pg.click('[data-tags="LB"]');pg.fill('.tgform input','one-shot');pg.click('.tgform button[type=submit]');pg.wait_for_timeout(800)
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-site-sheets'))")
    ok(st['LA'].get('tags')==['principal','one-shot'] and st['LA']['rev']==3,f'[{lang}] etiquetas salvas sem mexer na revisão',st['LA'].get('tags'))
    pg.locator('[data-tgf="one-shot"]').first.click();pg.wait_for_timeout(200)
    vis=pg.locator('#list > .panel:visible').count();ok(vis==2,f'[{lang}] filtro por etiqueta',vis)
    pg.click('[data-tgclr]');vis=pg.locator('#list > .panel:visible').count();ok(vis==3,f'[{lang}] mostrar todas',vis)
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
