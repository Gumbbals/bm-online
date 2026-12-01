"""Offline e atualização: o site e a ficha abrem sem rede depois da 1ª visita; versão nova mostra aviso."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context();pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.setItem('bm-tour-done','1')")
  pg.goto(B+'index.html#/')
  for _ in range(60):
    if pg.evaluate("!!(navigator.serviceWorker&&navigator.serviceWorker.controller)"):break
    pg.wait_for_timeout(250)
  pg.wait_for_timeout(2500)
  n=pg.evaluate("caches.keys().then(k=>Promise.all(k.map(x=>caches.open(x).then(c=>c.keys())))).then(a=>a.flat().length)");ok(n>=30,'pré-cache instalado',n)
  c.set_offline(True)
  try:
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(2500);t=pg.inner_text('main')
    ok(len(t)>40,'offline: site abre e mostra a lista de fichas',t[:60].replace('\n',' | '))
    pg.goto(B+'index.html#/compendio');pg.wait_for_timeout(2500);ok('Compêndio' in pg.inner_text('main') or 'Compendium' in pg.inner_text('main'),'offline: compêndio abre')
    pg.goto(B+'ficha.html#build');pg.wait_for_timeout(2500);ok(pg.query_selector('#nm') is not None,'offline: ficha abre')
  finally:c.set_offline(False)
  pg.goto(B+'index.html#/');pg.wait_for_timeout(1500)
  pg.evaluate("dispatchEvent(new Event('bm-sw-update'))");pg.wait_for_timeout(200)
  ok(pg.query_selector('#upd') is not None and ('reload' in pg.text_content('#upd').lower() or 'recarregar' in pg.text_content('#upd').lower()),'aviso de versão nova aparece',pg.inner_text('#upd') if pg.query_selector('#upd') else '')
  pg.click('#upd .x');ok(pg.query_selector('#upd') is None,'aviso fecha')
  ok(not errs,'sem erros',errs[:3])
  b.close()
