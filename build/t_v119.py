"""bm-v86: cobertura, camuflagem e mira no rolador; ações em combate do cap. 8 no modo Combate (277, 278)."""
from playwright.sync_api import sync_playwright
import re
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
def load(pg,lang,extra=''):
  pg.goto(B+'robots.txt');pg.evaluate("a=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',a[0]);localStorage.setItem('bm-sheet-v1',JSON.stringify(Object.assign({sv:2,name:'C',path:'Fool',tier:'Low Sequence',detT:3},a[1])))}",[lang,extra or {}])
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('#rcv',timeout=15000);pg.wait_for_timeout(1200)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));load(pg,'en')
  pg.select_option('#rd','6');pg.select_option('#rcv','s');pg.click('[data-act="roll"]');pg.wait_for_timeout(300)
  t=pg.locator('#out').inner_text();ok('difficulty 8' in t and 'Significant Cover +2' in t,'Cobertura Significativa soma +2 na dificuldade',t[-120:])
  pg.select_option('#rcv','t');pg.check('[data-ck="_aim"]');pg.click('[data-act="roll"]');pg.wait_for_timeout(300)
  t=pg.locator('#out').inner_text()
  ok('2 Aim' in t,'mira soma 2 dados')
  m=re.search(r'Total Concealment: d10 = (\d+)\. (.*)',t);ok(bool(m) and (('fails automatically' in m.group(2))==(int(m.group(1))<=5)),'Camuflagem Total: d10 à parte, falha em 1 a 5',m.group(0) if m else t[-80:])
  ok(not pg.locator('[data-ck="_aim"]').is_checked(),'a mira vale só para o próximo ataque')
  ok('Total Concealment' in pg.locator('.log').inner_text(),'o registro guarda o d10 da camuflagem')
  pg.select_option('#rcv','');pg.check('#rdet');pg.click('[data-act="roll"]');pg.wait_for_timeout(300)
  ok('+1 Determination' in pg.locator('#out').inner_text(),'gastar Determinação não apaga o resultado da rolagem')
  pg.click('[data-qm="c"]');pg.click('.cact summary')
  ok(pg.locator('[data-cact]').count()==8,'oito ações em combate com teste')
  pg.click('[data-cact="5"]');pg.wait_for_timeout(200)
  ok(pg.locator('#ra').input_value()=='Manipulation' and pg.locator('#rb').input_value()=='Subterfuge','Fintar prepara Manipulação + Lábia')
  pg.select_option('#rsq','8');pg.locator('[data-act="seqroll"]').last.click();pg.wait_for_timeout(300)
  ok('difficulty 8' in pg.locator('#out').inner_text(),'rolagem de Sequência com efeito de Sequência acima: dificuldade 8 (cap. 5)')
  pg.select_option('#rsq','4');pg.locator('[data-act="seqroll"]').last.click();pg.wait_for_timeout(300)
  ok('difficulty 4' in pg.locator('#out').inner_text(),'efeito de Sequência já passada: dificuldade 4')
  q=b.new_page();q.on('pageerror',lambda e:errs.append(str(e)));load(q,'pt',{'_qm':'c'});q.click('.cact summary')
  for _ in range(40):
    t=q.locator('.cact').inner_text()
    if 'Opposed' not in t and 'meters' not in t and 'Agarrar' in t:break
    q.wait_for_timeout(250)
  ok('Opposed' not in t and 'meters' not in t and 'Agarrar' in t and '1,5 metro' in t,'[pt] ações traduzidas',t[:80])
  ok('Cobertura Parcial' in q.locator('#rcv').inner_text(),'[pt] proteção do alvo traduzida')
  q.set_viewport_size({'width':360,'height':800});q.wait_for_timeout(200);ok(q.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  ok(not errs,'sem erros',errs[:2]);b.close()
