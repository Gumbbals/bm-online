"""bm-v40: marcos do personagem no Diário (poção registra Sequência, Caminho, sessão e data; desfazer apaga)."""
from playwright.sync_api import sync_playwright
import json
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['en','pt']:
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    st={'sv':2,'name':'INRI','tier':'Mid Sequence','buy':2,'path':'Death','det':6,'detT':6,'dig':100,'sess':3}
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({json.dumps(st)}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="drink"]',timeout=15000)
    pg.evaluate("document.querySelector('[data-act=drink]').click()");pg.wait_for_timeout(400);pg.evaluate("const g=document.getElementById('d_gm');if(g&&!g.checked){g.checked=true;g.dispatchEvent(new Event('change',{bubbles:true}))};document.querySelector('[data-act=dodrink]').click()");pg.wait_for_timeout(800)
    s=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");m=s.get('mil') or []
    ok(len(m)==1 and m[0]['q']==4 and m[0]['s']==3 and m[0]['p']=='Death',f'[{lang}] poção registra o marco',m)
    pg.goto(B+'ficha.html#journal');pg.wait_for_selector('.mil li',timeout=15000)
    t=pg.locator('.mil').text_content();ok(('Sequence 4' in t) if lang=='en' else ('Sequência 4' in t and 'Sessão 3' in t),f'[{lang}] Diário mostra os marcos',t[:120])
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="undodrink"]',timeout=15000);pg.evaluate("document.querySelector('[data-act=undodrink]').click()");pg.wait_for_timeout(600)
    s=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");ok(not s.get('mil'),f'[{lang}] desfazer a poção apaga o marco',s.get('mil'))
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
