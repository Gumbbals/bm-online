"""bm-v43: fixar rolagens rápidas."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['en','pt']:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate("s=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',s);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Ana',tier:'Low Sequence',path:'Fool'}))}",lang)
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-qp]',timeout=15000)
    st=lambda:pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    lab=pg.locator('[data-qr="2"]').text_content()
    pg.locator('[data-qp="2"]').click();pg.wait_for_timeout(400)
    ok(len(st().get('_qp') or [])==1 and pg.locator('[data-qr="0"]').text_content()==lab and pg.locator('[data-qp="0"]').get_attribute('aria-pressed')=='true',f'[{lang}] fixar leva a rolagem para o topo',lab)
    pg.locator('[data-qp="0"]').click();pg.wait_for_timeout(400);ok(not (st().get('_qp') or []),f'[{lang}] soltar tira')
    pg.locator('[data-qr="0"]').click();pg.wait_for_timeout(800);ok(pg.locator('#out').inner_text().strip()!='',f'[{lang}] tocar na rolagem continua rolando',pg.locator('#out').inner_text()[:60])
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
