"""bm-v88: criação guiada barra o Próximo só com erro de regra do passo (66), avisa que Vantagens e Defeitos são opcionais (67)
e guarda o “por que este Caminho” como primeira entrada do Diário (113)."""
from playwright.sync_api import sync_playwright
import json
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    T=f'[{lang}]';pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    # passo 4 (Determinação) numa Sequência 7 com Determinação 1: erro de regra do passo
    pg.evaluate("localStorage.setItem('bm-wiz',JSON.stringify({step:3,d:{tier:'Mid Sequence',path:'Fool',buy:0,det:1,detT:1}}))")
    pg.goto(B+'index.html#/criar');pg.wait_for_selector('#nx',timeout=20000);pg.wait_for_timeout(2500)
    issues=pg.evaluate("document.querySelector('#bud').textContent")
    pg.click('#nx');pg.wait_for_timeout(500)
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-wiz')).step")
    ok(st==3,T+' erro de regra do passo segura o Próximo',issues[:80])
    ok(pg.locator('.isslist').count()==1,T+' e abre a lista dizendo o que falta')
    # sem erro: avança
    pg.evaluate("localStorage.setItem('bm-wiz',JSON.stringify({step:1,d:{tier:'Low Sequence',path:'Fool',buy:0,det:1,detT:1}}))")
    pg.goto(B+'robots.txt');pg.goto(B+'index.html#/criar');pg.wait_for_selector('textarea[data-tx="why"]',timeout=20000);pg.wait_for_timeout(1500)
    pg.fill('textarea[data-tx="why"]','Quero entender o que ouvi no sonho.' if lang=='pt' else 'I want to understand the voice in my dream.')
    pg.click('#nx');pg.wait_for_timeout(500);ok(pg.evaluate("JSON.parse(localStorage.getItem('bm-wiz')).step")==2,T+' sem erro, o Próximo avança')
    pg.evaluate("(()=>{const w=JSON.parse(localStorage.getItem('bm-wiz'));w.step=6;localStorage.setItem('bm-wiz',JSON.stringify(w))})()")
    pg.goto(B+'robots.txt');pg.goto(B+'index.html#/criar');pg.wait_for_selector('.wopt',timeout=20000)
    ok(('opcionais' if lang=='pt' else 'optional') in pg.locator('.wopt').inner_text(),T+' passo de antecedentes diz que Vantagens e Defeitos são opcionais')
    pg.evaluate("(()=>{const w=JSON.parse(localStorage.getItem('bm-wiz'));w.step=7;w.d.name='Teste Why';localStorage.setItem('bm-wiz',JSON.stringify(w))})()")
    pg.goto(B+'robots.txt');pg.goto(B+'index.html#/criar');pg.wait_for_selector('#fin',timeout=20000);pg.wait_for_timeout(1500)
    pg.click('#fin');[pg.wait_for_timeout(250) for _ in range(80) if not pg.evaluate("location.hash").startswith('#/ficha/')];pg.wait_for_timeout(1500)
    all_=pg.evaluate("JSON.parse(localStorage.getItem('bm-site-sheets')||'{}')")
    rec=[v for v in all_.values() if v.get('name')=='Teste Why']
    jr=(rec[0]['data'].get('jr') if rec else None) or []
    ok(jr and jr[-1 if False else 0].get('why') and ('sonho' in jr[0]['x'] or 'dream' in jr[0]['x']),T+' “por que este Caminho” vira a primeira entrada do Diário',jr[:1])
    fr=pg.frame_locator('iframe.frame');pg.wait_for_timeout(1500)
    pg.close()
  q=b.new_page();q.goto(B+'robots.txt');q.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-lang','pt');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',abil:{Dodge:2}}))")
  q.goto(B+'ficha.html#build');q.wait_for_selector('.cpools');q.wait_for_timeout(1500);t=q.locator('.cpools').inner_text()
  ok('Destreza + Esquiva 3' in t and 'Percepção + Investigação' in t,'paradas comuns já somadas enquanto se distribui (84)',t[:80])
  ok(not errs,'sem erros',errs[:2]);b.close()
