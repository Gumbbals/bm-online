"""bm-v147: uso offline (884, 885), ordem de iniciativa para o OBS (690) e endereços legíveis dos Caminhos (973)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-keep','x')")
    # 884/885: na página de versão aparece o tamanho da cópia offline, a lista de Caminhos e o botão de limpar
    pg.goto(B+'index.html#/versao');pg.wait_for_selector('#offcl',timeout=15000)
    ok(pg.locator('.offl input').count()==22,T+' lista os 22 Caminhos para guardar',pg.locator('.offl input').count())
    pg.evaluate("caches.open('bm-v1').then(c=>c.put('x.txt',new Response('a')))");pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('details.offp').open=true");pg.check('.offl input[value=\"3\"]');pg.click('#offdl');pg.wait_for_timeout(1500)
    got=pg.evaluate("caches.match('data/cam/3.json').then(r=>!!r)")
    ok(got,T+' baixa o Caminho marcado para o cache (884)')
    ok(pg.locator('.offl input[value=\"3\"]').is_disabled(),T+' e marca como guardado')
    pg.click('#offcl');pg.wait_for_timeout(800)
    ks=pg.evaluate("caches.keys()")
    ok(not [k for k in ks if k.startswith('bm-')],T+' limpar apaga só a cópia do site (885)',ks)
    ok(pg.evaluate("localStorage.getItem('bm-keep')")=='x',T+' e não mexe nos dados guardados')
    # 973: endereço legível leva à Sequência certa do Caminho certo
    pg.goto(B+'index.html#/caminhos/'+('enforcado' if lang=='pt' else 'hanged-man')+'/'+('sequencia-7' if lang=='pt' else 'sequence-7'));pg.wait_for_timeout(2500)
    h=pg.evaluate("location.hash");tx=pg.locator('#app').inner_text()
    ok(h.startswith('#/compendio/caminhos/'),T+' o atalho vira o endereço do compêndio',h)
    ok(('Enforcado' if lang=='pt' else 'Hanged Man') in tx and ('Sequência 7' in tx or 'Sequence 7' in tx),T+' e abre o Caminho e a Sequência pedidos (973)')
    # 690: ordem para o OBS
    def login(uid,name,where='#/fichas'):
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'{uid}',displayName:'{name}',email:'{uid}@t'}}))")
      pg.goto(B+'index.html'+where);pg.wait_for_timeout(900)
    login('u_gm','Mestre')
    cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa','');await s.updateCampaign(id,{ord:{r:2,t:1,p:false,l:[{n:'Klein',i:14},{n:'Audrey',i:11},{n:'Cultista',i:null}]}});return id})()")
    pg.goto(B+'index.html#/obs/'+cid);pg.wait_for_selector('.obsw li',timeout=15000)
    bg=pg.evaluate("getComputedStyle(document.body).backgroundColor");hd=pg.evaluate("getComputedStyle(document.querySelector('header.top')).display")
    ok(bg in ('rgba(0, 0, 0, 0)','transparent') and hd=='none',T+' fundo transparente, sem o resto do site (690)',(bg,hd))
    ok(pg.locator('.obsw li').count()==3 and 'Audrey' in pg.locator('.obsw li.cur').inner_text(),T+' mostra a ordem e a vez')
    pg.evaluate(f"(async()=>{{const s=await import('/js/store.js');await s.updateCampaign('{cid}',{{ord:{{r:2,t:2,p:true,l:[{{n:'Klein',i:14}},{{n:'Audrey',i:11}},{{n:'Cultista',i:null}}]}}}})}})()");pg.wait_for_timeout(800)
    ok('Cultista' in pg.locator('.obsw li.cur').inner_text(),T+' atualiza ao vivo')
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(600)
    ok(not pg.evaluate("document.documentElement.classList.contains('obs')"),T+' ao sair, o site volta ao normal')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
