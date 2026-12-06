"""bm-v90: títulos em ordem (axe heading-order e page-has-heading-one), origem e exemplo de conceito."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
AXE=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'audit','node_modules','axe-core','axe.min.js')).read()
with sync_playwright() as p:
  b=p.chromium.launch();errs=[];pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-sheet-lang','pt');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'A',path:'Fool',tier:'Mid Sequence'}))")
  bad=[]
  for u in ['index.html#/guia','index.html#/','ficha.html#build','ficha.html#play']:
    pg.goto(B+u);pg.wait_for_timeout(1800);pg.add_script_tag(content=AXE)
    v=pg.evaluate("async()=>{const r=await axe.run(document,{runOnly:{type:'rule',values:['heading-order','page-has-heading-one']}});return r.violations.map(x=>x.id)}")
    if v:bad.append((u,v))
  ok(not bad,'títulos em ordem e h1 presente',bad)
  pg.goto(B+'ficha.html#build');pg.wait_for_selector('#c5',timeout=15000);pg.wait_for_timeout(300)
  ok('Arquipélago Rorsted' in pg.locator('#c5').inner_text(),'origens traduzidas')
  pg.select_option('#c5','Intis');pg.wait_for_timeout(200);ok(pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).origin")=='Intis','origem salva')
  ok(pg.locator('#c1').get_attribute('placeholder').startswith('ex.:'),'exemplo de conceito traduzido')
  ok(not errs,'sem erros',errs[:2]);b.close()
