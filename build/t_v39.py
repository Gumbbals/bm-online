"""bm-v38: Caminhos por grupo na criação guiada, com vizinhos e regra de troca."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html#/criar');pg.wait_for_selector('#steps button',timeout=15000);pg.locator('#steps button[data-go="1"]').click()
    pg.wait_for_selector('.pcards .pgrp',timeout=15000)
    ok(pg.locator('.pcards .pgrp').count()==9 and pg.locator('.pcards .pcard').count()==22,f'[{lang}] 22 Caminhos em 9 grupos',pg.locator('.pcards .pgrp').count())
    pg.locator('.pcard[data-path="Sun"]').click();pg.wait_for_timeout(500)
    t=pg.locator('main').text_content();ok(('Vizinhos' in t or 'Neighbors' in t) and ('Sequência 4' in t or 'Sequence 4' in t),f'[{lang}] Sol: vizinhos e troca na Seq. 4')
    pg.locator('.pcard[data-path="Door"]').click();pg.wait_for_timeout(500)
    t=pg.locator('main').text_content();ok('Sequência 3' in t or 'Sequence 3' in t,f'[{lang}] Porta: troca só a partir da Seq. 3')
    pg.locator('.pcard[data-path="Wheel of Fortune"]').click();pg.wait_for_timeout(500)
    t=pg.locator('main').text_content();ok('Único Caminho' in t or 'Only Pathway' in t,f'[{lang}] Roda da Fortuna: sem vizinho')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
