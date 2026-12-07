"""bm-v104: Perfil e Conta como duas abas (43)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u1',displayName:'Klein',email:'k@t'}))")
  pg.goto(B+'index.html#/perfil');pg.wait_for_selector('.pactabs',timeout=15000)
  ok(pg.locator('.pactabs a[aria-current="page"]').text_content()=='Perfil','aba Perfil marcada')
  pg.click('.pactabs a[href="#/conta"]');pg.wait_for_timeout(1200)
  ok(pg.locator('.pactabs a[aria-current="page"]').count()==1 and pg.locator('.pactabs a[aria-current="page"]').text_content()=='Conta','aba Conta marcada na rota da conta')
  pg.set_viewport_size({'width':360,'height':800});pg.wait_for_timeout(200);ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 31: compêndio por livro
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    pg.goto(B+'index.html#/compendio/livros');pg.wait_for_selector('.bk',timeout=15000)
    ok(pg.locator('.bk').count()==5,f'[{lang}] cinco livros')
    n1=pg.locator('.bk').nth(1).locator('li').count();n2=pg.locator('.bk').nth(2).locator('li').count();ok(n1+n2==22,f'[{lang}] os 22 Caminhos divididos entre Volume I e II',f'{n1}+{n2}')
    pg.locator('.bk').nth(1).locator('a').first.click();pg.wait_for_selector('#ps',timeout=15000);pg.wait_for_timeout(500)
    ok('caminhos' in pg.url and pg.locator('#ps').input_value()=='0','link leva ao Caminho no explorador',pg.url)
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# itens 818, 926, 939: erro junto do campo e e-mail mantido
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt')")
  pg.goto(B+'index.html#/entrar');pg.wait_for_selector('#fm',timeout=15000)
  pg.fill('#em','klein');pg.click('#fm button[type=submit]');pg.wait_for_timeout(200)
  ok(pg.get_attribute('#em','aria-invalid')=='true' and 'inválido' in pg.locator('#er-em').inner_text(),'e-mail inválido: erro embaixo do campo, marcado e ligado')
  ok(pg.evaluate("document.activeElement.id")=='em','o foco vai para o campo com problema')
  pg.fill('#em','klein@tingen.com');pg.click('#fm button[type=submit]');pg.wait_for_timeout(200)
  ok(pg.get_attribute('#pw','aria-invalid')=='true' and pg.locator('#er-em').inner_text()=='','senha vazia: erro só na senha')
  pg.click('#sw');pg.wait_for_timeout(200);ok(pg.input_value('#em')=='klein@tingen.com','trocar para criar conta mantém o e-mail digitado')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 938: âncora interna não troca a rota e leva o foco
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900},reduced_motion='reduce');pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
  pg.goto(B+'index.html#/compendio/livros');pg.wait_for_selector('.bk',timeout=15000)
  pg.evaluate("()=>{const a=document.createElement('a');a.href='#app';a.id='tlink';a.textContent='x';document.querySelector('.bk').append(a)}");pg.click('#tlink');pg.wait_for_timeout(200)
  ok(pg.url.endswith('#/compendio/livros') and pg.evaluate("document.activeElement.id")=='app','âncora interna rola e foca sem mudar a rota')
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 607: copiar campanha como modelo
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'gm1',displayName:'Mestre',email:'m@t'}))")
  pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1200)
  cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Tingen','Noite');await s.updateCampaign(id,{wiki:[{t:'Tingen',x:'Cidade'}],lines:'aranhas',members:{p1:{name:'Jogador'}}});await s.setGm(id,'notes',{text:'segredo'});return id})()")
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('#dcp',timeout=15000)
  pg.click('#dcp');pg.wait_for_timeout(1500)
  nid=pg.url.split('/')[-1];ok(nid!=cid,'abre a cópia',pg.url)
  r=pg.evaluate("(async n=>{const s=await import('/js/store.js');const cs=await s.myCampaigns();const c=cs.find(x=>x.id===n);const nt=await s.getGm(n,'notes');return {name:c&&c.name,members:c&&Object.keys(c.members||{}).length,lines:c&&c.lines,wiki:c&&c.wiki&&c.wiki.length,notes:nt&&nt.text}})('"+nid+"')")
  ok(r['name']=='Tingen (modelo)' and r['members']==0 and r['lines']=='aranhas' and r['wiki']==1 and r['notes']=='segredo','modelo leva wiki, Linhas e notas do Mestre, sem jogadores',r)
  ok(not errs,'sem erros',errs[:2]);b.close()
# itens 618, 641: ameaças do Volume IV na iniciativa
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-adv','1');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','en');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'gm1',displayName:'GM',email:'m@t'}))")
  pg.goto(B+'index.html#/campanhas');pg.wait_for_timeout(1000)
  cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createCampaign('Backlund','')})()")
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('[data-tv4]',timeout=20000)
  pg.click('[data-tv4]');pg.wait_for_selector('.tv4s',timeout=10000);n=pg.locator('.tv4s option').count()
  ok(n>=8,'lista as ameaças da Tabela 17.1',n)
  pg.select_option('.tv4s',index=1);pg.click('[data-tv4go]');pg.wait_for_timeout(1500)
  th=pg.evaluate("(async n=>{const s=await import('/js/store.js');return await s.getThreats(n)})('"+cid+"')")
  L=(th or {}).get('list',[]);ok(L and L[-1]['n']=='Alms Monk' and L[-1]['m']==9 and 'Eternal Aeon' in L[-1]['o'],'ameaça entra com Integridade e Espiritualidade da tabela',L[-1:] if L else th)
  ok(not errs,'sem erros',errs[:2]);b.close()
