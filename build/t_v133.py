"""bm-v98: Volume IV no compêndio (aba Não padrão), atrás de “Conteúdo avançado” (94, 541–555, 512)."""
from playwright.sync_api import sync_playwright
import json,os
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www','data')
EN=json.load(open(os.path.join(W,'np-en.json')));PTD=json.load(open(os.path.join(W,'np-pt.json')))
ok(len(EN)==len(PTD)==20 and sum(1 for c in EN if c['t'].endswith('PATHWAY') and c['part'])==10,'Volume IV: 20 capítulos nos dois idiomas, com os dez Caminhos',len(EN))
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    T=f'[{lang}]';pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html#/compendio/naopadrao');pg.wait_for_selector('#npon',timeout=15000)
    ok(pg.locator('.npc').count()==0,T+' fica escondido atrás de “Conteúdo avançado”, com o aviso')
    pg.click('#npon');pg.wait_for_selector('.npc');ok(pg.locator('.nptoc li a').count()==20,T+' sumário com os 20 capítulos')
    pg.goto(B+'index.html#/compendio/naopadrao/3');pg.wait_for_selector('.npc table');t=pg.locator('.npc').inner_text()
    ok(('Dádiva' in t or 'Boon' in t) and pg.locator('.npc .npad').count()>0,T+' Dádiva passo a passo, com [Adaptação] marcada')
    pg.goto(B+'index.html#/compendio/naopadrao/18');pg.wait_for_selector('[data-d6]');pg.click('[data-d6]');pg.wait_for_timeout(100)
    ok(pg.locator('tr.hitr').count()==1,T+' tabela de ganchos com 1d6 rolado no site')
    pg.goto(B+'index.html#/compendio/naopadrao/19');pg.wait_for_selector('.npc');t=pg.locator('.npc').inner_text()
    ok(('GLOSSÁRIO' in t.upper() or 'GLOSSARY' in t.upper()) and ('LACUNAS' in t.upper() or 'GAPS' in t.upper()),T+' glossário e lacunas canônicas')
    pg.click('#npoff');pg.wait_for_timeout(300);ok(pg.locator('#npon').count()==1,T+' dá para esconder de novo')
    pg.set_viewport_size({'width':360,'height':800});pg.click('#npon');pg.wait_for_selector('.npc');pg.wait_for_timeout(200)
    ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),T+' 360 px sem rolagem lateral')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# itens 37 e 950: página de parceiros
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  for l,W in (('pt','Parceiros'),('en','Partners')):
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-lang','{l}')");pg.goto(B+'index.html#/parceiros');pg.wait_for_timeout(1200)
    t=pg.locator('main').inner_text();ok(W in t and 'Epoch' in t and 'Tarot Club' in t and pg.locator('a[href*="epoch-lotm"]').count()==1,f'[{l}] página de parceiros')
  ok(not errs,'sem erros (parceiros)',errs[:2]);b.close()
