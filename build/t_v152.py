"""bm-v134: retrato da Forma de Criatura Mítica entra no lugar do retrato enquanto a forma está ativa (149)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
PX='data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='
PY='data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=='
def load(pg,lang,mcf):
  pg.goto(B+'robots.txt');pg.evaluate("a=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',a[0]);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Caio',path:'Sun',tier:'High Sequence',mcf:a[1],ico:a[2],pic:a[2],icoM:a[3],picM:a[3]}))}",[lang,mcf,PX,PY])
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('#avb',timeout=15000);pg.wait_for_timeout(800)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('en','pt'):
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    load(pg,lang,False)
    ok(pg.locator('#avb img').get_attribute('src')==PX,T+' forma desligada: retrato de sempre')
    ok(pg.locator('[data-pic="open"][data-pm="1"]').count()==1,T+' a Forma Mítica tem botão para o retrato da forma (149)')
    load(pg,lang,True)
    ok(pg.locator('#avb img').get_attribute('src')==PY and 'mfav' in (pg.locator('#avb').get_attribute('class') or ''),T+' forma ativa: retrato da forma no lugar')
    pg.locator('[data-pic="open"][data-pm="1"]').click();pg.wait_for_selector('#pec')
    h=pg.locator('#ov h2').first.text_content()
    ok(h==('Mythical Creature Form portrait' if lang=='en' else 'Retrato da Forma de Criatura Mítica'),T+' o editor abre para o retrato da forma',h)
    pg.locator('[data-pic="rm"]').click();pg.wait_for_timeout(300)
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    ok(not st.get('icoM') and st.get('ico')==PX,T+' remover o da forma não mexe no retrato de sempre')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 161: fórmulas conhecidas, separadas do que o personagem carrega
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('en','pt'):
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',inv:[{n:'Clown potion',q:1,s:1}]}))}",lang)
    pg.goto(B+'ficha.html#mystic');pg.wait_for_selector('.kfc',timeout=15000)
    pg.select_option('#kfn','8');pg.click('[data-act="kfadd"]');pg.wait_for_timeout(300)
    pg.select_option('#kfn','7');pg.click('[data-act="kfadd"]');pg.wait_for_timeout(300)
    rows=pg.locator('.kfr').all_text_contents()
    ok(len(rows)==2,T+' anota duas fórmulas conhecidas (161)',rows)
    ok(('Potion in the inventory' if lang=='en' else 'Poção no inventário') in rows[0] and ('Formula only' if lang=='en' else 'Só a fórmula') in rows[1],T+' a que está no inventário aparece como carregada; a outra, só fórmula',rows)
    pg.click('[data-act="kfadd"]');pg.wait_for_timeout(200)
    ok(pg.locator('.kfr').count()==2,T+' não repete a mesma fórmula')
    pg.close()
  m=b.new_page(viewport={'width':360,'height':800});m.on('pageerror',lambda e:errs.append(str(e)));m.goto(B+'robots.txt');m.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',kf:[{p:'Fool',n:8}]}))");m.goto(B+'ficha.html#mystic');m.wait_for_selector('.kfc',timeout=15000)
  ok(m.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  ok(not errs,'sem erros',errs[:2]);b.close()
