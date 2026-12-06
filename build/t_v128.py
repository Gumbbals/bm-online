"""bm-v93: tema Papel e Sistema (912, 913), com o contraste de cor do axe nas rotas principais nos dois temas; página de Termos (791)."""
from playwright.sync_api import sync_playwright
import os
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
AXE=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'audit','node_modules','axe-core','axe.min.js')).read()
R=['index.html#/','index.html#/fichas','index.html#/criar','index.html#/compendio/caminhos','index.html#/campanhas','index.html#/termos','index.html#/guia']
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  res={}
  for th in ('night','paper'):
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-theme','{th}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt')")
    bad=[]
    for u in R:
      pg.goto(B+u);pg.wait_for_timeout(1800);pg.add_script_tag(content=AXE)
      v=pg.evaluate("async()=>{const r=await axe.run(document,{runOnly:{type:'rule',values:['color-contrast']},resultTypes:['violations']});return r.violations.flatMap(x=>x.nodes.map(n=>n.target.join(' ')+' '+(n.any[0]&&n.any[0].data?n.any[0].data.contrastRatio:'')))}")
      if v:bad.append((u,v[:3],len(v)))
    res[th]=bad
    ok(pg.evaluate("document.documentElement.classList.contains('paper')")==(th=='paper'),f'tema {th}: classe aplicada antes do desenho')
    pg.close()
  # o tema Noite é a referência; o Papel não pode ter mais falhas de contraste que ele
  nN=sum(x[2] for x in res['night']);nP=sum(x[2] for x in res['paper'])
  ok(nP<=nN,'tema Papel sem mais falhas de contraste que o Noite',(nN,nP,res['paper'][:2]))
  pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.emulate_media(color_scheme='light')
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-theme','system');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
  pg.goto(B+'index.html#/');pg.wait_for_timeout(1200);ok(pg.evaluate("document.documentElement.classList.contains('paper')"),'Sistema com aparelho claro abre no Papel')
  pg.emulate_media(color_scheme='dark');pg.wait_for_timeout(300);ok(not pg.evaluate("document.documentElement.classList.contains('paper')"),'e volta à Noite quando o aparelho escurece')
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')");pg.goto(B+'index.html#/');pg.wait_for_timeout(1200)
  t0=pg.locator('#thb').inner_text();pg.click('#thb');pg.wait_for_timeout(200)
  ok(pg.evaluate("document.documentElement.classList.contains('paper')") and t0!=pg.locator('#thb').inner_text(),'o botão Tema do rodapé troca para Papel',t0)
  for l,W in (('pt','Termos de uso'),('en','Terms of use')):
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-lang','{l}')");pg.goto(B+'index.html#/termos');pg.wait_for_timeout(1200)
    ok(W in pg.locator('main').inner_text(),f'[{l}] página de Termos')
  ok(not errs,'sem erros',errs[:2]);b.close()
