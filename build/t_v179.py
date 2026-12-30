"""bm-v162: Dom Sobrenatural (Livro de Regras, Cap. 3): teto 6, sucesso automático em rolagem simples de dificuldade 4 ou menor, troca, remoção e escolha repetida."""
import json
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
def open_sheet(b,st,lang='en'):
  c=b.new_context(viewport={'width':1280,'height':900})
  pg=c.new_page();pg.errs=[];pg.on('pageerror',lambda e:pg.errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-stour','1');localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({json.dumps(st)}))")
  pg.goto(B+'ficha.html');pg.wait_for_timeout(1500);return c,pg
def go(pg,sel):
  for tb in ('#build','#play','#mystic','#gear'):
    if pg.locator(sel).count() and pg.locator(sel).first.is_visible():return True
    if pg.locator(f'.tabs a[href="{tb}"]').count():pg.click(f'.tabs a[href="{tb}"]');pg.wait_for_timeout(500)
  return pg.locator(sel).count()>0
S_=lambda pg:pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
G={'n':'Supernatural Gift','c':3,'id':'Supernatural Gift','g':0}
at=lambda **k:{**{a:1 for a in ('Strength','Dexterity','Stamina','Charisma','Manipulation','Appearance','Presence','Perception','Intelligence','Wisdom')},**k}
base={'sv':2,'name':'K','path':'Tyrant','tier':'Low Sequence'}
fc=lambda pg,a:pg.locator(f'[role=group][aria-label^="{a} "]').first.get_attribute('aria-label')
body=lambda pg:pg.locator('main').inner_text()
errs=[]
with sync_playwright() as p:
  b=p.chromium.launch()
  # escolher, subir até 6, trocar de atributo, escolher de novo, remover
  c,pg=open_sheet(b,base);go(pg,'#gfa');pg.select_option('#gfa','Wisdom');pg.wait_for_timeout(400)
  for _ in range(7):pg.click('[data-st="cr:Wisdom"][data-d="1"]');pg.wait_for_timeout(60)
  s=S_(pg);ok(s['attr']['Wisdom']==6 and [x['c'] for x in s['adv']]==[3],'escolher o atributo leva a criação até 6 e cobra 3 pontos',s['attr']['Wisdom'])
  ok(not pg.locator('[data-pick="adv"] option[value="Supernatural Gift"]').count(),'a vantagem já escolhida sai da lista (não cobra em dobro)')
  other=pg.evaluate("[...document.querySelectorAll('#gfa option')].map(o=>o.value).find(v=>v&&v!=='Wisdom'&&v!=='Strength')")
  pg.select_option('#gfa',other);pg.wait_for_timeout(400);s=S_(pg)
  ok(s['attr']['Wisdom']==5 and len(s['adv'])==1,'trocar o atributo devolve o 6º ponto do anterior',s['attr']['Wisdom'])
  pg.select_option('#gfa','Wisdom');pg.wait_for_timeout(200);pg.click('[data-st="cr:Wisdom"][data-d="1"]');pg.wait_for_timeout(200);pg.click('[data-del="adv:0"]');pg.wait_for_timeout(400);s=S_(pg)
  ok(s['attr']['Wisdom']==5 and not s['giftA'] and not s['adv'],'remover a vantagem devolve o 6º ponto e libera o atributo',(s['attr']['Wisdom'],s['giftA']))
  # escolher pela lista: o atributo pode ser definido na própria vantagem
  pg.select_option('[data-pick="adv"]','Supernatural Gift');pg.wait_for_timeout(400)
  has=pg.locator('.advrow select[data-sel="giftA"]').count()==1;ok(has,'a vantagem escolhida pela lista traz o seletor de atributo')
  if has:
    pg.select_option('.advrow select[data-sel="giftA"]','Perception');pg.wait_for_timeout(400);s=S_(pg);ok(s['giftA']=='Perception' and len(s['adv'])==1,'definir o atributo na própria vantagem',s['giftA'])
  errs+=pg.errs;c.close()
  # fichas salvas com defeito
  c,pg=open_sheet(b,{**base,'tier':'High Sequence','det':5,'detT':5,'attr':at(Wisdom=6)});go(pg,'#gfa');ok('Wisdom 6' in body(pg) and 'creation' in body(pg) and 'only reaches 6' in body(pg),'Alta Sequência: atributo 6 na criação sem a vantagem é apontado');errs+=pg.errs;c.close()
  c,pg=open_sheet(b,{**base,'gift':True,'giftA':'Wisdom','adv':[G,G]});go(pg,'#gfa');s=pg.locator('[data-del^="adv:"]').count();ok(s==1,'ficha com a vantagem repetida fica com uma só',s);errs+=pg.errs;c.close()
  c,pg=open_sheet(b,{**base,'tier':'High Sequence','det':5,'detT':5,'attr':at(Wisdom=6),'xpb':{'attr':{'Wisdom':1},'abil':{},'bg':{},'det':0}});go(pg,'#gfa');ok('only reaches 6' not in body(pg),'6 comprado com XP até o teto geral não é apontado');pg.click('[data-st="cr:Wisdom"][data-d="1"]');pg.wait_for_timeout(300);w=S_(pg)['attr']['Wisdom'];ok(w==6,'o + de criação não derruba o nível comprado com XP',w);errs+=pg.errs;c.close()
  # tetos: o Dom não se soma ao teto geral da Sequência ("5 ou 6, ou o teto geral, se maior")
  for tier in ('Low Sequence','Mid Sequence','High Sequence'):
    r=[]
    for g in ('Wisdom',''):
      c,pg=open_sheet(b,{**base,'tier':tier,'det':5,'detT':5,'gift':bool(g),'giftA':g,'adv':[G] if g else []});go(pg,'#gfa');r.append((fc(pg,'Wisdom'),fc(pg,'Strength'),'Primary'));errs+=pg.errs;c.close()
    w=[int(x[0].split('/')[1]) for x in r];st=[int(x[1].split('/')[1]) for x in r]
    ok(w[0]==max(6,w[1]) and st[0]==st[1],f'{tier}: teto do atributo com o Dom é 6 ou o geral, o maior',(w,st))
  for tier in ('Low Sequence','High Sequence'):
    c,pg=open_sheet(b,{**base,'tier':tier,'det':5,'detT':5,'gift':True,'giftA':'Strength','adv':[G],'attr':at(Strength=6)});go(pg,'#gfa');l=fc(pg,'Strength');f,t=[int(x) for x in l.replace('Strength','').split('/')];ok(f<=t<=10,f'{tier}: primário com o Dom cabe no próprio teto',l);errs+=pg.errs;c.close()
  # sucesso automático
  for lang,word in (('en','Automatic success'),('pt','Sucesso automático')):
    c,pg=open_sheet(b,{**base,'gift':True,'giftA':'Wisdom','adv':[G],'attr':at(Wisdom=3)},lang);go(pg,'#ra')
    def roll(a,d,ab=''):
      pg.select_option('#ra',a);pg.select_option('#rb',ab);pg.select_option('#rd',str(d));pg.click('[data-act="roll"]');pg.wait_for_timeout(350);return pg.locator('#out').inner_text()
    for d,a,want in ((3,'Wisdom',True),(4,'Wisdom',True),(5,'Wisdom',False),(4,'Strength',False)):
      o=roll(a,d);ok((word in o)==want,f'[{lang}] {a} dificuldade {d}: '+('sucesso automático' if want else 'rola normalmente'),o[:70].replace('\n',' '))
    roll('Wisdom',4);s=S_(pg);ok('Supernatural Gift' in s['log'][0] or 'Dom Sobrenatural' in s['log'][0],f'[{lang}] o registro anota o sucesso automático',s['log'][0])
    if pg.locator('#out [data-act="rollany"]').count():
      pg.click('#out [data-act="rollany"]');pg.wait_for_timeout(350);o=pg.locator('#out').inner_text();ok(word not in o,f'[{lang}] dá para rolar mesmo assim, para ver o grau',o[:60].replace('\n',' '))
      o=roll('Wisdom',4);ok(word in o,f'[{lang}] a rolagem seguinte volta a ser automática')
    else:ok(False,f'[{lang}] botão de rolar mesmo assim')
    pg.select_option('#ro','2');pg.wait_for_timeout(200);o=roll('Wisdom',4);ok(word not in o,f'[{lang}] rolagem oposta não é simples: rola');pg.select_option('#ro','');pg.wait_for_timeout(200)
    x=pg.locator('[data-ck="_xon"]').first;x.check();pg.wait_for_timeout(200);o=roll('Wisdom',4);ok(word not in o,f'[{lang}] rolagem estendida não é simples: rola')
    if lang=='pt':
      t=pg.locator('#out').inner_text()
    errs+=pg.errs;c.close()
  c,pg=open_sheet(b,{**base,'gift':True,'giftA':'Wisdom','adv':[G],'attr':at(Wisdom=3)},'pt');go(pg,'#ra');pg.select_option('#ra','Wisdom');pg.select_option('#rb','');pg.select_option('#rd','4');pg.click('[data-act="roll"]');pg.wait_for_timeout(500);t=pg.locator('#out').inner_text();import re;ok(not re.search(r'\b(the|roll|simple|with)\b',t,re.I),'[pt] resultado automático todo em português',t.replace('\n',' '));errs+=pg.errs;c.close()
  # criação guiada
  c=b.new_context(viewport={'width':390,'height':844},locale='pt-BR');pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("st=>{localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-wiz',JSON.stringify({step:4,d:st}))}",{**base,'det':1,'detT':1})
  pg.goto(B+'index.html#/criar');f=pg.frame_locator('#fb iframe');f.locator('#gfa').wait_for(timeout=15000);f.locator('#gfa').select_option('Wisdom');pg.wait_for_timeout(600)
  for _ in range(6):f.locator('[data-st="cr:Wisdom"][data-d="1"]').click();pg.wait_for_timeout(120)
  pg.wait_for_timeout(1500);d=pg.evaluate("JSON.parse(localStorage.getItem('bm-wiz')).d");ok(d['attr']['Wisdom']==6 and d['giftA']=='Wisdom' and len(d['adv'])==1,'criação guiada: o Dom leva o atributo a 6 e fica guardado',(d['attr']['Wisdom'],d['giftA'],len(d['adv'])))
  c.close()
  ok(not errs,'sem erros de JavaScript',errs[:3]);b.close()
