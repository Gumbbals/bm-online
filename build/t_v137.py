"""bm-v102: Forma de Criatura Mítica com Proficiência Mítica nas Habilidades-assinatura e Transbordo com dados que explodem (Livro de Regras, Cap. 5) (307, 342)."""
from playwright.sync_api import sync_playwright
import re
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
A={'Strength':1,'Dexterity':1,'Stamina':1,'Presence':1,'Manipulation':5,'Appearance':1,'Perception':5,'Intelligence':1,'Wisdom':1}
def load(pg,lang,extra=None):
  pg.goto(B+'robots.txt');pg.evaluate("a=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',a[0]);localStorage.setItem('bm-sheet-v1',JSON.stringify(Object.assign({sv:2,name:'C',path:'Fool',tier:'High Sequence',buy:0,det:7,detT:7,mcf:true},a[1])))}",[lang,extra or {}])
  pg.goto(B+'ficha.html#play');pg.wait_for_timeout(1500)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  load(pg,'en',{'attr':A,'abil':{'Occult':3,'Performance':2,'Stealth':1}})
  seq=pg.evaluate("document.body.innerText.match(/Sequence (\\d)/)?.[1]");print('seq',seq)
  pg.select_option('#ra','Wisdom');pg.select_option('#rb','Occult');pg.select_option('#rd','6');pg.wait_for_timeout(200);rd=int(pg.locator('#rd').input_value());pg.click('[data-act="roll"]');pg.wait_for_timeout(250)
  t=pg.locator('#out').inner_text();don=int(re.search(r'· difficulty (\d+)',t).group(1));ok('Mythic Proficiency' in t,'Ocultismo (assinatura do Tolo) na Forma: −1 dificuldade na Sequência 4',t[-200:])
  pg.select_option('#rb','Stealth');pg.click('[data-act="roll"]');pg.wait_for_timeout(250)
  ok('Mythic Proficiency' not in pg.locator('#out').inner_text(),'Furtividade não é assinatura do Tolo')
  pg.evaluate("()=>{const s=JSON.parse(localStorage.getItem('bm-sheet-v1'));s.mcf=false;localStorage.setItem('bm-sheet-v1',JSON.stringify(s))}");pg.reload();pg.wait_for_timeout(1200)
  pg.select_option('#ra','Wisdom');pg.select_option('#rb','Occult');pg.click('[data-act="roll"]');pg.wait_for_timeout(250)
  t2=pg.locator('#out').inner_text();doff=int(re.search(r'· difficulty (\d+)',t2).group(1))
  ok('Mythic Proficiency' not in t2 and (don==doff-1 or don==3),'fora da Forma a dificuldade é 1 maior',f'{don} {doff}')
  # Transbordo na Sequência 3 com Manipulação 10 (primeiro Atributo do perfil do Tolo)
  A2=dict(A,Manipulation=10)
  load(pg,'en',{'attr':A2,'buy':1})
  pg.evaluate("()=>{crypto.getRandomValues=a=>{for(let i=0;i<a.length;i++)a[i]=9;return a}}")
  pg.select_option('#ra','Manipulation');pg.select_option('#rb','');pg.click('[data-act="roll"]');pg.wait_for_timeout(300)
  t=pg.locator('#out').inner_text()
  ok('Overflow' in t or 'Transbordo' in t,'Manipulação 10 na Sequência 3: Transbordo',t[-220:])
  n=pg.locator('#out .dice .d').count();ok(n>12,'dados míticos que tiram 10 explodem e rolam de novo',n)
  ok(not errs,'sem erros',errs[:2]);b.close()
# itens 312, 156: fabricar item místico (Cap. 7)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Hermit',tier:'Mid Sequence',buy:0,det:4,detT:4,attr:{Strength:1,Dexterity:1,Stamina:1,Presence:1,Manipulation:1,Appearance:1,Perception:1,Intelligence:5,Wisdom:1},abil:{Occult:3}}))")
  pg.goto(B+'ficha.html#gear');pg.wait_for_selector('.cftc',timeout=15000)
  pg.select_option('#cfc','0');pg.fill('#cfn','Sleep charm');pg.click('[data-act="cftgo"]');pg.wait_for_timeout(200)
  t=pg.locator('.cftc').inner_text();ok('difficulty 6' in t and '0 of 8 successes' in t and 'Spirituality paid 0 of 3' in t,'talismã simples: dificuldade 6, alvo 8, 3 de Espiritualidade',t[:200])
  pg.evaluate("()=>{crypto.getRandomValues=a=>{for(let i=0;i<a.length;i++)a[i]=8;return a}}")
  sp0=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).spi")
  for _ in range(4):
    if pg.locator('[data-act="cftroll"]').count()==0:break
    pg.click('[data-act="cftroll"]');pg.wait_for_timeout(200)
  st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
  inv=st.get('inv',[]);ok(inv and inv[-1]['n']=='Sleep charm' and inv[-1]['s']==0 and '3 Spirituality invested' in inv[-1]['o'],'pronto: vai ao inventário com usos e Espiritualidade investida',inv[-1:])
  ok('Done' in pg.locator('#cfout').inner_text(),'aviso de pronto')
  # Falha Catastrófica devolve dano Fatal
  pg.select_option('#cfc','1');pg.click('[data-act="cftgo"]');pg.wait_for_timeout(200)
  pg.evaluate("()=>{crypto.getRandomValues=a=>{for(let i=0;i<a.length;i++)a[i]=0;return a}}")
  pg.click('[data-act="cftroll"]');pg.wait_for_timeout(200)
  st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");t=pg.locator('#cfout').inner_text()
  ok('Catastrophic Failure' in t and st.get('cft') is None,'Falha Catastrófica arruína o item',t[:150])
  ok(not errs,'sem erros',errs[:2]);b.close()
