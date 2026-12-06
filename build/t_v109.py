"""bm-v109: ficha — aba que falha não derruba a ficha, travar construção, salvo há N s, desfazer/refazer e idioma da impressão."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,W in [('en',('Saved','Lock build','could not be calculated')),('pt',('Salvo','Travar construção','não pôde ser calculado'))]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence'}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="roll"]',timeout=15000);pg.wait_for_timeout(300)
    pg.locator('[data-act="roll"]').first.click();pg.wait_for_timeout(200)
    ok(pg.locator('#svst').inner_text().startswith(W[0]),f'[{lang}] indicador de salvo',pg.locator('#svst').inner_text())
    # desfazer/refazer
    st=lambda:pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).name")
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('#nm',timeout=15000);pg.fill('#nm','Caio Novo');pg.locator('#nm').dispatch_event('change');pg.wait_for_timeout(300)
    nm=st();pg.evaluate("document.activeElement.blur()");pg.keyboard.press('Control+z');pg.wait_for_timeout(300)
    ok(nm=='Caio Novo' and st()=='Caio',f'[{lang}] Ctrl+Z desfaz a última mudança',(nm,st()))
    pg.keyboard.press('Control+y');pg.wait_for_timeout(300);ok(st()=='Caio Novo',f'[{lang}] Ctrl+Y refaz',st())
    # travar construção
    pg.locator('[data-act="lock"]').click();pg.wait_for_timeout(300)
    ok(pg.locator('#vbuild .lockn').count()==1 and pg.locator('#vbuild input:not([disabled])').count()==0,f'[{lang}] construção travada')
    ok(W[1] in pg.locator('#lockb').inner_text() and pg.locator('#lockb').get_attribute('aria-pressed')=='true',f'[{lang}] botão marca travado')
    pg.locator('[data-act="lock"]').click();pg.wait_for_timeout(300);ok(pg.locator('#vbuild input:not([disabled])').count()>0,f'[{lang}] destravar libera')
    # aba que falha
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="roll"]',timeout=15000)
    pg.evaluate("localStorage.setItem('bm-test-fail','gear')")
    pg.locator('#tg').click();pg.wait_for_timeout(600)
    t=pg.locator('main').inner_text();ok(W[2] in t and 'teste de falha' in t,f'[{lang}] aba com erro mostra aviso em vez de quebrar',t[:80])
    pg.evaluate("localStorage.removeItem('bm-test-fail')");pg.locator('#tp').click();pg.wait_for_timeout(400);ok(pg.locator('[data-act="roll"]').count()>0,f'[{lang}] as outras abas seguem funcionando')
    ok(pg.locator('.tabs a').count()>=6,f'[{lang}] abas continuam funcionando')
    pg.close()
  # fichas com listas ou campos corrompidos (código colado, versão antiga) abrem sem erro
  for bad in ["{inv:[null]}","{art:[null]}","{jr:[null]}","{attr:null}","{bg:'x'}","{log:null}"]:
    pg=b.new_page();e2=[];pg.on('pageerror',lambda e:e2.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify(Object.assign({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence'}},{bad})))")
    for tab in ['gear','journal','play','build']:pg.goto(B+'ficha.html#'+tab);pg.wait_for_timeout(400)
    ok(not e2,f'ficha corrompida {bad} abre sem erro',e2[:1]);pg.close()
  ok(not [e for e in errs if 'teste de falha' not in e],'sem erros de página',errs[:2]);b.close()
