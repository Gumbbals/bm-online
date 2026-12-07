"""bm-v152: exportar a campanha inteira num arquivo (669) e importar a de outro Mestre (670)."""
import json
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900},accept_downloads=True);c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name,where='#/fichas'):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html'+where);pg.wait_for_timeout(900)
    login('u_gm','Mestre')
    r=pg.evaluate("""(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Noites de Tingen','Cidade de névoa');const cs=await s.myCampaigns();
      await s.updateCampaign(id,{wiki:[{id:'w1',t:'Tingen',x:'Cidade do Reino de Loen.',at:1}],notice:'Sexta 20h'});await s.setNotes(id,'O diário está com o padre.');
      await s.setThreats(id,{list:[{n:'Cultista',ini:12,m:8,d:0,o:'',sq:'9'}],turn:0,round:1});await s.addJournal(id,'Chegamos a Tingen','Klein');return {id,code:cs.find(x=>x.id===id).code}})()""")
    login('u_p1','Lane');pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}');await s.addJournal('{r['id']}','Achei uma pista','Lane')}})()")
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#xcex',state='attached',timeout=15000)
    pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
    with pg.expect_download() as dl:pg.click('#xcex')
    path=dl.value.path();o=json.load(open(path))
    ok(o.get('bm')=='campanha' and o['camp']['wiki'][0]['t']=='Tingen' and o['gm']['notes']['text'].startswith('O diário') and o['gm']['threats']['list'][0]['n']=='Cultista',T+' o arquivo leva wiki, notas e ameaças (669)')
    ok(len(o['journal'])==2 and o['journal'][0]['text']=='Chegamos a Tingen',T+' e o diário inteiro, em ordem')
    s=json.dumps(o)
    ok('members' not in o['camp'] and r['code'] not in s and 'u_p1' not in s and 'u_gm' not in s,T+' sem jogadores, convite nem contas')
    login('u_gm2','Outra Mestra','#/campanhas');pg.wait_for_selector('#xcim',state='attached',timeout=15000)
    pg.set_input_files('#xcim',path);pg.wait_for_timeout(2500)
    h=pg.evaluate("location.hash");nid=h.split('/')[-1]
    db=pg.evaluate("JSON.parse(localStorage.getItem('FAKEFB'))");C=db.get('campaigns/'+nid,{})
    ok(h.startswith('#/campanha/') and nid!=r['id'] and C.get('gm')=='u_gm2' and not C.get('members'),T+' importar cria uma campanha nova, da Mestra que importou, sem jogadores (670)',(h,C.get('gm')))
    ok(any(w['t']=='Tingen' for w in C.get('wiki',[])) and any('Achei uma pista' in w['x'] for w in C.get('wiki',[])),T+' com a wiki e o diário como página da wiki')
    ok(db.get(f'campaigns/{nid}/gm/threats',{}).get('list',[{}])[0].get('n')=='Cultista' and 'padre' in db.get(f'campaigns/{nid}/gm/notes',{}).get('text',''),T+' e as ameaças e notas do Mestre')
    open('/tmp/claude-0/-home-claude/9f5c37ca-7efc-5956-9cff-968465eeb0a2/scratchpad/bad.json','w').write('{"bm":"fichas"}')
    pg.goto(B+'index.html#/campanhas');pg.wait_for_selector('#xcim',state='attached',timeout=15000);pg.set_input_files('#xcim','/tmp/claude-0/-home-claude/9f5c37ca-7efc-5956-9cff-968465eeb0a2/scratchpad/bad.json');pg.wait_for_timeout(800)
    ok(pg.evaluate("location.hash")=='#/campanhas',T+' arquivo que não é campanha é recusado com aviso')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Pedido do usuário: pedir rolagem a um jogador só
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name,where='#/fichas'):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html'+where);pg.wait_for_timeout(900)
    login('u_gm','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    for u,n in (('u_p1','Lane'),('u_p2','Ana')):
      login(u,n);pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#rqto',state='attached',timeout=15000);pg.wait_for_timeout(1500)
    pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
    opts=pg.evaluate("[...document.querySelectorAll('#rqto option')].map(o=>o.textContent)")
    ok('Lane' in opts and 'Ana' in opts,T+' a lista traz Todos e cada jogador',opts)
    pg.select_option('#rqto','u_p1');pg.wait_for_timeout(200)
    ok('Lane' in pg.locator('#rqgo').text_content(),T+' o botão diz para quem vai o pedido',pg.locator('#rqgo').inner_text())
    pg.click('#rqgo');pg.wait_for_timeout(800)
    rq=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{r['id']}'].req")
    ok(rq.get('to')=='u_p1' and rq.get('tn')=='Lane',T+' o pedido guarda só esse jogador',rq)
    login('u_p1','Lane','#/campanha/'+r['id']);pg.wait_for_selector('.creq',timeout=15000);tx=pg.locator('.creq').inner_text()
    ok(('a você' in tx if lang=='pt' else 'from you' in tx),T+' o escolhido vê o pedido dirigido a ele',tx[:60])
    login('u_p2','Ana','#/campanha/'+r['id']);pg.wait_for_selector('.creq',timeout=15000);tx=pg.locator('.creq').inner_text()
    ok('Lane' in tx and pg.locator('.creq [data-rqroll]').count()==0,T+' os outros veem para quem é, sem o botão de rolar',tx[:60])
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('#rqto',state='attached',timeout=15000);pg.wait_for_timeout(1200)
    pg.select_option('#rqto','');pg.click('#rqgo');pg.wait_for_timeout(800)
    rq=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{r['id']}'].req")
    ok('to' not in rq,T+' com Todos, volta a valer para a mesa inteira')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# 954: guia Seu primeiro Mestre com o Cenário 1 do Livro de Regras
with sync_playwright() as p:
  b=p.chromium.launch()
  for lang,w in (('pt','EXPEDIENTE DE TINGEN'),('en','OFFICE HOURS IN TINGEN')):
    pg=b.new_page();pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-lang','{lang}')")
    pg.goto(B+'index.html#/guia/primeiro');pg.wait_for_selector('.gsec',timeout=15000);tx=pg.locator('#app').inner_text()
    ok(pg.locator('.gsec').count()==4 and w in tx.upper(),f'[{lang}] guia do primeiro Mestre traz o ciclo da sessão e o Cenário 1 (954)',pg.locator('.gsec').count())
    pg.close()
  b.close()
