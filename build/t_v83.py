"""bm-v83: números grandes na ficha e guia de avanço."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,lab in [('en','Big numbers'),('pt','Números grandes')]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence'}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('#bigvb',timeout=15000);pg.wait_for_timeout(500)
    ok(pg.locator('#bigvb').text_content().strip()==lab,f'[{lang}] botão traduzido',pg.locator('#bigvb').text_content())
    f0=pg.evaluate("parseFloat(getComputedStyle(document.querySelector('h2[data-v=\"int\"]')).fontSize)")
    pg.click('#bigvb');pg.wait_for_timeout(200)
    f1=pg.evaluate("parseFloat(getComputedStyle(document.querySelector('h2[data-v=\"int\"]')).fontSize)");ok(f1>f0*1.2,f'[{lang}] números maiores',(f0,f1))
    pg.reload();pg.wait_for_selector('#bigvb',timeout=15000);pg.wait_for_timeout(500);ok(pg.locator('#bigvb').get_attribute('aria-pressed')=='true',f'[{lang}] lembrado')
    pg.goto(B+'index.html#/guia');pg.wait_for_selector('a[href="#/avancar"]',timeout=15000);pg.click('a[href="#/avancar"]')
    pg.wait_for_selector('.steps5 li',timeout=15000);ok(pg.locator('.steps5 li').count()==5,f'[{lang}] guia de avanço em cinco passos')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
