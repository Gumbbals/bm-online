"""bm-v79/v80: apresentação na home, FAQ do Beyonder, PDFs por idioma, datas por extenso, sépia e cabeçalho fixo."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,word in [('pt','dezembro'),('en','December')]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html');pg.wait_for_selector('.hintro a',timeout=15000)
    ok('Lord of the Mysteries' in pg.locator('.hintro').inner_text(),f'[{lang}] frase de apresentação na home')
    pg.click('.hintro a');pg.wait_for_selector('#q-beyonder',timeout=15000)
    ok(pg.locator('#q-beyonder').get_attribute('open') is not None,f'[{lang}] link abre "O que é um Beyonder"')
    pg.goto(B+'index.html#/sobre');pg.wait_for_timeout(1200)
    hs=pg.eval_on_selector_all('a[href*="drive.google.com"]','e=>e.map(a=>a.href)')
    ok(any('14tvmvbds' in h for h in hs) and any('12HALw0' in h for h in hs),f'[{lang}] PDFs separados por idioma',len(hs))
    d=pg.evaluate("import('/js/util.js').then(m=>m.fmtDate(Date.UTC(2026,11,5,15)))");ok(word in d,f'[{lang}] data com mês por extenso',d)
    pg.goto(B+'index.html#/compendio/caminhos/Fool/9');pg.wait_for_selector('[data-rse]',timeout=20000);pg.click('[data-rse]');pg.wait_for_timeout(200)
    bg=pg.evaluate("getComputedStyle(document.getElementById('cards')).backgroundColor");ok(bg=='rgb(34, 26, 18)',f'[{lang}] leitura em sépia',bg)
    pg.click('[data-rse]');pg.close()
  pg=b.new_page();pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt')")
  pg.goto(B+'index.html#/compendio/tabelas');pg.wait_for_selector('details.tbx summary',timeout=20000);pg.locator('details.tbx summary').first.click();pg.wait_for_selector('.tw thead th',timeout=20000)
  ok(pg.evaluate("getComputedStyle(document.querySelector('.tw thead th')).position")=='sticky','cabeçalho de tabela fixo')
  ok(not errs,'sem erros',errs[:2]);b.close()
