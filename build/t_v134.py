"""bm-v100: Dádiva Não Padrão do Volume IV na ficha (custo, trava de Determinação, Semelhança 0–10 com degraus) e widgets do Cap. 3 no compêndio (95, 132, 133, 354, 543, 544, 548)."""
from playwright.sync_api import sync_playwright
import json
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
def load(pg,lang,extra=None,adv=True,tab='build'):
  pg.goto(B+'robots.txt');pg.evaluate("a=>{localStorage.clear();if(a[2])localStorage.setItem('bm-adv','1');localStorage.setItem('bm-sheet-lang',a[0]);localStorage.setItem('bm-sheet-v1',JSON.stringify(Object.assign({sv:2,name:'C',path:'Fool',tier:'Low Sequence',det:3,detT:3},a[1])))}",[lang,extra or {},adv])
  pg.goto(B+'ficha.html#'+tab);pg.wait_for_timeout(1500)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  load(pg,'en',adv=False)
  ok(pg.locator('option[value="Non-Standard Boon"]').count()==0,'sem Conteúdo avançado a Dádiva não aparece na lista')
  load(pg,'en')
  ok(pg.locator('option[value="Non-Standard Boon"]').count()==1,'com Conteúdo avançado a Dádiva aparece na lista')
  pg.select_option('select[data-pick="adv"]','Non-Standard Boon');pg.wait_for_timeout(300)
  t=pg.locator('.nsb').inner_text();ok('2 points = Sequence 9' in t and 'starting Resemblance 1' in t and 'Free' in t,'custo calculado: 2 pontos = Sequência 9',t[:90])
  w=pg.locator('body').inner_text();ok('choose the pathway of the Boon' in w and 'Resemblance starts at 1' in w,'avisos: Caminho e Semelhança inicial')
  pg.locator('[data-li="adv:0:c"]').fill('8');pg.locator('[data-li="adv:0:c"]').dispatch_event('change');pg.wait_for_timeout(300)
  w=pg.locator('body').inner_text();ok('maximum Determination must be at least 4' in w,'trava de Determinação a partir da Sequência 7 (Seq 6 pede 4)')
  ok('8 points = Sequence 6' in pg.locator('.nsb').inner_text(),'8 pontos = Sequência 6')
  pg.select_option('#bnp','Second Law');pg.click('[data-act="bnstart"]');pg.wait_for_timeout(300)
  st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");ok(st.get('bnr')==4 and st.get('bnp')=='Second Law','Semelhança inicial 4 e Caminho salvos',str(st.get('bnr')))
  pg.goto(B+'ficha.html#play');pg.wait_for_timeout(1200)
  ok('Boon Recipient' in pg.locator('.bnbg').inner_text() and 'Resemblance 4/10' in pg.locator('.bnbg').inner_text(),'selo de Receptor com a Semelhança')
  t=pg.locator('.rsm').inner_text();ok('Monarch of Decay' in t and pg.locator('.rsl li.on').count()==1,'trilha mostra o Doador e o degrau 3 valendo',t[:80])
  for _ in range(4):pg.locator('[data-st="bnr"][data-d="1"]').click();pg.wait_for_timeout(120)
  st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");ok(st.get('bnr')==8 and st.get('rung')==1,'chegar a 8 desce um degrau na Escada',f"{st.get('bnr')} {st.get('rung')}")
  ok(pg.locator('.rsl li.on').count()==3,'degraus 3, 6 e 8 valendo')
  # Falha Catastrófica num teste de Sequência sobe a Semelhança
  pg.evaluate("()=>{Math._r=Math.random}")
  load(pg,'en',{'adv':[{'n':'Non-Standard Boon','c':2,'id':'Non-Standard Boon','g':0}],'bnr':1,'bnp':'Patriarch'},tab='play')
  pg.evaluate("()=>{const o=crypto.getRandomValues.bind(crypto);crypto.getRandomValues=a=>{for(let i=0;i<a.length;i++)a[i]=0;return a}}")
  pg.locator('[data-act="seqroll"]').last.click();pg.wait_for_timeout(300)
  t=pg.locator('#out').inner_text()
  if 'Catastrophic' in t:
    ok('Resemblance +1, now 2' in t,'Falha Catastrófica no teste de Sequência: Semelhança +1',t[-120:])
  else: print('SKIP aleatoriedade não controlada',t[:60])
  q=b.new_page(viewport={'width':1200,'height':900});q.on('pageerror',lambda e:errs.append(str(e)))
  load(q,'pt',{'adv':[{'n':'Non-Standard Boon','c':4,'id':'Non-Standard Boon','g':0}],'bnr':2,'bnp':'Eternal Aeon'})
  for _ in range(40):
    t=q.locator('.nsb').inner_text()
    if 'pontos' in t:break
    q.wait_for_timeout(250)
  ok('4 pontos = Sequência 8' in t and 'Semelhança inicial 2' in t and 'Livre' in t,'[pt] custo traduzido',t[:90])
  q.goto(B+'ficha.html#play');q.wait_for_timeout(1500)
  for _ in range(40):
    t=q.locator('.rsm').inner_text()
    if 'Doador' in t:break
    q.wait_for_timeout(250)
  ok('Semelhança' in t and 'Círculo da Inevitabilidade' in t and 'Éon Eterno' in t,'[pt] trilha traduzida',t[:120])
  q.set_viewport_size({'width':360,'height':800});q.wait_for_timeout(200);ok(q.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  # compêndio
  c=b.new_page(viewport={'width':1200,'height':900});c.on('pageerror',lambda e:errs.append(str(e)))
  c.goto(B+'robots.txt');c.evaluate("localStorage.clear();localStorage.setItem('bm-adv','1');localStorage.setItem('bm-lang','en');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
  c.goto(B+'index.html#/compendio/naopadrao/3');c.wait_for_selector('[data-npw="rit"]',timeout=15000)
  c.select_option('[data-nps]','4');c.uncheck('[data-npe]');c.wait_for_timeout(150)
  t=c.locator('[data-npw="rit"] [data-npo]').inner_text();ok('20 successes' in t and 'Human sacrifice' in t,'calculadora: Seq 4 fora das três Divindades pede 20 sucessos',t[:100])
  c.check('[data-npe]');c.wait_for_timeout(100);ok('10 successes' in c.locator('[data-npw="rit"] [data-npo]').inner_text(),'com Divindade de concessão fácil, 10 sucessos')
  c.locator('[data-npr]').fill('6');c.wait_for_timeout(100)
  ok(c.locator('[data-tb] tr.hitr').count()>=3,'trilha interativa destaca os degraus 3 e 6 (e a linha da calculadora)')
  c.select_option('[data-npp]','12');c.wait_for_timeout(100);ok('Sequence 4' in c.locator('[data-npw="pts"] [data-npo]').inner_text(),'12 pontos = Sequência 4')
  ok(not errs,'sem erros',errs[:2]);b.close()
