"""bm-v64: mapa do site sem JavaScript."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(java_script_enabled=False);pg=c.new_page()
  pg.goto(B+'index.html');hs=pg.eval_on_selector_all('footer .nojs a','e=>e.map(a=>a.getAttribute("href"))') if False else None
  html=pg.content()
  ok('href="caminhos/"' in html and 'href="en/pathways/"' in html,'links para o compêndio estático sem JavaScript')
  ok(pg.locator('footer nav[aria-label]').count()==1,'mapa do site visível sem JavaScript',pg.locator('footer nav[aria-label]').count())
  for u in ['caminhos/','en/pathways/']:
    r=pg.goto(B+u);ok(r.status==200,f'{u} responde 200',r.status)
  c.close();c=b.new_context();pg=c.new_page();pg.goto(B+'index.html');pg.wait_for_timeout(800)
  ok(not pg.locator('footer .nojs').is_visible(),'com JavaScript o bloco não aparece')
  b.close()
