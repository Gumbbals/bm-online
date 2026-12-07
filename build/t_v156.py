"""bm-v139: excluir a conta com confirmação digitada e a sugestão de baixar tudo antes (749)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,email in (('pt','lane@mail.com'),('en','u_g1@test')):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    uid='u_lane' if lang=='pt' else 'u_g1'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'Lane',email:'{email}'}}))")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(900)
    pg.evaluate("(async()=>{const s=await import('/js/store.js');await s.createSheet({name:'A',seq:9},{sv:2,name:'A',path:'Fool',tier:'Low Sequence'},'cloud');await s.createSheet({name:'B',seq:9},{sv:2,name:'B',path:'Sun',tier:'Low Sequence'},'cloud');await s.createCampaign('Minha mesa','')})()")
    # outra pessoa com campanha onde esta joga
    pg.goto(B+'index.html#/conta');pg.wait_for_selector('#acdel .acdz',timeout=15000)
    ok(pg.locator('#dlall').count()==1 and ('baixe todas' if lang=='pt' else 'download all') in pg.locator('.acdz').text_content(),T+' a área de excluir sugere baixar tudo antes (749)')
    pg.locator('.acdz summary').click()
    ok(pg.locator('#adp').count()==(1 if lang=='pt' else 0),T+' pede a senha só para conta de e-mail')
    pg.fill('#adw','sim');pg.click('#adf button[type=submit]');pg.wait_for_timeout(300)
    ok(('não confere' if lang=='pt' else 'does not match') in pg.locator('#ade').text_content(),T+' sem a palavra certa, não exclui')
    pg.fill('#adw','EXCLUIR' if lang=='pt' else 'delete')
    if lang=='pt':
      pg.fill('#adp','errada');pg.click('#adf button[type=submit]');pg.wait_for_timeout(500)
      ok('Senha incorreta' in pg.locator('#ade').text_content(),T+' senha errada: avisa e não apaga nada')
      n=pg.evaluate("Object.entries(JSON.parse(localStorage.getItem('FAKEFB'))).filter(([k,v])=>k.startsWith('sheets/')&&v.owner==='u_lane').length")
      ok(n==2,T+' as fichas continuam depois da senha errada',n)
      pg.fill('#adp','certa')
    pg.click('#adf button[type=submit]');pg.wait_for_timeout(1500)
    db=pg.evaluate("JSON.parse(localStorage.getItem('FAKEFB'))")
    left=[k for k,v in db.items() if (k.startswith('sheets/') and v.get('owner')==uid) or (k.startswith('campaigns/') and k.count('/')==1 and v.get('gm')==uid) or k.startswith(f'users/{uid}/') or (k.startswith('codes/') and v.get('gm')==uid)]
    ok(not left,T+' apaga fichas, campanhas, convites e índices da conta',left[:3])
    ok(pg.evaluate("localStorage.getItem('FAKEDELETED')")==uid and pg.url.endswith('#/'),T+' exclui o usuário e volta ao início')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
