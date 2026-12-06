"""bm-v59: recursos que não podem regredir (docs/nao-regredir.md), num teste só:
Permutabilidade (grupo do Tolo a partir da Seq. 3, demais a partir da Seq. 4), Suprimir Dor e Resistir com a Determinação
máxima efetiva (Determinação − Sanidade perdida), Grande Antigo fora da criação comum, vários Caminhos e "Levar meus dados e ir"."""
from playwright.sync_api import sync_playwright
import re
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[];pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  def load(st,tab='play'):
    pg.goto(B+'robots.txt');pg.evaluate("s=>{localStorage.clear();localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify(s))}",dict(sv=2,name='Teste',**st))
    pg.goto(B+'ficha.html#'+tab);pg.wait_for_timeout(1600)
  has=lambda t:pg.locator('h2',has_text=t).count()>0
  load(dict(path='Fool',tier='High Sequence',buy=0));ok(not has('Permutability'),'Tolo na Seq. 4: troca de Caminho ainda fechada')
  load(dict(path='Fool',tier='High Sequence',buy=1));ok(has('Permutability'),'Tolo na Seq. 3: troca de Caminho aberta')
  load(dict(path='Sun',tier='High Sequence',buy=0));ok(has('Permutability'),'Sol na Seq. 4: troca de Caminho aberta')
  load(dict(path='Sun',tier='Mid Sequence',buy=0));ok(not has('Permutability'),'Sol na Seq. 7: fechada')
  # Determinação 6 com 2 de Sanidade perdida: 4 dados efetivos
  load(dict(path='Sun',tier='Low Sequence',det=6,detT=6,san=2,dmg=['L']*6),'play')
  t=pg.locator('[data-act="pain"]').first.text_content() if pg.locator('[data-act="pain"]').count() else ''
  ok(t.startswith('Suppress Pain (4 dice'),'Suprimir Dor usa a Determinação máxima efetiva',t)
  t=pg.locator('[data-act="resist"]').first.text_content() if pg.locator('[data-act="resist"]').count() else ''
  ok(t.startswith('Resist (4 dice'),'Resistir usa a Determinação máxima efetiva',t)
  # Grande Antigo nunca na criação comum: o passo de Caminho do assistente não oferece
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
  pg.goto(B+'index.html#/criar');pg.wait_for_timeout(2500)
  ok(not re.search(r'Grande Antigo|Great Old One',pg.locator('main').inner_text()),'criação guiada sem Grande Antigo')
  # "Levar meus dados e ir" continua no código do aviso de mudança de domínio
  src=pg.evaluate("fetch('/js/move.js').then(r=>r.text())")
  ok('Levar meus dados e ir' in src and 'Bring my data and go' in src,'"Levar meus dados e ir" nos dois idiomas')
  ok(not errs,'sem erros',errs[:2]);b.close()
