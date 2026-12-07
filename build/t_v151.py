"""bm-v133: campanha de exemplo para o Mestre testar o painel sem mexer numa mesa de verdade (855, 727)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'u_gm',displayName:'Mestre',email:'g@t'}}))")
    pg.goto(B+'index.html#/campanhas');pg.wait_for_selector('#cdemo',timeout=15000)
    pg.click('#cdemo');pg.wait_for_selector('#wiki .wlist',timeout=15000);pg.wait_for_timeout(800)
    ok(pg.url.split('#')[1].startswith('/campanha/'),T+' o botão cria a campanha de exemplo e abre o painel (855)')
    ok(pg.locator('#wiki .wlist li').count()==3,T+' vem com páginas na wiki')
    ok(pg.locator('#feed .pc').count()>=1 and pg.locator('.tje').count()==1,T+' vem com enquete no registro e entrada no Diário da mesa')
    t=pg.locator('#cnote').text_content()
    ok(('Sessão de teste' if lang=='pt' else 'Test session') in t,T+' o aviso explica que é para treinar (727)',t[:80])
    pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1200)
    ok(pg.locator('#cdemo').count()==0,T+' com uma de exemplo já criada, o botão some')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 608: one-shot com personagens prontos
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
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('One-shot','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('[data-ivo]',state='attached',timeout=15000)
    pg.locator('.ivcf details').nth(1).locator('summary').click()
    for k in (0,1):pg.check(f'[data-ivo="{k}"]')
    pg.click('#ivf button[type=submit]');pg.wait_for_timeout(600)
    os_=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{r['id']}'].oneshot")
    ok(os_==[0,1],T+' Mestre escolhe os personagens prontos do one-shot (608)',os_)
    for uid,nm in (('u_p1','Lane'),('u_p2','Liam')):
      login(uid,nm);pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.joinCampaign('{r['code']}')}})()")
    login('u_p1','Lane','#/campanha/'+r['id']);pg.wait_for_selector('#osh [data-osp]',timeout=15000)
    ok(pg.locator('#osh [data-osp]').count()==2,T+' jogador vê os dois prontos para escolher')
    pg.locator('#osh [data-osp="0"]').click();pg.wait_for_selector('iframe.frame',timeout=15000);pg.wait_for_timeout(1500)
    sh=pg.evaluate("Object.entries(JSON.parse(localStorage.getItem('FAKEFB'))).filter(([k,v])=>k.startsWith('sheets/')&&v.owner==='u_p1').map(([k,v])=>[v.name,v.campaign])")
    ok(len(sh)==1 and sh[0][1]==r['id'],T+' escolher cria a ficha na conta do jogador, já ligada à campanha',sh)
    login('u_p2','Liam','#/campanha/'+r['id']);pg.wait_for_selector('#osh .osl',timeout=15000);pg.wait_for_timeout(400)
    ok(pg.locator('#osh [data-osp]').count()==1 and pg.locator('#osh [data-osp="0"]').count()==0,T+' o pronto escolhido fica marcado para os outros')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
