"""bm-v117: barra inferior de 4 ícones no celular no lugar do menu de três traços (30)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':390,'height':844});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
  pg.goto(B+'index.html#/fichas');pg.wait_for_selector('#bnav a',timeout=15000);pg.wait_for_timeout(500)
  ok(pg.locator('#bnav a').count()==4 and pg.locator('#bnav').is_visible(),'quatro atalhos na barra inferior')
  ok(not pg.locator('#menu').is_visible(),'sem menu de três traços no celular')
  ok(pg.locator('#bnav a[aria-current="page"]').inner_text().strip()=='Fichas','marca a página atual')
  pg.click('#bnav a[href="#/compendio"]');pg.wait_for_timeout(1200);ok('#/compendio' in pg.url,'navega pela barra')
  r=pg.evaluate("(()=>{const n=document.getElementById('bnav').getBoundingClientRect();return [Math.round(n.bottom),innerHeight,Math.min(...[...document.querySelectorAll('#bnav a')].map(a=>a.getBoundingClientRect().height))]})()")
  ok(r[0]==r[1] and r[2]>=44,'presa no rodapé, alvos de toque de 44 px ou mais',r)
  ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),'sem rolagem lateral')
  pg.set_viewport_size({'width':1280,'height':900});pg.wait_for_timeout(200);ok(not pg.locator('#bnav').is_visible(),'no computador, a barra some')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 893: deslizar entre abas da ficha
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Sun',tier:'Low Sequence'}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_timeout(1500)
  sw=lambda x0,x1:pg.evaluate("a=>{const el=document.querySelector('h2')||document.body;const mk=(x)=>new Touch({identifier:1,target:el,clientX:x,clientY:300});el.dispatchEvent(new TouchEvent('touchstart',{touches:[mk(a[0])],changedTouches:[mk(a[0])],bubbles:true}));el.dispatchEvent(new TouchEvent('touchend',{touches:[],changedTouches:[mk(a[1])],bubbles:true}))}",[x0,x1])
  sw(320,80);pg.wait_for_timeout(300);ok(pg.url.endswith('#gear'),'deslizar para a esquerda vai para a próxima aba',pg.url)
  sw(80,320);pg.wait_for_timeout(300);ok(pg.url.endswith('#play'),'para a direita volta',pg.url)
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 902: campo em foco sobe para o meio da tela no toque
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':390,'height':500},has_touch=True,is_mobile=True);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Sun',tier:'Low Sequence',jr:[{t:'a',x:''}]}))")
  pg.goto(B+'ficha.html#journal');pg.wait_for_timeout(1500)
  pg.evaluate("scrollTo(0,0)");pg.focus('[data-iv="jr:0:x"]');pg.wait_for_timeout(700)
  y=pg.evaluate("(()=>{const r=document.querySelector('[data-iv=\"jr:0:x\"]').getBoundingClientRect();return [r.top,r.bottom,innerHeight]})()")
  ok(y[0]>=0 and y[1]<=y[2],'o campo fica visível',y)
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 213: ordem dos cartões da aba Jogo
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Sun',tier:'Low Sequence'}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="clay"]',timeout=15000)
  pg.click('[data-act="clay"]');pg.wait_for_selector('.cordl li');K=[x.strip() for x in pg.locator('.cordl li > span:first-child').all_inner_texts()]
  pg.locator('[data-act="cmov"][data-i="1"][data-d="-1"]').click();pg.wait_for_timeout(200)
  st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).cord");ok(st and st[0]==K[1] and st[1]==K[0],'subir troca a ordem e guarda na ficha',st[:3] if st else st)
  pg.click('[data-act="close"]');pg.reload();pg.wait_for_timeout(1500)
  first=pg.evaluate("(()=>{const cs=[...document.querySelectorAll('#vplay>.card')].filter(c=>!c.hidden&&c.querySelector(':scope>h2'));cs.sort((a,b)=>(+getComputedStyle(a).order)-(+getComputedStyle(b).order));return cs[0].querySelector('h2').dataset.k})()")
  ok(first==K[1],'depois de recarregar, o cartão escolhido vem primeiro',first)
  pg.click('[data-act="clay"]');pg.click('[data-act="creset"]');pg.wait_for_timeout(200);ok(pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).cord") is None,'voltar ao padrão')
  ok(not errs,'sem erros',errs[:2]);b.close()
# itens 145, 146: versões automáticas a cada avanço, comparação e restauração
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Sun',tier:'Low Sequence',det:4,detT:4,vers:[{at:Date.UTC(2026,10,1),seq:9,name:'C',d:{sv:2,name:'C',path:'Sun',tier:'Low Sequence',det:2,detT:2}}]}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="vers"]',timeout=15000)
  pg.click('[data-act="vers"]');pg.wait_for_selector('.verr');pg.evaluate("document.querySelector('.verr').open=true");pg.wait_for_timeout(100)
  t=pg.locator('.verr').text_content();ok('Maximum Determination' in t and 'change' in t,'compara a versão com a ficha atual, campo a campo',t[:160])
  pg.click('[data-act="verres"]');pg.wait_for_timeout(300);st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
  ok(st['det']==2 and len(st['vers'])==2,'restaurar volta os números e guarda a ficha de antes como nova versão',(st['det'],len(st['vers'])))
  ok(not errs,'sem erros',errs[:2]);b.close()
# itens 250, 653: fichas de NPC em meio A4
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';window.print=()=>{window._printed=(window._printed||0)+1}")
  pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'gm1',displayName:'GM',email:'m@t'}))")
  pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1000)
  cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Tingen','');await s.setThreats(id,{list:[{n:'Cultista',ini:'5',m:7,d:0,o:'Faca'},{n:'Lobo',ini:'',m:6,d:0,o:''},{n:'',m:8}],turn:0,round:1});return id})()")
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('[data-tprint]',timeout=15000);pg.click('[data-tprint]');pg.wait_for_timeout(300)
  ok(pg.evaluate("window._printed")==1 and pg.locator('#npcpr .npcc').count()==2,'imprime uma ficha por NPC com nome (sem as linhas vazias)')
  ok(pg.locator('#npcpr .npcc').first.locator('.npb').count()==7,'Integridade em caixas para marcar')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 224: ficha validada pelo Mestre
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'gm1',displayName:'GM',email:'m@t'}))")
  pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1000)
  r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Tingen','');await s.updateCampaign(id,{members:{gm1:{name:'GM'}}});const sid=await s.createSheet({name:'Klein',path:'Fool',seq:9,tier:'Low Sequence'},{sv:2,name:'Klein',path:'Fool',tier:'Low Sequence'},'cloud');await s.attachSheet(sid,{id,name:'Tingen',gm:'gm1'});return {id,sid}})()")
  pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('[data-vld]',timeout=15000)
  pg.click('[data-vld]');pg.wait_for_timeout(1500)
  ok('Validada pelo Mestre em' in pg.locator('#cards').text_content(),'selo com a data no cartão da ficha')
  pg.goto(B+'index.html#/ficha/'+r['sid']);pg.wait_for_timeout(3500)
  ok(pg.locator('.vldp .vld').count()==1,'a ficha mostra o selo de validada')
  ok(not errs,'sem erros',errs[:2]);b.close()
