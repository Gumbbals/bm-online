"""bm-v102: dados Míticos com cor própria e nome oficial em inglês na interface PT (ficha e compêndio)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,ml in [('en','Mythic'),('pt','Mítico')]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence'}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="roll"]',timeout=15000);pg.wait_for_timeout(300)
    pg.locator('[data-act="roll"]').first.click();pg.wait_for_timeout(200);ok(pg.locator('#out .d.my').count()==0,f'[{lang}] sem Forma, nenhum dado Mítico')
    pg.close()
  # Forma Mítica ativa (Sequência 4 ou menor): procura uma ficha pronta que chegue lá
  pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Caio',path:'Sun',tier:'High Sequence',mcf:true}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="seqroll"]',state='attached',timeout=15000);pg.wait_for_timeout(300)
  if pg.locator('[data-act="seqroll"]').count():
    pg.locator('#out').scroll_into_view_if_needed();pg.locator('[data-act="roll"]').locator('xpath=..').locator('[data-act="seqroll"]').click();pg.wait_for_timeout(300)
    n=pg.locator('#out .d.my').count();ok(n>0 and 'Mythic' in pg.locator('#out .myl').inner_text(),'Forma ativa: dados Míticos marcados na rolagem de Sequência',n)
  else: ok(False,'botão de rolagem de Sequência')
  pg.close()
  # nome oficial em inglês na ficha (PT)
  pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-lang','pt');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Caio',path:'Fool',tier:'Low Sequence'}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('#ennm',state='attached',timeout=15000);pg.wait_for_timeout(300)
  on=pg.locator('details[open] .oname').first
  ok(not on.is_visible(),'ficha PT: nome em inglês escondido por padrão')
  pg.check('#ennm');pg.wait_for_timeout(200);ok(on.is_visible() and 'Seer' in on.inner_text(),'ficha PT: nome oficial em inglês aparece',on.inner_text())
  pg.evaluate("localStorage.setItem('bm-sheet-lang','en')");pg.reload();pg.wait_for_selector('#ennm',state='attached',timeout=15000);pg.wait_for_timeout(300)
  ok(not pg.locator('details[open] .oname').first.is_visible() and not pg.locator('#ennm').is_visible(),'ficha EN: sem duplicar o nome')
  pg.close()
  # compêndio (PT): botão Nome em inglês
  pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
  pg.goto(B+'index.html#/compendio/caminhos/Fool');pg.wait_for_selector('.acard h3',timeout=15000);pg.wait_for_timeout(300)
  o=pg.locator('.acard .oname').first;ok(o.count()==1 and not o.is_visible(),'compêndio PT: escondido por padrão')
  pg.locator('[data-ren]').click();pg.wait_for_timeout(200);ok(o.is_visible(),'compêndio PT: aparece com o botão',o.inner_text())
  pg.reload();pg.wait_for_selector('.acard h3',timeout=15000);pg.wait_for_timeout(300)
  ok(pg.locator('.acard .oname').first.is_visible() and pg.locator('[data-ren]').get_attribute('aria-pressed')=='true','compêndio PT: preferência guardada')
  pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
