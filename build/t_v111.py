"""bm-v111: entradas automáticas no Diário para avanço de Sequência e descida na Escada da Perda de Controle."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,W in [('en',('Loss of Control: down to Destabilization.','You are now Sequence 8')),('pt',('Perda de Controle: desceu para Desestabilização.','Sequência 8'))]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence',rung:2,_rp:0,_rl:''}}))")
    pg.goto(B+'ficha.html#journal');pg.wait_for_timeout(1500)
    jr=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).jr||[]")
    ok(any(W[0] in (e.get('x') or '') and e.get('auto') for e in jr),f'[{lang}] descida na Escada vira entrada no Diário',[e.get('x') for e in jr][:2])
    # avanço: bebe a poção da próxima Sequência
    pg.evaluate(f"localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence',dig:100,rung:0}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_timeout(1200)
    d=pg.locator('[data-act="drink"]')
    if d.count():
      d.first.click();pg.wait_for_timeout(400)
      if pg.locator('[data-act="dodrink"]').count():pg.locator('[data-act="dodrink"]').first.click();pg.wait_for_timeout(600)
    jr=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).jr||[]")
    ok(any(W[1] in (e.get('x') or '') and e.get('auto') for e in jr),f'[{lang}] avanço de Sequência vira entrada no Diário',[e.get('x','')[:80] for e in jr][:2])
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
