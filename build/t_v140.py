"""bm-v111: ajuste manual de valores calculados com motivo, marcado em amarelo (143, 144)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('en','pt'):
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence'}))}",lang)
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('#ov-integ',timeout=15000)
    base=pg.get_attribute('#ov-integ','placeholder');pg.fill('#ov-integ','12');pg.click('[data-act="ovset"][data-k="integ"]');pg.wait_for_timeout(150)
    ok(pg.get_attribute('#ovw-integ','aria-invalid')=='true','sem motivo não ajusta')
    pg.fill('#ovw-integ','Artefato de Grau 2');pg.click('[data-act="ovset"][data-k="integ"]');pg.wait_for_timeout(200)
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");ok(st['ovr']['integ']['v']==12 and len([x for x in st['dmg']])==12,f'[{lang}] Integridade vira 12 caixas, com o motivo guardado',(base,len(st['dmg'])))
    pg.goto(B+'ficha.html#play');pg.wait_for_timeout(1200)
    ok(pg.locator('[data-v="int"] .ovrt').count()==1,f'[{lang}] selo amarelo “manual” no cartão de Integridade')
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('[data-act="ovclr"]');pg.click('[data-act="ovclr"]');pg.wait_for_timeout(200)
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");ok('ovr' not in st and len(st['dmg'])==int(base),f'[{lang}] voltar ao livro desfaz',len(st['dmg']))
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
