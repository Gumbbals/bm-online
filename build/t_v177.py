"""bm-v159: Caminhos não padrão na ficha (Habilidades da Dádiva, perfis míticos, Qualidades e Fardos) e a Quimera (Volume IV, Caps. 4 e 15)."""
import json
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
BOON=lambda pth,pts:[{'id':'Non-Standard Boon','c':str(pts),'n':''}]
def open_sheet(b,st,lang='en',rnd=None):
  c=b.new_context(viewport={'width':1280,'height':900})
  # dados fixos: rnd 9 faz todo d10 dar 10, rnd 0 faz todo d10 dar 1
  if rnd is not None:c.add_init_script(f"crypto.getRandomValues=a=>{{a.fill({rnd});return a}};")
  pg=c.new_page();pg.errs=[];pg.on('pageerror',lambda e:pg.errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-stour','1');localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({json.dumps(st)}))")
  pg.goto(B+'ficha.html');pg.wait_for_timeout(1500);return c,pg
def go(pg,sel):
  for tb in ('#play','#mystic','#build','#gear'):
    if pg.locator(sel).count():return True
    if pg.locator(f'.tabs a[href="{tb}"]').count():pg.click(f'.tabs a[href="{tb}"]');pg.wait_for_timeout(500)
  return pg.locator(sel).count()>0
S_=lambda pg:pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
errs=[]
with sync_playwright() as p:
  b=p.chromium.launch()
  # 1) Habilidades da Dádiva ao lado das da característica, em inglês e em português
  for lang,nm,ab in (('en','Circle Inhabitant','Circle'),('pt','Habitante do Círculo','Círculo')):
    c,pg=open_sheet(b,{'sv':2,'name':'Lia','path':'Fool','tier':'Low Sequence','adv':BOON('Eternal Aeon',12),'bnp':'Eternal Aeon'},lang)
    found=go(pg,'.bnab');pg.wait_for_timeout(1500 if lang=='pt' else 300)
    tx=pg.locator('.bnab').text_content() if found else ''
    ok(found and nm in tx and tx.count('Sequ')>=6,f'[{lang}] card com as Habilidades da Dádiva, das Sequências 9 a 4',tx[:120])
    ok(ab in tx,f'[{lang}] mostra o texto da Habilidade da Sequência 4 (Circle)')
    ok(pg.locator('.card:has-text("Beyonder abilities"), .card:has-text("Habilidades Beyonder")').count()>=1,f'[{lang}] a lista da característica continua')
    errs+=pg.errs;c.close()
  # 2) Forma só da Dádiva (sem característica de Semideus): perfil da Tabela 4.4, Qualidade e Fardo, Semelhança +1 na primeira vez
  c,pg=open_sheet(b,{'sv':2,'name':'Lia','path':'Fool','tier':'Low Sequence','adv':BOON('Eternal Aeon',12),'bnp':'Eternal Aeon','bnr':4,'spi':10},'en',9)
  found=go(pg,'[data-act="mcfon"]');tx=pg.locator('.card:has([data-act="mcfon"])').text_content() if found else ''
  ok(found and 'two heads' in tx and 'Quality' in tx and 'Burden' in tx,'forma da Dádiva com perfil, Qualidade e Fardo (Tabelas 4.4 e 4.5)',tx[:160])
  ok(pg.locator('[data-act="chimon"]').count()==0,'sem característica de Semideus, não há Quimera')
  if found:
    pg.click('[data-act="mcfon"]');pg.wait_for_timeout(600);S=S_(pg)
    ok(S.get('mcf') and S.get('bnr')==5 and S.get('bnf')==['Eternal Aeon'],'assumida: Semelhança +1 na primeira vez (Volume IV, Cap. 4)',(S.get('mcf'),S.get('bnr'),S.get('bnf')))
    md=pg.locator('.card:has([data-act="revert"])').text_content()
    ok('2 in Stamina' in md,'Dados Míticos do perfil não padrão no estágio da Sequência da Dádiva',md[:200])
    pg.click('[data-act="revert"]');pg.wait_for_timeout(400);pg.evaluate("localStorage.setItem('x','1')")
    pg.click('[data-act="mcfon"]');pg.wait_for_timeout(500)
    ok(S_(pg).get('bnr')==5,'a segunda vez não sobe de novo',S_(pg).get('bnr'))
  errs+=pg.errs;c.close()
  # 3) Quimera: característica de Semideus (Sol) + Dádiva de Semideus (Condensador)
  base={'sv':2,'name':'Helena','path':'Sun','tier':'High Sequence','adv':BOON('Condenser',12),'bnp':'Condenser','bnr':4,'spi':12}
  c,pg=open_sheet(b,base,'en',9)
  found=go(pg,'[data-act="chimon"]')
  ok(found,'botão de assumir a Quimera com dois corpos divinos')
  if found:
    pg.select_option('#chout','1');pg.wait_for_timeout(300)
    spi0=S_(pg).get('spi');pg.click('[data-act="chimon"]');pg.wait_for_timeout(700);S=S_(pg)
    ok(S.get('mcf') and S.get('chim') and spi0-S.get('spi')==5,'Quimera assumida: 5 de Espiritualidade',(S.get('chim'),spi0,S.get('spi')))
    tx=pg.locator('.card:has([data-act="revert"])').text_content()
    ok('The Chimera' in tx and 'Outer layer' in tx and 'Inner layer' in tx and 'Chimeric Strike' in tx,'resumo da Quimera com camadas e Golpe Quimérico',tx[:200])
    ok(tx.index('Outer layer')<tx.index('Condenser Pathway',tx.index('Outer layer')) < tx.index('Inner layer'),'a camada de fora é a escolhida (Condensador)')
    ok('2 in Presence' in tx and '2 in Strength' in tx and 'size Huge' in tx,'Dados Míticos somados e tamanho uma categoria acima',tx[:300])
    ok(pg.locator('[data-act="chdisp"]').count()==1,'Sol e Condensador não são vizinhos: rolagem de corpos em disputa')
    # Dados de Sequência: +1d do estágio, +1d por forma a mais
    sd=pg.evaluate("(()=>{const d=D();return mods(d,M(d),null,'seq').why.join('|')})()")
    ok('Form +2d' in sd,'Dados de Sequência: os do estágio mais alto +1d por forma a mais',sd)
    # dano: 4 Caixas Míticas em duas camadas antes da Integridade
    pg.evaluate("hit('L',3);render()");S=S_(pg)
    ok(S.get('mbox')==3 and not any(S.get('dmg',[])),'as duas camadas de Caixas Míticas absorvem o dano primeiro',(S.get('mbox'),S.get('dmg')))
    tx=pg.locator('.card:has([data-act="revert"])').text_content()
    ok(tx.count('layer gone')==1 and tx.index('layer gone')<tx.index('Inner layer'),'camada de fora esgotada: a Qualidade dela apaga, o Fardo continua',tx[tx.index('Outer layer'):tx.index('Outer layer')+80])
    t0=S.get('trans',0) or 0;r0=S.get('bnr');pg.click('[data-act="mscene"]');pg.wait_for_timeout(500);S=S_(pg)
    ok((S.get('trans') or 0)-t0==2 and S.get('bnr')==r0+1 and S.get('upk',0)>=2,'cena completa como Quimera: +2 Transgressão, +2 contra Perda de Controle, Semelhança +1',(S.get('trans'),S.get('bnr'),S.get('upk')))
    s0=S.get('spi');pg.click('[data-act="upkeep"]');pg.wait_for_timeout(400)
    ok(s0-S_(pg).get('spi')==2,'manutenção: 1 de Espiritualidade por forma',(s0,S_(pg).get('spi')))
    pg.click('[data-act="revert"]');pg.wait_for_timeout(600);S=S_(pg);out=pg.locator('#fout').text_content()
    ok(not S.get('mcf') and not S.get('chim') and S.get('rev1')==2 and 'Loss of Control' in out,'reverter da Quimera: dano e penalidade em dobro e rolagem contra Perda de Controle',(S.get('rev1'),out[:120]))
  errs+=pg.errs;c.close()
  # 4) Quimera emperrada: só a forma da Sequência mais alta
  c,pg=open_sheet(b,base,'en',0)
  if go(pg,'[data-act="chimon"]'):
    pg.click('[data-act="chimon"]');pg.wait_for_timeout(600);S=S_(pg)
    ok(S.get('mcf') and not S.get('chim') and (S.get('cnd') or {}).get('Stunned'),'sem sucessos bastantes: emperra, Atordoado, uma forma só',(S.get('mcf'),S.get('chim'),S.get('cnd')))
  else:ok(False,'Quimera emperrada')
  errs+=pg.errs;c.close()
  # 5) Mesma Divindade Exterior (Mãe + Primogênito do Caos): sem rolagem de corpos em disputa
  c,pg=open_sheet(b,dict(base,path='Mother',adv=BOON('Chaos Primogenitor',12),bnp='Chaos Primogenitor'),'en',9)
  if go(pg,'[data-act="chimon"]'):
    pg.click('[data-act="chimon"]');pg.wait_for_timeout(600)
    ok(S_(pg).get('chim') and pg.locator('[data-act="chdisp"]').count()==0,'vizinhos da Tabela 15.1 não rolam corpos em disputa')
  else:ok(False,'Quimera de vizinhos')
  errs+=pg.errs;c.close()
  # 6) Sem Dádiva, a forma de sempre (não regredir)
  c,pg=open_sheet(b,{'sv':2,'name':'Caio','path':'Sun','tier':'High Sequence','spi':10},'en',9)
  if go(pg,'[data-act="mcfon"]'):
    ok(pg.locator('[data-act="chimon"]').count()==0 and pg.locator('.bnab').count()==0,'sem Dádiva: nem Quimera nem card da Dádiva')
    pg.click('[data-act="mcfon"]');pg.wait_for_timeout(500);S=S_(pg);tx=pg.locator('.card:has([data-act="revert"])').text_content()
    ok(S.get('mcf') and not S.get('chim') and 'Mythical Creature Form' in tx and 'Sun Bird' in tx,'forma única do Livro de Regras como antes',tx[:120])
    pg.click('[data-act="revert"]');pg.wait_for_timeout(400);S=S_(pg)
    ok(S.get('rev1')==1 and 'Loss of Control' not in pg.locator('#fout').text_content(),'reversão comum: 2 Contusivos, −1d, sem rolagem',S.get('rev1'))
  else:ok(False,'forma comum')
  errs+=pg.errs;c.close()
  b.close()
ok(not errs,'sem erros',errs[:3])
