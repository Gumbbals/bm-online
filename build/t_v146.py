"""bm-v128: o Mestre anula uma rolagem com motivo; ela fica riscada no registro, com o motivo, e dá para desfazer (454)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1000)
    login('u_gm','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    login('u_p1','Lane')
    pg.evaluate(f"""(async()=>{{const s=await import('/js/store.js');const cid=await s.joinCampaign('{r['code']}');await s.addRoll(cid,'Destreza + Esquiva: 3 sucessos','Lane')}})()""")
    pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#feed .pc',timeout=15000);pg.wait_for_timeout(800)
    ok(pg.locator('#feed [data-vd]').count()==0,T+' jogador não vê o botão de anular')
    login('u_gm','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#feed [data-vd]',timeout=15000)
    ok(pg.locator('#feed [data-vd]').first.text_content().strip()==('Anular' if lang=='pt' else 'Void'),T+' Mestre vê Anular em cada rolagem')
    pg.locator('#feed [data-vd]').first.click();pg.wait_for_selector('.vdf input')
    pg.locator('.vdf button').click();pg.wait_for_timeout(300)
    ok(pg.locator('.vdf').count()==1,T+' sem motivo, não anula')
    pg.fill('.vdf input','dificuldade errada');pg.locator('.vdf button').click();pg.wait_for_selector('#feed .vdd',timeout=5000)
    t=pg.locator('#feed .vdd').text_content()
    ok(('Anulada pelo Mestre: dificuldade errada' if lang=='pt' else 'Voided by the GM: dificuldade errada') in t,T+' rolagem fica riscada com o motivo',t[-80:])
    ok(pg.evaluate("getComputedStyle(document.querySelector('#feed .vdd .trw')).textDecorationLine")=='line-through',T+' texto riscado, mas continua no registro')
    login('u_p1','Lane');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#feed .pc',timeout=15000);pg.wait_for_timeout(800)
    ok(pg.locator('#feed .vdn').count()==1 and pg.locator('#feed [data-vdx]').count()==0,T+' o jogador vê o motivo, sem poder desfazer')
    login('u_gm','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#feed [data-vdx]',timeout=15000)
    pg.locator('#feed [data-vdx]').click();pg.wait_for_timeout(800)
    ok(pg.locator('#feed .vdd').count()==0 and pg.locator('#feed [data-vd]').count()==1,T+' Desfazer anulação volta ao normal')
    if lang=='pt':
      pg.set_viewport_size({'width':360,'height':800});pg.locator('#feed [data-vd]').first.click();pg.wait_for_timeout(200)
      ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral com o campo do motivo')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 732: rolagens antigas de 60 em 60
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context();c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';");pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u_gm',displayName:'Mestre',email:'g@t'}))")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1000)
  cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa longa','');const all=JSON.parse(localStorage.getItem('FAKEFB'));const t0=Date.now()-1e7;for(let i=0;i<130;i++)all[`campaigns/${id}/rolls/r${String(i).padStart(3,'0')}`]={uid:'u_gm',name:'Mestre',text:'Rolagem '+i,at:t0+i*1000};localStorage.setItem('FAKEFB',JSON.stringify(all));return id})()")
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('#feed .pc',timeout=15000);pg.wait_for_timeout(800)
  n=lambda:pg.locator('#feed .pc').count()
  ok(n()==60 and pg.locator('#fmore').is_visible(),'registro mostra as 60 últimas e oferece as mais antigas (732)',n())
  pg.click('#fmore button');pg.wait_for_timeout(800)
  ok(n()==120 and pg.locator('#fmore').is_visible(),'mais 60, em ordem',n())
  tx=pg.locator('#feed .trw').all_text_contents()
  ok(tx[0]=='Rolagem 129' and tx[59]=='Rolagem 70' and tx[60]=='Rolagem 69' and tx[119]=='Rolagem 10','sem repetidas nem buracos',(tx[59:61]))
  pg.click('#fmore button');pg.wait_for_timeout(800)
  ok(n()==130 and not pg.locator('#fmore').is_visible(),'no fim, o botão some',n())
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 738: nenhuma consulta pede índice composto (igualdades se combinam sozinhas; orderBy só no mesmo campo do filtro de intervalo)
import re,os
st=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www','js','store.js'),encoding='utf8').read()
bad=[]
for q in re.findall(r'FB\.query\(([^;]*?)\)\)',st):
  ws=re.findall(r"FB\.where\('([^']+)','([^']+)'",q);ob=re.findall(r"FB\.orderBy\('([^']+)'",q)
  rng=[f for f,op in ws if op!='==']
  if ob and any(f!=ob[0] for f,_ in ws):bad.append(q[:90])
  if len(set(rng))>1:bad.append(q[:90])
ok(not bad,'nenhuma consulta precisa de índice composto (738)',bad)
# Item 916: esqueleto parado nas listas carregando
import time
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(service_workers='block');pg=c.new_page()
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt')")
  c.route('**/data/cam/idx.json',lambda r:(time.sleep(1.5),r.continue_()))
  pg.goto(B+'index.html#/compendio');pg.wait_for_selector('.empty:has(>.spin)',timeout=8000,state='attached')
  st=pg.evaluate("(()=>{const e=document.querySelector('.empty:has(>.spin)'),s=e.querySelector('.spin'),cs=getComputedStyle(e);return {spin:getComputedStyle(s).display,bg:cs.backgroundImage.includes('gradient'),txt:e.textContent.trim(),h:e.getBoundingClientRect().height}})()")
  ok(st['spin']=='none' and st['bg'] and st['h']>=100,'carregando: esqueleto no lugar do spinner (916)',st)
  ok('Carregando' in st['txt'],'o texto Carregando continua para leitores de tela')
  b.close()
