"""bm-v136: habilidade canônica separada da adaptação para o jogo, com selo, no compêndio e na ficha (378)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    pg.goto(B+'index.html#/compendio/caminhos/Abyss');pg.wait_for_selector('.acard',timeout=15000);pg.wait_for_timeout(500)
    n=pg.locator('.acard .adpn').count()
    t=pg.locator('.acard .adpn').first.text_content() if n else ''
    ok(n>=1 and t.startswith('Adaptação' if lang=='pt' else 'Adaptation'),T+' no compêndio, a adaptação sai do texto e ganha selo (378)',t[:90])
    body=' '.join(pg.locator('.acard > p:not(.adpn)').all_text_contents())
    ok('[Adapta' not in body,T+' o texto canônico fica sem o colchete')
    q=b.new_page();q.on('pageerror',lambda e:errs.append(str(e)))
    q.goto(B+'robots.txt');q.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Abyss',tier:'Low Sequence'}))}",lang)
    q.goto(B+'ficha.html#play');q.wait_for_selector('.abtx',timeout=15000)
    for _ in range(30):
      if q.locator('.adpn').count():break
      q.wait_for_timeout(300)
    t=q.locator('.adpn').first.text_content() if q.locator('.adpn').count() else ''
    ok(t.startswith('Adaptação' if lang=='pt' else 'Adaptation'),T+' na ficha, a adaptação também fica separada, com selo',t[:90])
    if lang=='pt':
      main=q.locator('.abtx').first.text_content()
      ok(' the ' not in main and '[Adapta' not in main,'[pt] o texto da habilidade continua traduzido',main[:80])
    q.close();pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
