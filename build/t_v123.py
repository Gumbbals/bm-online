"""bm-v89: cada Caminho, da Sequência 9 à 0: Integridade e Espiritualidade da ficha batem com a tabela do Caminho (perfis de escalonamento),
e os tetos de atributo não diminuem ao avançar (241, 242, 243)."""
from playwright.sync_api import sync_playwright
import json,os
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www','data')
P=[x[0] for x in json.load(open(os.path.join(W,'sheet.json')))['P']]
idx=json.load(open(os.path.join(W,'cam','idx.json')))
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'ficha.html?embed=1');pg.wait_for_timeout(1500)
  bad=[];ceilbad=[];n=0
  for i,path in enumerate(P):
    cam=json.load(open(os.path.join(W,'cam',f'{i}.json')))
    assert cam['en'].lower().startswith(path.lower()[:4]),(path,cam['en'])
    ref={x['n']:(x['int'],x['esp']) for x in cam['seqs']}
    prev=None
    for g in range(10):
      pg.evaluate("s=>window.postMessage({bmLoad:s},'*')",{'sv':2,'name':'T','path':path,'tier':'Low Sequence','gain':g})
      pg.wait_for_timeout(40)
      r=pg.evaluate("(()=>{const d=D();return {seq:d.seq,integ:d.integ,spi:d.spiM,ceil:Object.fromEntries(['Strength','Dexterity','Stamina','Presence','Manipulation','Appearance','Perception','Intelligence','Wisdom'].map(a=>[a,d.ceil(a)]))}})()")
      n+=1
      want=ref.get(r['seq'])
      if r['seq']!=9-g or not want or (r['integ'],r['spi'])!=tuple(want):bad.append((path,9-g,r['seq'],r['integ'],r['spi'],want))
      if prev and any(r['ceil'][a]<prev[a] for a in prev):ceilbad.append((path,r['seq']))
      prev=r['ceil']
  ok(n==len(P)*10,'percorreu os 22 Caminhos, Sequência 9 à 0',n)
  ok(not bad,'Integridade e Espiritualidade batem com a tabela de cada Caminho',bad[:4])
  ok(not ceilbad,'tetos de atributo nunca diminuem ao avançar',ceilbad[:4])
  q=b.new_page();q.on('pageerror',lambda e:errs.append(str(e)))
  for l,tier,g,exp in [('pt','High Sequence',2,1),('en','Mid Sequence',2,0)]:
    q.goto(B+'robots.txt');q.evaluate("a=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',a[0]);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:a[1],gain:a[2]}))}",[l,tier,g])
    q.goto(B+'ficha.html#build');q.wait_for_selector('.dots');q.wait_for_timeout(1200)
    ok(q.locator('.authc').count()==exp,f'[{l}] campo de nome honorífico só da Sequência 3 em diante (141)')
  q.fill('#honn','x') if q.locator('#honn').count() else None
  q.goto(B+'robots.txt');q.evaluate("localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'High Sequence',gain:2,hon:'O Louco acima da névoa cinzenta'}))")
  q.goto(B+'ficha.html#build');q.wait_for_selector('#honn');ok(q.locator('#honn').input_value()=='O Louco acima da névoa cinzenta','o nome honorífico fica salvo na ficha')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 124: o diálogo de beber mostra o que muda
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  for l,W in [('en',('What changes','Integrity','Spirituality 2 → 4','Abilities of this Sequence','Clown Attributes')),('pt',('O que muda','Integridade','Espiritualidade 2 → 4','Habilidades desta Sequência','Atributos do Palhaço'))]:
    pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',dig:100}))}",l)
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="drink"]');pg.wait_for_timeout(1500);pg.click('[data-act="drink"]');pg.wait_for_timeout(800)
    t=pg.locator('#ovc').inner_text();ok(all(w in t for w in W),f'[{l}] antes de beber, mostra o que muda (Integridade, Espiritualidade, habilidades)',t[:120])
  ok(not errs,'sem erros (diálogo de beber)',errs[:2]);b.close()
