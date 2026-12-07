"""bm-v150: registro de quem mudou o quê na campanha (729) e relatórios anônimos de erro e desempenho, só com a opção ligada (985, 879)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name,where='#/fichas'):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html'+where);pg.wait_for_timeout(900)
    db=lambda:pg.evaluate("JSON.parse(localStorage.getItem('FAKEFB')||'{}')")
    login('u_gm','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa','');const cs=await s.myCampaigns();await s.updateCampaign(id,{notice:'Sessão sexta'});return {id,code:cs.find(x=>x.id===id).code}})()")
    login('u_p1','Lane');pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()");pg.wait_for_timeout(500)
    logs=[v for k,v in db().items() if k.startswith(f"campaigns/{r['id']}/log/")]
    ok(any(x.get('w')=='notice' and x.get('uid')=='u_gm' for x in logs) and any(x.get('w')=='join' and x.get('uid')=='u_p1' for x in logs),T+' o registro anota a parte mudada e quem mudou (729)',[x.get('w') for x in logs])
    ok(all(set(x)<= {'uid','name','w','at'} for x in logs),T+' sem o conteúdo da mudança')
    login('u_gm','Mestre','#/campanha/'+r['id']);pg.wait_for_selector('.clog',state='attached',timeout=15000)
    pg.evaluate("document.querySelector('.clog').open=true");pg.wait_for_timeout(800)
    tx=pg.locator('.clog ul').inner_text()
    ok(('aviso' in tx if lang=='pt' else 'notice' in tx) and 'Lane' in tx,T+' o Mestre vê o registro, com nomes legíveis',tx[:80])
    login('u_p1','Lane','#/campanha/'+r['id']);pg.wait_for_timeout(2500)
    ok(pg.locator('.clog').count()==0,T+' o jogador não vê o registro')
    # 985/879: desligado por padrão
    login('u_p1','Lane','#/conta');pg.wait_for_selector('#diagc',timeout=15000)
    ok(not pg.is_checked('#diagc'),T+' relatórios anônimos vêm desligados')
    pg.evaluate("setTimeout(()=>{throw new Error('falha de teste em lane@exemplo.com')},0)");pg.wait_for_timeout(800)
    ok(not [k for k in db() if k.startswith('diag/')],T+' desligado: nenhum erro sai do aparelho')
    pg.check('#diagc');pg.wait_for_timeout(300)
    pg.evaluate("setTimeout(()=>{throw new Error('falha dois em lane@exemplo.com com \"Klein Moretti\"')},0)");pg.wait_for_timeout(1000)
    d=[v for k,v in db().items() if k.startswith('diag/')]
    ok(len(d)==1 and d[0]['k']=='err',T+' ligado: o erro é enviado (985)',d)
    ok(d and 'uid' not in d[0] and '@' not in d[0].get('m','') and 'Klein' not in d[0].get('m',''),T+' sem conta, e-mail nem texto entre aspas',d and d[0].get('m'))
    pg.evaluate("document.dispatchEvent(new Event('visibilitychange'))");pg.evaluate("Object.defineProperty(document,'visibilityState',{value:'hidden',configurable:true});dispatchEvent(new Event('visibilitychange'));document.dispatchEvent(new Event('visibilitychange'))");pg.wait_for_timeout(800)
    v=[x for x in db().values() if isinstance(x,dict) and x.get('k')=='vit']
    ok(len(v)==1 and v[0].get('lcp',0)>0,T+' e o desempenho da visita vai uma vez, ao sair (879)',v)
    c.close()
  ok(not [e for e in errs if 'falha' not in e],'sem erros',errs[:2]);b.close()
