"""bm-v101: efeitos múltiplos e conjuntivos no rolador (302, 303) e rolagem do olhar das Divindades Exteriores (328, 329), Livro de Regras Caps. 5 e 6."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
def load(pg,lang,extra=None):
  pg.goto(B+'robots.txt');pg.evaluate("a=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',a[0]);localStorage.setItem('bm-sheet-v1',JSON.stringify(Object.assign({sv:2,name:'C',path:'Fool',tier:'Mid Sequence',buy:0,det:4,detT:4},a[1])))}",[lang,extra or {}])
  pg.goto(B+'ficha.html#play');pg.wait_for_timeout(1500)
st=lambda pg:pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  load(pg,'en')
  pg.click('.mce summary');t=pg.locator('.mce').inner_text()
  ok('Conjunctions left this turn: 3 of 3' in t,'Sequência 7: três conjunções por turno',t[-200:])
  pg.select_option('#ea','6');pg.select_option('#eb','7');pg.wait_for_timeout(200);t=pg.locator('.mce').inner_text()
  ok('difficulty 8 (the most powerful effect, Sequence 6)' in t,'conjuntivo usa a dificuldade do efeito mais poderoso',t[-260:])
  ok('at least 4 on the first' in t and 'not enough dice' in t,'múltiplo: cada efeito pede os pontos da própria Sequência')
  pg.check('[data-ck="_cj"]');sp0=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).spi")
  for i in range(3):pg.locator('[data-act="seqroll"]').last.click();pg.wait_for_timeout(200)
  lg=' '.join(st(pg).get('log',[])[:3]);ok('conjunctive' in lg and 'vs 8' in lg,'a rolagem sai como conjuntiva, dificuldade 8',lg[:120])
  s=st(pg);ok(s.get('_cjn')==3,'contador de conjunções',s.get('_cjn'))
  pg.locator('[data-act="seqroll"]').last.click();pg.wait_for_timeout(200)
  ok('No conjunctions left' in pg.locator('#out').inner_text(),'quarta conjunção no turno é bloqueada')
  pg.click('[data-qm="c"]');pg.click('[data-tu="new"]');pg.wait_for_timeout(150)
  pg.locator('[data-act="seqroll"]').last.click();pg.wait_for_timeout(200)
  ok('No conjunctions left' not in pg.locator('#out').inner_text(),'novo turno libera as conjunções')
  # olhar
  load(pg,'en')
  hit=False
  for i in range(60):
    pg.click('[data-act="gaze"]');pg.wait_for_timeout(60)
    if 'Something looked back' in pg.locator('.gzc').inner_text():hit=True;break
  ok(hit,'olhar: no 1 algo olha de volta e o estado fica na ficha')
  d0=st(pg)['detT'];pg.click('[data-act="gzday"]');pg.wait_for_timeout(150)
  ok(st(pg)['detT']==d0-1,'um dia passado tira 1 de Determinação temporária (dano mental, Cap. 6)')
  pg.click('[data-act="gzend"]');pg.wait_for_timeout(150);ok('gazed upon' not in pg.locator('.gzc h2').inner_text(),'ocultado: para')
  q=b.new_page(viewport={'width':360,'height':800});q.on('pageerror',lambda e:errs.append(str(e)));load(q,'pt',{'gaze':{'at':1}})
  for _ in range(40):
    t=q.locator('.gzc').inner_text()
    if 'Olhar' in t and 'olhou de volta' in t:break
    q.wait_for_timeout(250)
  ok('Olhar das Divindades Exteriores' in t and 'Névoa Cinzenta' in t and 'Algo olhou de volta' in t,'[pt] olhar traduzido',t[:140])
  q.click('.mce summary')
  for _ in range(20):
    t=q.locator('.mce').inner_text()
    if 'Conjunções' in t:break
    q.wait_for_timeout(250)
  ok('Conjunções restantes' in t and 'Múltiplo' in t,'[pt] efeitos traduzidos',t[-160:])
  ok(q.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 266: descanso registra a cura por tipo de dano
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,want in (('en','healed: 2 Lethal'),('pt','curou: 2 Fatal')):
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    load(pg,lang,{'dmg':['L','L','B'],'attr':{'Strength':1,'Dexterity':1,'Stamina':3,'Presence':1,'Manipulation':1,'Appearance':1,'Perception':1,'Intelligence':1,'Wisdom':1}})
    pg.locator('[data-act="srest"]').first.click()
    for _ in range(30):
      t=pg.locator('.log').first.inner_text() if pg.locator('.log').count() else ''
      if want in t:break
      pg.wait_for_timeout(200)
    ok(want in t,f'[{lang}] descanso curto registra a cura por tipo de dano',t[:120])
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 340: Sequências Vantajosas
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  load(pg,'en')
  pg.select_option('#rts','9');pg.click('[data-act="roll"]');pg.wait_for_timeout(250)
  t=pg.locator('#out').inner_text();ok('+2 automatic successes' in t and '+1 Determination' not in t,'Sequência 7 contra Sequência 9: +2 sucessos automáticos (Cap. 8)',t[-140:])
  pg.select_option('#rts','5');pg.click('[data-act="roll"]');pg.wait_for_timeout(250)
  ok('the opponent gets +2' in pg.locator('#out').inner_text(),'oponente mais avançado: aviso dos sucessos dele')
  pg.check('[data-ck="_tca"]');pg.select_option('#rts','9');pg.click('[data-act="roll"]');pg.wait_for_timeout(250)
  ok('Advantageous' not in pg.locator('#out').inner_text(),'vantagem conceitual direta cancela')
  load(pg,'en',{'dmg':['L','L','L','L','L','L','L'],'_ts':'9'});pg.click('[data-act="roll"]');pg.wait_for_timeout(250)
  ok('suspended' in pg.locator('#out').inner_text(),'sob penalidade de ferimento, a vantagem fica suspensa')
  ok(not errs,'sem erros',errs[:2]);b.close()
