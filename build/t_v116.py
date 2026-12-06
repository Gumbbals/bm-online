"""bm-v116: dados de bônus por situação (+1d...) ao lado de atributos e habilidades, com explicação ao passar o mouse, em todos os Caminhos."""
from playwright.sync_api import sync_playwright
import json,re,os
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
P=[x[0] for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www','data','sheet.json')))['P']]
def load(pg,lang,path,tier):
  pg.goto(B+'robots.txt');pg.evaluate("a=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',a[0]);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:a[1],tier:a[2]}))}",[lang,path,tier])
  pg.goto(B+'ficha.html#build');pg.wait_for_selector('.dots.d10',timeout=15000)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  zero=[];bad=[]
  for path in P:
    load(pg,'en',path,'Beyond the Sequences')
    try:pg.wait_for_selector('.bonb',timeout=6000)
    except Exception:zero.append(path);continue
    for t in pg.evaluate("[...document.querySelectorAll('.bonb')].map(x=>x.querySelector('.bts')?x.querySelector('.bts').textContent:'')"):
      if not re.search(r'\+\d+d',t):bad.append((path,t[:60]))
  ok(not zero,'todo Caminho no topo mostra algum bônus',zero)
  ok(not bad,'cada explicação traz a frase com o +Nd',bad[:3])
  # Mundano não tem bônus; Sequência 9 do Tolo tem Sabedoria
  load(pg,'en','Fool','Mundane');pg.wait_for_timeout(800);ok(pg.locator('.bonb').count()==0,'sem Sequência, sem bônus')
  load(pg,'en','Fool','Low Sequence');pg.wait_for_selector('.bonb',timeout=8000)
  row=pg.locator('.row .n',has_text='Wisdom').first;ok(row.locator('.bonb').count()>=1,'Vidente (Seq. 9): +1d ao lado de Sabedoria')
  bb=row.locator('.bonb').first;bb.hover();pg.wait_for_timeout(150)
  ok(bb.locator('.btip').is_visible() and 'Seer' in bb.locator('.btip').inner_text(),'passar o mouse mostra a fonte e quando vale')
  # português: frase traduzida
  pt=b.new_page(viewport={'width':1200,'height':900});pt.on('pageerror',lambda e:errs.append(str(e)))
  load(pt,'pt','Fool','Mid Sequence');pt.wait_for_selector('.bonb',timeout=8000);pt.wait_for_timeout(1500)
  ts=pt.evaluate("[...document.querySelectorAll('.bts')].map(x=>x.textContent)")
  ok(ts and all(' rolls' not in t and ' on ' not in t for t in ts),'[pt] explicação em português',ts[:1])
  tip=pt.locator('.bonb').first.locator('.btip');pt.locator('.bonb').first.focus();pt.wait_for_timeout(150)
  ok(tip.is_visible() and 'Sequência' in tip.inner_text(),'[pt] foco pelo teclado também mostra a explicação')
  # celular: explicação cabe na tela
  m=b.new_page(viewport={'width':360,'height':800});m.on('pageerror',lambda e:errs.append(str(e)))
  load(m,'en','Fool','Mid Sequence');m.wait_for_selector('.bonb',timeout=8000)
  m.locator('.bonb').first.tap() if False else m.locator('.bonb').first.focus();m.wait_for_timeout(150)
  r=m.locator('.bonb').first.locator('.btip').bounding_box()
  ok(r and r['x']>=0 and r['x']+r['width']<=360,'360 px: explicação dentro da tela',r)
  ok(m.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  ok(not errs,'sem erros',errs[:2]);b.close()
