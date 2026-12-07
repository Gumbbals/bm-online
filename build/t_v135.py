"""bm-v100: criação guiada mostra os Atributos e Habilidades que os poderes das Sequências 9 a 7 usam (79, 81) e explica Espiritualidade e Integridade pelo perfil (106)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
WK='bm-wiz'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def go(n):
      pg.evaluate("n=>{localStorage.setItem(WK,JSON.stringify({step:n,d:{tier:'Low Sequence',path:'Visionary',buy:0,det:1,detT:1}}))}".replace('WK',repr(WK)),n);pg.goto(B+'robots.txt');pg.goto(B+'index.html#/criar');pg.wait_for_timeout(2500)
    go(2)
    t=pg.locator('#body').inner_text()
    ok(('reserva gasta' in t) if lang=='pt' else ('reserve you spend' in t),T+' passo da Sequência explica Espiritualidade e Integridade',t[:0])
    go(4)
    for _ in range(20):
      if pg.locator('.wuse').count():break
      pg.wait_for_timeout(250)
    t=pg.locator('.wuse').inner_text() if pg.locator('.wuse').count() else ''
    ok(('Sabedoria' in t or 'Percepção' in t) if lang=='pt' else ('Wisdom' in t or 'Perception' in t),T+' passo dos Atributos mostra os usados pelos poderes 9–7',t[:160])
    go(5)
    for _ in range(20):
      if pg.locator('.wuse').count():break
      pg.wait_for_timeout(250)
    t=pg.locator('.wuse').inner_text() if pg.locator('.wuse').count() else ''
    ok('×' in t and ('Dica' in t or 'hint' in t),T+' passo das Habilidades mostra as citadas, como dica',t[:120])
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
