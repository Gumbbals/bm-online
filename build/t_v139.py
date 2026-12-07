"""bm-v108: marca d'água do Caminho na ficha, desligável (212)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Sun',tier:'Low Sequence'}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('#wmk svg',timeout=15000)
  ok(pg.get_attribute('#wmk','data-p')=='Sun','marca d’água do Caminho do Sol')
  ok(pg.evaluate("getComputedStyle(document.getElementById('wmk')).pointerEvents")=='none','não atrapalha cliques')
  pg.uncheck('#wmck');pg.wait_for_timeout(200);ok(pg.locator('#wmk').count()==0,'desligar tira a marca')
  pg.reload();pg.wait_for_timeout(1500);ok(pg.locator('#wmk').count()==0,'a escolha fica salva no aparelho')
  pg.emulate_media(media='print')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 148: retrato com moldura e símbolo
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  px='data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=='
  pg.goto(B+'robots.txt');pg.evaluate("p=>{localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Moon',tier:'Low Sequence',ico:p}))}",px)
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('#avb .avsym svg',timeout=15000)
  ok(pg.locator('#avb.has').count()==1,'retrato com moldura e o símbolo do Caminho no canto')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 138: campo de marcas e mudanças
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Moon',tier:'Low Sequence'}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('#mkt',timeout=15000);pg.fill('#mkt','Olhos dourados desde a Semelhança 6');pg.wait_for_timeout(800)
  ok(pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).mkt")=='Olhos dourados desde a Semelhança 6','marcas físicas guardadas na ficha')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 696: Linhas e Véus da Dádiva
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,want in (('en','sexuality and desire, human sacrifice'),('pt','sexualidade e desejo, sacrifício humano')):
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-adv','1');localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',det:7,detT:7,adv:[{n:'Non-Standard Boon',c:12,id:'Non-Standard Boon',g:0}],bnp:'Patriarch',bnr:6}))}",lang)
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('.lvn',timeout=15000)
    for _ in range(30):
      t=pg.locator('.lvn').inner_text()
      if want.split(',')[0] in t:break
      pg.wait_for_timeout(250)
    ok(want in t.replace('doença e corpo, ','').replace('disease and the body, ',''),f'[{lang}] Dádiva do Patriarca na Sequência 4 lembra Linhas e Véus',t[:160])
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 698: Mestre esconde o degrau da Escada
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','en');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'gm1',displayName:'GM',email:'m@t'}))")
  pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1000)
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Horror','');const sid=await s.createSheet({name:'Audrey',path:'Visionary',seq:9,tier:'Low Sequence'},{sv:2,name:'Audrey',path:'Visionary',tier:'Low Sequence',rung:2},'cloud');return {id,sid}})()")
  pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#chrg',timeout=15000);pg.check('#chrg');pg.wait_for_timeout(1800)
  cs=pg.evaluate("(async n=>{const s=await import('/js/store.js');return (await s.myCampaigns()).find(x=>x.id===n)})('"+r['id']+"')")
  ok(cs and cs.get('hideR') is True,'opção salva na campanha')
  # jogador: outra conta abre a ficha ligada à campanha
  pg.evaluate("(async a=>{const s=await import('/js/store.js');await s.attachSheet(a.sid,{id:a.id,name:'Horror'})})",r)
  pg.goto(B+'index.html#/ficha/'+r['sid']);pg.wait_for_selector('iframe.frame',timeout=15000);pg.wait_for_timeout(2500)
  fr=pg.frame_locator('iframe.frame');fr.locator('#tp').click();pg.wait_for_timeout(800);gmv=fr.locator('select[data-rs2="rung"]').count()
  ok(gmv>=1,'o Mestre continua vendo o degrau na ficha',gmv)
  pg.evaluate("()=>{const f=document.querySelector('iframe.frame');f.contentWindow.postMessage({bmHideR:true},'*')}");pg.wait_for_timeout(500)
  ok(fr.locator('.hidr').count()==1 and fr.locator('select[data-rs2="rung"]').count()==0,'com a opção, a ficha do jogador esconde o degrau')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 679: combate do Mestre põe a ficha no modo Combate (mensagem do site para a ficha no iframe)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','en')")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1000)
  sid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createSheet({name:'C',path:'Sun',seq:9,tier:'Low Sequence'},{sv:2,name:'C',path:'Sun',tier:'Low Sequence',_qm:'s'},'local')})()")
  pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_selector('iframe.frame',timeout=15000);pg.wait_for_timeout(2000)
  fr=pg.frame_locator('iframe.frame');fr.locator('#tp').click();pg.wait_for_timeout(600)
  send=lambda v:pg.evaluate("v=>document.querySelector('iframe.frame').contentWindow.postMessage({bmCombat:v},'*')",v)
  send(True);pg.wait_for_timeout(500)
  ok(fr.locator('[data-qm="c"]').get_attribute('aria-pressed')=='true' and 'The Narrator started combat' in fr.locator('.qr').inner_text(),'o Mestre começa o combate: ficha vai para o modo Combate')
  send(False);pg.wait_for_timeout(500)
  ok(fr.locator('[data-qm="s"]').get_attribute('aria-pressed')=='true','fim do combate: volta ao modo de antes (Social)')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 672: quem está online na campanha
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'gm1',displayName:'Mestre',email:'m@t'}))")
  pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1000)
  cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Tingen','');await s.updateCampaign(id,{members:{p1:{name:'Klein',on:Date.now()},p2:{name:'Old Neil',on:Date.now()-36e5}}});return id})()")
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('#mem .mem',timeout=15000);pg.wait_for_timeout(1500)
  ok(pg.locator('#mem .ondot').count()==2,'Mestre (aberto agora) e Klein aparecem online; Old Neil, não',pg.locator('#mem').inner_text()[:120])
  cs=pg.evaluate("(async n=>{const s=await import('/js/store.js');return (await s.myCampaigns()).find(x=>x.id===n)})('"+cid+"')")
  ok(cs and cs.get('gmOn') and abs(cs['gmOn']-pg.evaluate('Date.now()'))<60000,'abrir a campanha marca o sinal de online')
  ok(not errs,'sem erros',errs[:2]);b.close()
