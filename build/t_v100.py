"""bm-v100: habilidades da Sequência agrupadas em Novas e Aprimoramentos e visão curta do texto."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,g1,g2 in [('en','New abilities','Enhancements'),('pt','Habilidades novas','Aprimoramentos')]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Fool',tier:'Mid Sequence'}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('#absumb',timeout=15000);pg.wait_for_timeout(300)
    hs=pg.locator('details[open] .abgrp').all_inner_texts()
    ok(any(g1.lower() in h.lower() for h in hs) and any(g2.lower() in h.lower() for h in hs),f'[{lang}] grupos Novas e Aprimoramentos',hs)
    # dentro de cada grupo só um tipo de etiqueta
    tags=pg.evaluate("[...document.querySelectorAll('details[open] .abgrp')].map(h=>{const t=[];let n=h.nextElementSibling;while(n&&!n.matches('.abgrp')){const g=n.querySelector('.tag');if(g)t.push(g.textContent);n=n.nextElementSibling}return [...new Set(t)].length})")
    ok(tags and all(x==1 for x in tags),f'[{lang}] cada grupo com um tipo só',tags)
    i=pg.evaluate("(()=>{const a=[...document.querySelectorAll('details[open] .abtx')];let m=0;a.forEach((x,k)=>{if(x.offsetHeight>a[m].offsetHeight)m=k});return m})()");t=pg.locator('details[open] .abtx').nth(i);h0=t.bounding_box()['height']
    pg.locator('#absumb').click();pg.wait_for_timeout(200);h1=t.bounding_box()['height']
    ok(h1<h0,f'[{lang}] visão curta encurta o texto',f'{h0}->{h1}')
    ok(t.get_attribute('tabindex')=='0',f'[{lang}] texto recortado alcançável pelo teclado')
    t.focus();pg.keyboard.press('Enter');pg.wait_for_timeout(150);ok(abs(t.bounding_box()['height']-h0)<2,f'[{lang}] Enter abre o texto inteiro')
    pg.reload();pg.wait_for_selector('#absumb',timeout=15000);pg.wait_for_timeout(300)
    ok(pg.locator('#absumb').get_attribute('aria-pressed')=='true',f'[{lang}] preferência guardada')
    pg.locator('#absumb').click();pg.wait_for_timeout(150);ok(pg.locator('details[open] .abtx').first.get_attribute('tabindex') is None,f'[{lang}] sem parada de tab fora da visão curta')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
