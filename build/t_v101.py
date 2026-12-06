"""bm-v101: munição da arma de fogo contada no Combate, desligada por padrão."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,lab,out in [('en','Count ammunition','Out of ammunition'),('pt','Contar munição','Sem munição')]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence',inv:[{{n:'Revolver',q:1,s:1,w:10}}],_wi:0}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="attack"]',timeout=15000);pg.wait_for_timeout(300)
    ok(pg.locator('.ammo').count()==0 and lab in pg.locator('[data-ck="_ammo"]').locator('xpath=..').inner_text(),f'[{lang}] desligado por padrão, com a opção visível')
    st=lambda:pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).inv[0].am")
    pg.locator('[data-act="attack"]').click();pg.wait_for_timeout(200);ok(st() is None,f'[{lang}] sem contar quando desligado')
    pg.check('[data-ck="_ammo"]');pg.wait_for_timeout(200);ok(pg.locator('.ammo b').inner_text()=='6',f'[{lang}] começa cheio (6)')
    pg.locator('[data-act="attack"]').click();pg.wait_for_timeout(200);ok(pg.locator('.ammo b').inner_text()=='5' and st()==5,f'[{lang}] ataque gasta 1')
    pg.fill('[data-iv="inv:0:amx"]','2');pg.locator('[data-iv="inv:0:amx"]').dispatch_event('change');pg.wait_for_timeout(200)
    ok(pg.locator('.ammo b').inner_text()=='2',f'[{lang}] capacidade limita o contador',pg.locator('.ammo b').inner_text())
    pg.locator('[data-act="amdn"]').click();pg.locator('[data-act="amdn"]').click();pg.wait_for_timeout(200)
    pg.locator('[data-act="attack"]').click();pg.wait_for_timeout(200);ok(out in pg.locator('#aout').inner_text(),f'[{lang}] sem munição não ataca')
    pg.locator('[data-act="amre"]').click();pg.wait_for_timeout(200);ok(pg.locator('.ammo b').inner_text()=='2',f'[{lang}] recarregar enche')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# ficha recém-criada: atalhos para compartilhar e para entrar numa campanha (item 120)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,gm in [('pt','Enviar ao Mestre'),('en','Send to the GM')]:
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.evaluate("(()=>{const all={};all['Lnew']={name:'Nova',path:'Moon',seq:9,seqName:'',tier:'Low Sequence',sum:{},data:{sv:2,name:'Nova',path:'Moon',tier:'Low Sequence',attr:{},abil:{},bg:{}},v:1,rev:0,created:Date.now(),updated:Date.now()};localStorage.setItem('bm-site-sheets',JSON.stringify(all));sessionStorage.setItem('bm-new','Lnew');return 1})()")
    pg.goto(B+'index.html#/ficha/Lnew');pg.wait_for_selector('.newtip',timeout=15000)
    a=pg.locator('.newtip a[href="#/campanhas"]');ok(a.count()==1 and gm in (a.text_content() or ''),f'[{lang}] atalho para o Mestre na dica da ficha nova',(a.count(),pg.locator('.newtip').count()))
    ok(pg.locator('#ntsh').count()==pg.locator('#pub').count(),f'[{lang}] Compartilhar só quando a ficha pode ser compartilhada')
    pg.close()
  ok(not errs,'sem erros (dica)',errs[:2]);b.close()
