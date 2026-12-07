"""bm-v97: catálogo de Artefatos Selados do Volume III no compêndio (521–525, 529, 530, 533, 536, 538–540)."""
from playwright.sync_api import sync_playwright
import json,os
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www','data')
EN=json.load(open(os.path.join(W,'art-en.json')));PTD=json.load(open(os.path.join(W,'art-pt.json')))
ok(len(EN)==len(PTD)>=240 and all(a['k']==b['k'] and a['id']==b['id'] for a,b in zip(EN,PTD)),'catálogo PT e EN com as mesmas entradas',len(EN))
ok(all(a['m'] for a in EN) and sum(1 for a in EN if a['t']=='art' and a['f'])>100,'toda entrada tem Efeito Principal; artefatos com Defeito')
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    T=f'[{lang}]';pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-site-sheets',JSON.stringify({{Lart:{{name:'Klein Moretti',path:'Fool',seq:9,tier:'Low Sequence',sum:{{}},data:{{sv:2,name:'Klein Moretti',path:'Fool',tier:'Low Sequence',inv:[]}},v:1,rev:0,created:Date.now(),updated:Date.now()}}}}))")
    pg.goto(B+'index.html#/compendio/artefatos');pg.wait_for_selector('.artc',timeout=20000)
    ok(pg.locator('.artc').count()==40,T+' lista os primeiros 40 e oferece mais')
    pg.select_option('#ag','0');pg.wait_for_timeout(200);ok(pg.locator('.artc').count()==19 and pg.locator('.artid').first.inner_text().startswith('0-'),T+' filtro por Grau 0 com código de catálogo')
    pg.select_option('#ag','');pg.select_option('#aw','CoI');pg.wait_for_timeout(200);n=pg.locator('#an').inner_text();ok(n.endswith(('de 92','of 92')),T+' filtro por obra (CoI separado de LotM)',n)
    pg.select_option('#aw','');pg.select_option('#ap','Fool');pg.wait_for_timeout(200);ok(pg.locator('.artc').count()>=10,T+' filtro por Caminho')
    pg.select_option('#ap','');pg.fill('#aq','veneno' if lang=='pt' else 'poison');pg.wait_for_timeout(300);ok(pg.locator('.artc').count()>=5,T+' busca por efeito',pg.locator('#an').inner_text())
    pg.fill('#aq','');pg.goto(B+'index.html#/compendio/artefatos/'+str([a['k'] for a in EN if a['id']=='2-049'][0]));pg.wait_for_selector('#art-'+str([a['k'] for a in EN if a['id']=='2-049'][0])+'[open]',timeout=15000)
    c=pg.locator('.artc[open]').first;t=c.inner_text()
    ok(('Defeito' in t or 'Flaw' in t) and ('Protocolo de Selagem' in t or 'Sealing Protocol' in t) and c.locator('.artflaw').count()==1,T+' link direto abre a ficha com Defeito em destaque e Protocolo')
    ok(c.locator('.artrel').count()==1,T+' selo de confiabilidade em cada ficha')
    c.locator('[data-aadd]').click();pg.wait_for_selector('[data-apick]');pg.select_option('[data-apick]','Lart');pg.wait_for_timeout(800)
    art=pg.evaluate("JSON.parse(localStorage.getItem('bm-site-sheets')).Lart.data.art")
    ok(art and '2-049' in art[-1]['n'] and art[-1]['f'] and art[-1]['g']==2 and art[-1]['p'],T+' “Adicionar a uma ficha” leva o Artefato Selado ao cartão de Artefatos com Grau, Defeito e Protocolo (bm-v100)',art[-1:] if art else art)
    ok(c.locator('[data-apr]').count()==1,T+' botão de imprimir cartão')
    pg.set_viewport_size({'width':360,'height':800});pg.wait_for_timeout(200);ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),T+' 360 px sem rolagem lateral')
    pg.close()
  pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-site-sheets',JSON.stringify({Lq:{name:'Audrey Hall',path:'Visionary',seq:9,tier:'Low Sequence',sum:{},data:{name:'Audrey Hall'},v:1,rev:0,created:Date.now(),updated:Date.now()}}))")
  pg.goto(B+'index.html#/');pg.wait_for_timeout(1500);pg.keyboard.press('Control+k');pg.wait_for_selector('#cmdq');pg.fill('#cmdq','marionete');pg.wait_for_timeout(2500)
  ok('2-049' in pg.locator('#cmdl').inner_text(),'busca global (Ctrl K) acha Artefatos (23)')
  pg.fill('#cmdq','audrey');pg.wait_for_timeout(1500);ok('Audrey Hall' in pg.locator('#cmdl').inner_text(),'e as fichas da própria pessoa')
  ok(not errs,'sem erros',errs[:2]);b.close()
