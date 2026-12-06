"""Criação guiada de Alta Sequência mostra o card de múltiplos caminhos na etapa da Sequência e leva a troca para a ficha."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':900});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','en');localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-tour-done','1')")
  pg.goto(B+'index.html#/criar');pg.wait_for_timeout(3000)
  hi=pg.locator('main button.opt:has-text("High Sequence")')
  ok(hi.count()>0,'opção Alta Sequência na etapa 1')
  if hi.count():hi.first.click();pg.wait_for_timeout(400)
  pg.locator('main button:has-text("Next")').last.click();pg.wait_for_timeout(800)
  sun=pg.locator('main button.pcard[data-path="Sun"]');(sun.first.click() if sun.count() else None);pg.wait_for_timeout(300)
  pg.locator('main button:has-text("Next")').last.click();pg.wait_for_timeout(1500)
  seq4=pg.locator('main button.opt:has-text("Sequence 4")')
  try:seq4.first.wait_for(timeout=20000)
  except Exception:pass
  ok(seq4.count()>0,'Sequência 4 disponível')
  if seq4.count():seq4.first.click();pg.wait_for_timeout(2500)
  fr=next((f for f in pg.frames if 'ficha.html' in f.url),None)
  for _ in range(40):
    if fr and fr.evaluate("[...document.querySelectorAll('#vbuild > .card')].some(c=>c.offsetParent!==null&&/Multiple pathways/.test((c.querySelector('h2')||{}).textContent||''))"):break
    pg.wait_for_timeout(500)
  vis=fr.evaluate("[...document.querySelectorAll('#vbuild > .card')].filter(c=>c.offsetParent!==null).map(c=>(c.querySelector('h2')||{}).textContent||'')") if fr else []
  ok(any('Multiple pathways' in v for v in vis),'card de múltiplos caminhos visível na etapa da Sequência',vis)
  ok(pg.evaluate("!document.getElementById('fb').hidden"),'quadro da ficha aparece nessa etapa')
  if fr:
    fr.click('button[data-act="pmadd"]');pg.wait_for_timeout(1500)
    n=fr.evaluate("(S.perm||[]).length") if False else None
  for i in range(8):
    if pg.locator('main button:has-text("Curious")').count():pg.locator('main button:has-text("Curious")').first.click();pg.wait_for_timeout(300)
    # Determinação à altura da Sequência (bm-v88: erro de regra do passo segura o Próximo)
    if pg.locator('main [data-det="1"]').count():
      for _ in range(9):pg.locator('main [data-det="1"]').first.click();pg.wait_for_timeout(120)
    h=(pg.locator('main h2').all_inner_texts())[:1]
    if h and 'Review' in h[0]:break
    pg.locator('main button:has-text("Next")').last.click();pg.wait_for_timeout(2000)
  cb=pg.locator('main button:has-text("Create")')
  if cb.count():cb.last.click();pg.wait_for_timeout(4000)
  st=pg.evaluate("(()=>{const o=JSON.parse(localStorage.getItem('bm-site-sheets')||'{}');const k=Object.keys(o).pop();return k?o[k].data:null})()")
  ok(st and len(st.get('perm') or [])==1 and st.get('tier')=='High Sequence' and st['perm'][0]['from']=='Sun','troca registrada na criação chega à ficha criada',st and (st.get('perm'),st.get('tier'),st.get('path'),st.get('buy')))
  ok(not errs,'sem erros',errs[:2])
  b.close()
