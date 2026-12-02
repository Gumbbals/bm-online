"""Personagens prontos: um por Caminho; abrir um cria a ficha com nome, conceito, arquétipo e os pontos de criação já distribuídos."""
from playwright.sync_api import sync_playwright
import json
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,idx,path in [('pt',18,'Moon'),('en',5,'Tyrant')]:
    c=b.new_context(viewport={'width':1200,'height':900});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-tour-done','1')")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1500)
    pg.click('#pre');n=pg.locator('#prebox [data-pre]').count()
    ok(n==22,f'[{lang}] 22 personagens prontos, um por Caminho',n)
    pg.click(f'#prebox [data-pre="{idx}"]');pg.wait_for_function("location.hash.startsWith('#/ficha/')")
    cid=pg.url.split('#/ficha/')[-1]
    for _ in range(60):
      rec=json.loads(pg.evaluate("localStorage.getItem('bm-site-sheets')"))[cid]
      if sum(rec['data'].get('attr',{}).values())>9 and 'pregen' not in rec['data']:break
      pg.wait_for_timeout(500)
    d=rec['data'];attr=sum(d.get('attr',{}).values());abil=sum(d.get('abil',{}).values());bg=sum(d.get('bg',{}).values())
    ok(d.get('path')==path and d.get('name') and d.get('arch1') and d.get('who') and 'pregen' not in d,f'[{lang}] ficha criada com nome, Caminho, arquétipo e conceito',(d.get('name'),d.get('path'),d.get('arch1')))
    ok(attr==9+15 and abil==26 and bg>=7,f'[{lang}] pontos de criação distribuídos (7/5/3, 13/8/5, antecedentes)',(attr,abil,bg))
    pt=lang=='pt'
    ok((('Boticário' in d['who']) or ('ex-detento' in d['who'].lower()) or ('marinheiro' in d['who'].lower())) if pt else ('deckhand' in d['who']),f'[{lang}] conceito no idioma do site',d['who'][:60])
    c.close()
  ok(not errs,'sem erros de página',errs[:2]);b.close()
