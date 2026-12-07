"""bm-v111: ajuste manual de valores calculados com motivo, marcado em amarelo (143, 144)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('en','pt'):
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence'}))}",lang)
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('#ov-integ',timeout=15000)
    base=pg.get_attribute('#ov-integ','placeholder');pg.fill('#ov-integ','12');pg.click('[data-act="ovset"][data-k="integ"]');pg.wait_for_timeout(150)
    ok(pg.get_attribute('#ovw-integ','aria-invalid')=='true','sem motivo não ajusta')
    pg.fill('#ovw-integ','Artefato de Grau 2');pg.click('[data-act="ovset"][data-k="integ"]');pg.wait_for_timeout(200)
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");ok(st['ovr']['integ']['v']==12 and len([x for x in st['dmg']])==12,f'[{lang}] Integridade vira 12 caixas, com o motivo guardado',(base,len(st['dmg'])))
    pg.goto(B+'ficha.html#play');pg.wait_for_timeout(1200)
    ok(pg.locator('[data-v="int"] .ovrt').count()==1,f'[{lang}] selo amarelo “manual” no cartão de Integridade')
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('[data-act="ovclr"]');pg.click('[data-act="ovclr"]');pg.wait_for_timeout(200)
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");ok('ovr' not in st and len(st['dmg'])==int(base),f'[{lang}] voltar ao livro desfaz',len(st['dmg']))
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# itens 184, 178: formatação e @menções no Diário
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',npc:[{n:'Old Neil',x:'mentor'}],inv:[{n:'Revolver',q:1,s:1}],jr:[{t:'Sessão 1',x:''}]}))")
  pg.goto(B+'ficha.html#journal');pg.wait_for_selector('[data-iv="jr:0:x"]',timeout=15000)
  pg.fill('[data-iv="jr:0:x"]','Encontrei **@Old Neil** no *Clube*.\n- comprar @Revolver\n- voltar');pg.wait_for_timeout(300)
  pv=pg.locator('[data-jp="0"]');ok(pv.locator('b').count()==1 and pv.locator('i').count()==1 and pv.locator('li').count()==2,'prévia com negrito, itálico e lista')
  ok(pv.locator('.jrm').count()==2,'@menções viram links para Pessoas e inventário')
  pv.locator('.jrm').first.click();pg.wait_for_timeout(300);ok(pg.evaluate("document.activeElement.dataset.iv")=='npc:0:n','clicar a menção leva à pessoa')
  ok(pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).jr[0].x").startswith('Encontrei **@Old Neil**'),'o texto guardado continua puro')
  ok(not errs,'sem erros',errs[:2]);b.close()
# itens 298, 336: efeitos com duração em rodadas
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Sun',tier:'Low Sequence'}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('#efn',timeout=15000)
  pg.fill('#efn','Escudo de Luz');pg.fill('#efr','2');pg.click('[data-act="efadd"]');pg.wait_for_timeout(200)
  ok('Escudo de Luz · 2 rd' in pg.locator('.efxt').text_content(),'efeito entra com as rodadas')
  nxt=pg.locator('.sessrnd .step button').last
  nxt.click();pg.wait_for_timeout(200);ok('Escudo de Luz · 1 rd' in pg.locator('.efxt').text_content(),'nova rodada desconta 1')
  nxt.click();pg.wait_for_timeout(200);t=pg.locator('.efxt').inner_text()
  ok('Escudo de Luz ·' not in t and 'Escudo de Luz' in pg.locator('.efend').inner_text(),'acabou: sai da lista e avisa',t[:80])
  ok('Effect ended: Escudo de Luz.' in pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).log.join('|')"),'fica no registro')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 331: interruptor geral de automação
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',exh:2,adv:[{n:'Non-Standard Boon',c:2,id:'Non-Standard Boon',g:0}],bnr:7,bnp:'Patriarch'}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-rs2="auto"]',timeout=15000)
  ok('Exhaustion' in pg.locator('#mods').inner_text(),'com automação: Exaustão entra sozinha')
  pg.select_option('[data-rs2="auto"]','1');pg.wait_for_timeout(200)
  pg.locator('[data-st="bnr"][data-d="1"]').click();pg.wait_for_timeout(200)
  st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");ok(st['bnr']==8 and not st.get('rung'),'“só cálculos”: Semelhança 8 não desce degrau sozinha',(st['bnr'],st.get('rung')))
  pg.select_option('[data-rs2="auto"]','0');pg.wait_for_timeout(200)
  ok('Exhaustion' not in pg.locator('#mods').inner_text(),'“nenhuma”: modificadores não entram sozinhos')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 353: clicar no selo de Defeito/Vantagem leva a penalidade ou o bônus para o rolador
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence'}))")
  pg.goto(B+'ficha.html#build');pg.wait_for_timeout(2500)
  bb=pg.locator('.bonb').first
  if bb.count()==0:print('SKIP sem selo')
  else:
    neg='neg' in (bb.get_attribute('class') or '');txt=bb.locator('span').first.inner_text();bb.click();pg.wait_for_timeout(200)
    v=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))._bon");n=int(txt.strip('+−d'))
    ok(v==(-n if neg else n),'o selo vai para Dados de bônus',(txt,v))
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 170: ícones por tipo de item
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',inv:[{n:'Revólver',q:1,s:1,w:1},{n:'Mochila',q:1,s:0,cs:3,ms:1},{n:'Amuleto',q:1,s:0,o:'Mystical item · 3 uses'},{n:'Corda',q:1,s:1}]}))")
  pg.goto(B+'ficha.html#gear');pg.wait_for_selector('.invr .iic',timeout=15000)
  ts=[pg.locator('.invr .iic').nth(i).get_attribute('title') for i in range(4)];ok(ts==['Weapon','Container','Mystical','Item'],'um ícone por tipo',ts)
  ok(not errs,'sem erros',errs[:2]);b.close()
# itens 160, 162: ingredientes no inventário e “dá para preparar?”
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Mundane',rev:{'Fool-9':true}}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_timeout(2000)
  if pg.locator('[data-ing]').count()==0:print('SKIP sem fórmula à vista',pg.locator('.ingsum').count())
  else:
    t0=pg.locator('.ingsum').inner_text();n=pg.locator('.ingr').count()
    ok('You have 0 of' in t0,'resumo começa em zero',t0)
    for _ in range(n):
      if pg.locator('[data-ing]').count()==0:break
      pg.locator('[data-ing]').first.click();pg.wait_for_timeout(150)
    ok('you can prepare the potion' in pg.locator('.ingsum').inner_text(),'com todos no inventário: dá para preparar')
    inv=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).inv");ok(len(inv)==n and any('main' in x['o'] for x in inv) and any('supplementary' in x['o'] for x in inv),'ingredientes guardados como itens, principal e suplementar',len(inv))
  ok(not errs,'sem erros',errs[:2]);b.close()
