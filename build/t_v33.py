"""bm-v32: Usos e cargas na aba Jogo."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['en','pt']:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate("s=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',s);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Ana',tier:'Low Sequence',path:'Fool',ctr:[{n:'Flaming Jump',v:2,m:2,r:'scene'},{n:'Talisman',v:3,m:3,r:'day'}]}))}",lang)
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="ctrdn"]',timeout=15000)
    st=lambda:pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).ctr")
    pg.locator('[data-act="ctrdn"][data-ci="0"]').click();pg.locator('[data-act="ctrdn"][data-ci="1"]').click();pg.wait_for_timeout(300)
    ok([c['v'] for c in st()]==[1,2],f'[{lang}] usar desconta',[c['v'] for c in st()])
    pg.locator('[data-act="ctrdn"][data-ci="0"]').click();pg.locator('[data-act="ctrdn"][data-ci="0"]').click();pg.wait_for_timeout(300);ok(st()[0]['v']==0,f'[{lang}] não fica negativo')
    pg.locator('[data-act="newscene"]').click();pg.wait_for_timeout(300);ok([c['v'] for c in st()]==[2,2],f'[{lang}] nova cena recarrega só os de cena',[c['v'] for c in st()])
    pg.locator('[data-act="addctr"]').click();pg.wait_for_timeout(300);ok(len(st())==3,f'[{lang}] novo contador')
    if lang=='pt':ok('usos e cargas' in pg.locator('main').text_content().lower(),'[pt] traduzido')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
