"""bm-v27: Diário com busca e entrada fixada."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['en','pt']:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    sv=dict(sv=2,name='Ana',tier='Low Sequence',path='Fool',jr=[{'t':'Session 3','x':'Met Dunn at the station'},{'t':'Session 2','x':'Tingen fog, an omen'},{'t':'Session 1','x':'The notebook of Antigonus'}])
    pg.goto(B+'robots.txt');pg.evaluate("s=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',s[1]);localStorage.setItem('bm-sheet-v1',JSON.stringify(s[0]))}",[sv,lang])
    pg.goto(B+'ficha.html#journal');pg.wait_for_selector('#jrq',timeout=15000)
    pg.fill('#jrq','antigonus');pg.wait_for_timeout(300)
    vis=pg.locator('.jre:not([hidden])').count();ok(vis==1,f'[{lang}] busca no Diário filtra as entradas',vis)
    pg.fill('#jrq','zzzz');pg.wait_for_timeout(200);ok(not pg.locator('#jrnone').is_hidden(),f'[{lang}] aviso quando nada corresponde')
    pg.fill('#jrq','');pg.wait_for_timeout(200);ok(pg.locator('.jre:not([hidden])').count()==3,f'[{lang}] limpar a busca mostra tudo')
    pg.locator('[data-act="pinjr"][data-pj="2"]').click();pg.wait_for_timeout(400)
    first=pg.locator('.jre').first.get_attribute('data-jri');st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    ok(first=='2' and st['jr'][2].get('p') is True and st['jr'][0]['t']=='Session 3',f'[{lang}] fixar põe a entrada no topo sem mudar a ordem guardada',first)
    if lang=='pt':ok(pg.locator('#jrq').get_attribute('placeholder')=='Buscar no Diário','[pt] textos novos traduzidos',pg.locator('#jrq').get_attribute('placeholder'))
    pg.close()
  ok(not errs,'sem erros de página',errs[:2]);b.close()
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(accept_downloads=True);pg=c.new_page()
  sv=dict(sv=2,name='Ana Lee',tier='Low Sequence',path='Fool',jr=[{'t':'Session 1','x':'Fog'}],npc=[{'n':'Dunn','x':'Captain'}])
  pg.goto(B+'robots.txt');pg.evaluate("s=>{localStorage.clear();localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify(s))}",sv)
  pg.goto(B+'ficha.html#journal');pg.wait_for_selector('[data-act="jrmd"]',timeout=15000)
  with pg.expect_download() as d:pg.click('[data-act="jrmd"]')
  t=open(d.value.path(),encoding='utf8').read();ok(t.startswith('# Ana Lee') and '## Session 1' in t and '**Dunn**' in t and d.value.suggested_filename=='Ana Lee.md','Diário exportado em Markdown',d.value.suggested_filename)
  b.close()
# conta: fichas na conta e no aparelho, baixar tudo (Firebase falso)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(accept_downloads=True);c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';");pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("""()=>{localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-site-sheets',JSON.stringify({Ld1:{name:'Local 1',path:'Sun',seq:9,seqName:'',tier:'Low Sequence',sum:{},data:{name:'Local 1',path:'Sun',tier:'Low Sequence',attr:{Strength:2}},v:1,rev:0,created:1,updated:2}}))}""")
  pg.goto(B+'index.html#/entrar');pg.wait_for_timeout(1500);pg.locator('#g').click();pg.wait_for_timeout(2000)
  pg.goto(B+'index.html#/conta');pg.wait_for_selector('#dlall',timeout=15000)
  t=pg.locator('#acst').text_content();ok('0 fichas na conta' in t and '1 ficha só neste aparelho' in t,'conta: fichas na conta e só no aparelho',t[:120])
  import json as J
  with pg.expect_download() as d:pg.click('#dlall')
  data=J.load(open(d.value.path()));ok(data.get('bm')=='fichas' and len(data['sheets'])==1,'conta: baixar todas as fichas',len(data.get('sheets',[])))
  ok(not errs,'conta sem erros',errs[:2]);b.close()
# aviso perto do Descontrole Absoluto
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':900})
  for rung,lang,exp in [(3,'en','One rung from Absolute'),(4,'pt','passa ao Narrador'),(2,'en','')]:
    sv=dict(sv=2,name='Ana',tier='Low Sequence',path='Fool',rung=rung)
    pg.goto(B+'robots.txt');pg.evaluate("s=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',s[1]);localStorage.setItem('bm-sheet-v1',JSON.stringify(s[0]))}",[sv,lang])
    pg.goto(B+'ficha.html#play');pg.wait_for_timeout(2500)
    t=pg.locator('body').inner_text()
    if exp:ok(exp in t,f'Perda de Controle degrau {rung}: aviso ({lang})')
    else:ok('One rung from Absolute' not in t and 'Absolute Loss of Control: the character' not in t,'degrau 2: sem aviso')
  b.close()
