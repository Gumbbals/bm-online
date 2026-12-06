"""bm-v92: cada aba da ficha em 360 px e 1280 px sem rolagem lateral nem erro (980); motivo da trava de Misticismo/Ocultismo/Cosmologia (82);
“O que você bebeu” (102); descrição das Vantagens ao passar o mouse na lista (98)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
TABS=['build','play','gear','mystic','journal','print']
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for w in (360,1280):
    for lang in ('en','pt'):
      pg=b.new_page(viewport={'width':w,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
      pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Klein Moretti',path:'Fool',tier:'High Sequence',gain:2,adv:[{n:'Organization Friend',c:1}],dis:[{n:'Hunted',c:1}],inv:[{n:'Revólver',q:1,s:1}],jr:[{t:'Sessão 1',x:'Texto'}],dmg:['L','B']}))}",lang)
      bad=[]
      for t in TABS:
        pg.goto(B+'ficha.html#'+t);pg.wait_for_timeout(1300)
        sw=pg.evaluate("document.documentElement.scrollWidth");iw=pg.evaluate("innerWidth")
        err=pg.locator('#v'+t+' h2',has_text='could not be calculated').count()+pg.locator('#v'+t+' h2',has_text='não pôde ser calculado').count()
        if sw>iw or err:bad.append((t,sw,iw,err))
      ok(not bad,f'[{lang}] {w} px: as seis abas sem rolagem lateral e sem erro de cálculo',bad)
      pg.close()
  pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  for lang,W in (('en',('Dangerous knowledge','Rulebook, Ch. 3')),('pt',('Conhecimento perigoso','Livro de Regras, cap. 3'))):
    pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence'}))}",lang)
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('.dlk');pg.wait_for_timeout(1500)
    tt=pg.locator('.dlk').first.get_attribute('title') or ''
    ok(pg.locator('.dlk').count()==3 and all(x in tt for x in W),f'[{lang}] Misticismo, Ocultismo e Cosmologia mostram o máximo e o motivo',tt[:60])
    ok(pg.locator('select[data-pick="adv"] option[title]').count()>10,f'[{lang}] cada Vantagem da lista tem a descrição ao passar o mouse')
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('.drank');pg.wait_for_timeout(1200);pg.click('.drank summary')
    t=pg.locator('.drank').inner_text();ok(('Lavos' in t) and (('Main' in t) or ('Principais' in t)),f'[{lang}] “O que você bebeu” lista os ingredientes da poção atual',t[:70])
  ok(not errs,'sem erros',errs[:2]);b.close()
