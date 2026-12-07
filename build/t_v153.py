"""bm-v135: arrastar itens entre “Com o personagem” e “Guardado em outro lugar” (166) e dar um item a outro personagem da campanha (167)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
def drag(pg,src,dst):
  # arrastar de verdade (eventos de arrastar do HTML) com o mesmo DataTransfer do começo ao fim
  dt=pg.evaluate_handle('new DataTransfer()')
  pg.dispatch_event(src,'dragstart',{'dataTransfer':dt});pg.dispatch_event(dst,'dragover',{'dataTransfer':dt});pg.dispatch_event(dst,'drop',{'dataTransfer':dt})
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('en','pt'):
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',inv:[{n:'Revolver',q:1,s:1},{n:'Lantern',q:1,s:1},{n:'Old letters',q:1,s:1,st:'1'}]}))}",lang)
    pg.goto(B+'ficha.html#gear');pg.wait_for_selector('.invg',timeout=15000)
    h=pg.locator('.invgh').all_text_contents()
    ok(len(h)==2 and h[0].endswith('2') and h[1].endswith('1'),T+' inventário em dois grupos com a contagem (166)',h)
    drag(pg,'[data-ih="0"]','.invg[data-ist="1"]');pg.wait_for_timeout(400)
    inv=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).inv.map(x=>[x.n,x.st||''])")
    ok(inv[0]==['Revolver','1'],T+' arrastar para “guardado” muda o lugar do item',inv)
    h=pg.locator('.invgh').all_text_contents();ok(h[0].endswith('1') and h[1].endswith('2'),T+' contagem atualizada',h)
    drag(pg,'[data-ih="2"]','.invg[data-ist="0"]');pg.wait_for_timeout(400)
    inv=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).inv.map(x=>[x.n,x.st||''])")
    ok(inv[2]==['Old letters',''],T+' e de volta para “com o personagem”',inv)
    ok(pg.locator('.invr select[aria-label]').count()>=3,T+' o seletor de cada item continua (teclado e celular)')
    pg.close()
  r=b.new_page(viewport={'width':1200,'height':1600});r.on('pageerror',lambda e:errs.append(str(e)));r.goto(B+'robots.txt');r.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',inv:[{n:'Revolver',q:1,s:1},{n:'Old',q:1,s:1,st:'1'}]}))");r.goto(B+'ficha.html#gear');r.wait_for_selector('.invg',timeout=15000)
  r.locator('[data-ih="0"]').drag_to(r.locator('.invgh').nth(1));r.wait_for_timeout(300)
  ok(r.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).inv[0].st")=='1','arrastando com o mouse de verdade também funciona')
  m=b.new_page(viewport={'width':360,'height':800},has_touch=True);m.on('pageerror',lambda e:errs.append(str(e)));m.goto(B+'robots.txt');m.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',inv:[{n:'Revolver',q:1,s:1}]}))");m.goto(B+'ficha.html#gear');m.wait_for_selector('.invg',timeout=15000)
  ok(m.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 167: dar um item a outro personagem da campanha
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':1000});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name,where='#/fichas'):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html'+where);pg.wait_for_timeout(900)
    login('u_gm','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    sids={}
    for uid,nm,inv in (('u_p1','Lane',"[{n:'Revolver',q:1,s:1}]"),('u_p2','Liam','[]')):
      login(uid,nm)
      sids[uid]=pg.evaluate(f"""(async()=>{{const s=await import('/js/store.js');const sid=await s.createSheet({{name:'{nm}',seq:9}},{{sv:2,name:'{nm}',path:'Moon',tier:'Low Sequence',inv:{inv}}},'cloud');const cid=await s.joinCampaign('{r['code']}');const cs=await s.myCampaigns();await s.attachSheet(sid,cs.find(x=>x.id===cid));return sid}})()""")
    login('u_p1','Lane','#/ficha/'+sids['u_p1']);pg.wait_for_selector('iframe.frame',timeout=15000);pg.wait_for_timeout(2500)
    fr=pg.frame_locator('iframe.frame');fr.locator('#tg').click();pg.wait_for_timeout(500)
    ok(fr.locator('[data-act="giveit"]').count()==1,T+' na campanha, cada item tem Dar (167)')
    fr.locator('[data-act="giveit"]').click();pg.wait_for_selector('.gvdlg [data-gto]',timeout=8000)
    ok('Liam' in pg.locator('.gvdlg').text_content() and 'Lane' not in pg.locator('.gvdlg .gvls').text_content(),T+' escolhe a quem dar, entre os outros jogadores')
    pg.click('.gvdlg [data-gto]');pg.wait_for_timeout(2500)
    st=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['sheets/{sids['u_p1']}'].data")
    ok(not st.get('inv') and any(('Revolver' in l and 'Liam' in l) for l in st.get('log',[])),T+' o item sai do inventário de quem deu e fica no registro',st.get('log',[])[:2])
    login('u_p2','Liam','#/ficha/'+sids['u_p2']);pg.wait_for_selector('iframe.frame',timeout=15000);pg.wait_for_timeout(2500)
    fr=pg.frame_locator('iframe.frame');fr.locator('#tp').click();pg.wait_for_timeout(600)
    t=fr.locator('.gmgive').text_content() if fr.locator('.gmgive').count() else ''
    ok('Revolver' in t and 'Lane' in t and ('De outros personagens' if lang=='pt' else 'From other characters') in t and (('· de' in t) if lang=='pt' else ('· from' in t)),T+' quem recebe vê o item, de quem veio, e aceita ou recusa',t[:120])
    fr.locator('.gmgive [data-gva]').click();pg.wait_for_timeout(2500)
    st=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['sheets/{sids['u_p2']}'].data")
    ok(any(x.get('n')=='Revolver' and x.get('o')=='Lane' for x in st.get('inv',[])) and any('Lane' in l for l in st.get('log',[])),T+' aceito, o item entra no inventário com a origem e no registro',st.get('inv'))
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
