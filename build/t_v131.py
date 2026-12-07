"""bm-v96: lápide do personagem morto (218) e tempo de leitura nos guias (576)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,W in (('pt',('Em memória','Ritual proibido','Ele sorriu')),('en',('In memoriam','Forbidden ritual','Ele sorriu'))):
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Old Neil',path:'Fool',tier:'Low Sequence',jr:[{t:'S3',x:'Ele sorriu ao fechar a porta.'}]}))}",lang)
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('[data-act="rip"]');pg.wait_for_timeout(1200)
    pg.click('[data-act="rip"]');pg.fill('#ripc',W[1]);pg.click('[data-act="dorip"]');pg.wait_for_timeout(500)
    t=pg.locator('#vbuild .ripc').inner_text();ok(all(w in t for w in W),f'[{lang}] lápide com data, causa e a última entrada do Diário',t[:80])
    for tab in ('#tp','#tg','#tj'):
      pg.click(tab);pg.wait_for_timeout(300)
    ok(pg.locator('.ripc').count()==1,f'[{lang}] a lápide aparece nas outras abas')
    pg.click('#tb');pg.wait_for_timeout(300);pg.click('[data-act="rip"]');pg.wait_for_timeout(300)
    ok(pg.locator('.ripc').count()==0 and not pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).rip"),f'[{lang}] dá para desfazer')
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1')")
    pg.goto(B+'index.html#/guia');pg.wait_for_timeout(1200);h=pg.locator('.gcard').first.get_attribute('href');pg.goto(B+'index.html'+h);pg.wait_for_selector('.rtime',timeout=15000)
    ok(('min de leitura' if lang=='pt' else 'min to read') in pg.locator('.rtime').inner_text(),f'[{lang}] guia mostra o tempo de leitura')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
