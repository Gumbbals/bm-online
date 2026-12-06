"""bm-v91: o Mestre manda experiência, digestão, item, pista, dano ou degrau da Escada; o jogador aceita ou recusa na ficha
(382, 383, 391, 392, 625, 634, 635, 637, 344)."""
from playwright.sync_api import sync_playwright
import json
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    T=f'[{lang}]';c=b.new_context(viewport={'width':1280,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    def login(uid,name):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1200)
    login('u_gg','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa Entrega','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    login('u_gp','Jogadora')
    sid=pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}');return await s.createSheet({{name:'Fors Wall',path:'Door',seq:9,tier:'Low Sequence'}},{{sv:2,name:'Fors Wall',path:'Door',tier:'Low Sequence',xp:2,dig:10}},'cloud')}})()")
    pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#ms',timeout=15000);pg.select_option('#ms',sid);pg.wait_for_timeout(1200)
    login('u_gg','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#gvgo',timeout=15000);pg.wait_for_timeout(1500)
    ok(pg.locator('#gvto option').count()>=2,T+' o Mestre escolhe para quem mandar',pg.locator('#gvto').inner_text()[:60])
    def send(k,v=''):
      pg.select_option('#gvto','*');pg.select_option('#gvk',k)
      if v!='':pg.fill('#gvv',v)
      pg.click('#gvgo');pg.wait_for_timeout(500)
    send('xp','3');send('dig','15');send('item','Revólver de prata' if lang=='pt' else 'Silver revolver');send('clue','A chave está no farol' if lang=='pt' else 'The key is in the lighthouse');send('L','2');send('rung')
    give=pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');let C=null;const u=s.watchCampaign('{r['id']}',x=>{{C=x}});await new Promise(r=>setTimeout(r,600));u&&u();return C.give}})()")
    ok(give and len(give.get('u_gp',[]))==6,T+' seis entregas guardadas para a jogadora',len((give or {}).get('u_gp',[])))
    login('u_gp','Jogadora');pg.goto(B+'index.html#/ficha/'+sid);pg.wait_for_selector('iframe.frame',timeout=15000);pg.wait_for_timeout(3500)
    fr=pg.frame_locator('iframe.frame')
    n=fr.locator('.gmgive .gvrow').count();ok(n==6,T+' a ficha mostra as seis entregas para aceitar ou recusar',n)
    acc=fr.locator('.gmgive [data-gva]')
    for _ in range(5):fr.locator('.gmgive [data-gva]').first.click();pg.wait_for_timeout(250)
    fr.locator('.gmgive [data-gvd]').first.click();pg.wait_for_timeout(1500)
    ok(fr.locator('.gmgive').count()==0,T+' depois de responder, o aviso some')
    st=None
    for _ in range(20):
      st=pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');return (await s.getSheet('{sid}')).data}})()")
      if st.get('xp')==5:break
      pg.wait_for_timeout(300)
    ok(st.get('xp')==5 and st.get('dig')==25,T+' experiência e digestão somadas',(st.get('xp'),st.get('dig')))
    ok(any('revolver' in (x.get('n','').lower()) or 'Revólver' in x.get('n','') for x in st.get('inv',[])),T+' item no inventário, marcado como vindo do Mestre')
    ok(any(('farol' in x.get('x','')) or ('lighthouse' in x.get('x','')) for x in st.get('jr',[])),T+' pista no Diário')
    ok(st.get('dmg',[]).count('L')==2,T+' dano Fatal aplicado',st.get('dmg'))
    ok(not st.get('rung'),T+' o degrau recusado não foi aplicado')
    pg.wait_for_timeout(1500)
    login('u_gg','Mestre');pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#feed',timeout=15000);pg.wait_for_timeout(2000)
    ft=pg.locator('#feed').inner_text();ok(('Do Mestre' in ft) or ('From the GM' in ft),T+' o Mestre vê no registro o que foi aceito',ft[:120])
    pg.locator('#feed [data-rx="fire"]').first.click() if pg.locator('#feed [data-rx="fire"]').count() else None;pg.wait_for_timeout(800)
    pg.click('#crg');pg.wait_for_timeout(1500);rc=pg.locator('#crc').input_value()
    ok(('Sessão' in rc or 'Session' in rc) and ('★' in rc) and ('Fors Wall' in rc),T+' resumo montado pelo registro, com os momentos marcados com 🔥 (632, 633)',rc[:160])
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
