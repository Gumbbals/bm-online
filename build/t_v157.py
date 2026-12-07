"""bm-v140: aviso do custo da troca de Caminho em jogo (93) e glossário do livro na criação guiada (107)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('en','pt'):
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Ana',tier:'High Sequence',buy:3,path:'Door',det:4,perm:[{from:'Fool',to:'Door',at:3,ok:true,c:true}]}))}",lang)
    pg.goto(B+'ficha.html#build');pg.wait_for_timeout(1500)
    t=pg.locator('.card:has(h2:text-is("'+('Multiple pathways' if lang=='en' else 'Múltiplos caminhos')+'"))').first.text_content()
    ok(('difficulty 10 (yours: 4)' in t and '2 Transgression Points' in t) if lang=='en' else ('dificuldade 10 (a sua: 4)' in t and '2 Pontos de Transgressão' in t),T+' troca de Caminho avisa o custo em jogo, com a regra citada (93)',t[-260:])
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 107: glossário na criação guiada
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-wiz',JSON.stringify({{step:2,d:{{tier:'Low Sequence',path:'Fool',buy:0,det:1,detT:1}}}}))")
    pg.goto(B+'index.html#/criar');pg.wait_for_selector('#body .gl',timeout=15000);pg.wait_for_timeout(500)
    g=pg.locator('#body .gl').all_text_contents()
    ok(len(g)>=1 and len(g)==len(set(g)),T+' termos do livro sublinhados, só o primeiro uso de cada (107)',g)
    pg.locator('#body .gl').first.click();pg.wait_for_selector('.glpop')
    t=pg.locator('.glpop').text_content()
    ok(('Glossário essencial' if lang=='pt' else 'Essential Glossary') in t,T+' abre a definição do Glossário essencial do livro',t[:120])
    ok(pg.locator('#body .gl').first.get_attribute('aria-expanded')=='true',T+' o botão diz que está aberto')
    pg.keyboard.press('Escape');pg.wait_for_timeout(100)
    ok(pg.locator('.glpop').count()==0,T+' Esc fecha')
    pg.close()
  m=b.new_page(viewport={'width':360,'height':800});m.on('pageerror',lambda e:errs.append(str(e)));m.goto(B+'robots.txt');m.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-wiz',JSON.stringify({step:2,d:{tier:'Low Sequence',path:'Fool',buy:0,det:1,detT:1}}))");m.goto(B+'index.html#/criar');m.wait_for_selector('#body .gl',timeout=15000);m.locator('#body .gl').first.click()
  ok(m.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  ok(not errs,'sem erros',errs[:2]);b.close()
