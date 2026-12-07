"""bm-v132: “Mestre definiu” (64): o Mestre grava no convite o Nível de partida e os Caminhos permitidos; o jogador cola o código no começo da criação guiada e a escolha segue essas regras."""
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
    login('u_gm','Mestre')
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');const id=await s.createCampaign('Mesa de Tingen','');const cs=await s.myCampaigns();return {id,code:cs.find(x=>x.id===id).code}})()")
    pg.goto(B+'index.html#/campanha/'+r['id']);pg.wait_for_selector('#ivt',timeout=15000)
    pg.select_option('#ivt','Mid Sequence');pg.locator('.ivcf details summary').first.click()
    for k in ('Moon','Sun'):pg.check(f'[data-ivp="{k}"]')
    pg.click('#ivf button[type=submit]');pg.wait_for_timeout(500)
    cd=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['codes/{r['code']}'].cfg")
    ok(cd=={'tier':'Mid Sequence','paths':['Sun','Moon']} or (cd and cd['tier']=='Mid Sequence' and sorted(cd['paths'])==['Moon','Sun']),T+' Mestre grava no convite o Nível e os Caminhos para fichas novas ',cd)
    login('u_p1','Lane','#/criar');pg.wait_for_selector('.wcfg details',timeout=15000)
    pg.locator('.wcfg summary').click();pg.fill('#wcc',r['code'].lower());pg.click('#wcf button[type=submit]');pg.wait_for_selector('.wcfg .notice',timeout=8000)
    t=pg.locator('.wcfg .notice').text_content()
    ok('Mesa de Tingen' in t and '2' in t,T+' jogador cola o código e vê as regras da mesa (64)',t)
    dis=pg.evaluate("[...document.querySelectorAll('.opt[data-k=\"tier\"]')].map(b=>[b.dataset.v,b.disabled,b.getAttribute('aria-pressed')])")
    ok(all(d[1]==(d[0]!='Mid Sequence') for d in dis) and any(d[0]=='Mid Sequence' and d[2]=='true' for d in dis),T+' só o Nível do Mestre fica disponível e já marcado',dis)
    pg.click('#nx');pg.wait_for_selector('.pcards',timeout=8000);pg.wait_for_timeout(600)
    vis=pg.evaluate("[...document.querySelectorAll('.pcard[data-path]')].filter(b=>!b.hidden).map(b=>b.dataset.path)")
    ok(sorted(vis)==['Moon','Sun'],T+' no passo do Caminho, só os liberados aparecem',vis)
    ok(pg.evaluate("JSON.parse(localStorage.getItem('bm-wiz')).d.path") in ('Moon','Sun'),T+' o Caminho escolhido já é um dos liberados')
    pg.click('#pv');pg.wait_for_selector('#wcrm');pg.click('#wcrm');pg.wait_for_timeout(400)
    ok(pg.locator('.opt[data-k="tier"][disabled]').count()==0,T+' “Criar sem as regras da mesa” libera tudo de novo')
    c.close()
  m=b.new_page(viewport={'width':360,'height':800});m.on('pageerror',lambda e:errs.append(str(e)));m.goto(B+'robots.txt');m.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt')");m.goto(B+'index.html#/criar');m.wait_for_selector('.wcfg',timeout=15000);m.locator('.wcfg summary').click()
  ok(m.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  m.click('#wcf button[type=submit]') if m.locator('#wcc').input_value() else None
  m.fill('#wcc','ABC');m.click('#wcf button[type=submit]');m.wait_for_timeout(500)
  ok('Entre na conta' in m.locator('#wce').text_content(),'sem conta, pede para entrar')
  ok(not errs,'sem erros',errs[:2]);b.close()
