"""bm-v87: condições físicas do cap. 8 aplicadas nas paradas certas; Paralisado bloqueia as rolagens (350)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
def load(pg,lang,cnd):
  pg.goto(B+'robots.txt');pg.evaluate("a=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',a[0]);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',cnd:a[1],abil:{Brawl:2,Dodge:2}}))}",[lang,cnd])
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('#ra',timeout=15000);pg.wait_for_timeout(1000)
def roll(pg,a,b,d='6'):
  pg.select_option('#ra',a);pg.select_option('#rb',b);pg.select_option('#rd',d);pg.click('[data-act="roll"]');pg.wait_for_timeout(250);return pg.locator('#out').inner_text()
with sync_playwright() as p:
  b=p.chromium.launch();errs=[];pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  load(pg,'en',{'Prone':True});t=roll(pg,'Dexterity','Brawl');ok('Prone −2d' in t,'Caído: −2 dados no ataque',t[-90:])
  t=roll(pg,'Perception','Investigation');ok('Prone' not in t,'Caído não mexe em teste que não é ataque')
  load(pg,'en',{'Immobilized':True});t=roll(pg,'Dexterity','Dodge');ok('Immobilized −2d' in t,'Imobilizado: −2 dados na Esquiva')
  load(pg,'en',{'Blinded':True});t=roll(pg,'Dexterity','Dodge');ok('difficulty 9' in t and 'Blinded +3' in t,'Cego: +3 na dificuldade de ataque e Esquiva',t[-90:])
  load(pg,'en',{'Paralyzed':True});t=roll(pg,'Dexterity','Brawl');ok('Paralyzed' in t and 'success' not in t,'Paralisado: a rolagem não acontece e o motivo aparece',t[:90])
  load(pg,'pt',{'Paralyzed':True});pg.wait_for_timeout(600);t=roll(pg,'Dexterity','Brawl');pg.wait_for_timeout(500);t=pg.locator('#out').inner_text()
  ok('Paralisado' in t and 'nenhuma ação' in t,'[pt] aviso traduzido',t[:90])
  load(pg,'pt',{'Prone':True});pg.wait_for_timeout(600);roll(pg,'Dexterity','Brawl');pg.wait_for_timeout(500);ok('Caído −2d' in pg.locator('#out').inner_text(),'[pt] motivo traduzido')
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',dmg:['A','L','','','','','']}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('#ra');pg.wait_for_timeout(800)
  ok(pg.locator('.agrh').count()==1 and 'half of Stamina' in pg.locator('.agrh').inner_text(),'dano Agravado lembra como se cura (cap. 2)')
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',dig:30}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="drink"]');pg.click('[data-act="drink"]');pg.wait_for_timeout(300)
  ok(pg.locator('[data-act="dodrink"]').is_disabled() and pg.locator('#d_gm').count()==1,'digestão incompleta: beber só com a permissão do Mestre')
  pg.check('#d_gm');ok(not pg.locator('[data-act="dodrink"]').is_disabled(),'marcar a permissão libera o botão Beber')
  ok(not errs,'sem erros',errs[:2]);b.close()
