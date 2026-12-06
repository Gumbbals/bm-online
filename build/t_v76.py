"""bm-v76: gerador de nomes de NPC por região."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    c=b.new_context();c.add_init_script("Object.defineProperty(navigator,'clipboard',{value:{writeText:t=>{window.__clip=t;return Promise.resolve()}}})")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html#/compendio/gerador');pg.wait_for_selector('#nml [data-nm]',timeout=20000)
    n=pg.locator('#nml [data-nm]').count();ok(n==6,f'[{lang}] seis nomes sorteados',n)
    src=pg.evaluate("import('/js/names.js').then(m=>m.NM)")
    pg.select_option('#nmr','intis');pg.select_option('#nmg','f');pg.wait_for_timeout(200)
    names=pg.locator('#nml [data-nm]').all_inner_texts()
    fem=set(src['intis']['f'].split());sur=set(src['intis']['s'].split())
    ok(all(x.split(' ')[0] in fem and x.split(' ')[1] in sur for x in names),f'[{lang}] Intis feminino usa as listas certas',names[:3])
    pg.locator('#nml [data-nm]').first.click();pg.wait_for_timeout(300);ok(pg.evaluate("window.__clip")==names[0],f'[{lang}] clique copia o nome')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# criação guiada: sugerir nome
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs2=[];pg.on('pageerror',lambda e:errs2.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-wiz',JSON.stringify({step:0,d:{tier:'Low Sequence',path:'Fool',buy:0,det:1,detT:1}}))")
  pg.goto(B+'index.html#/criar');pg.wait_for_selector('[data-sugn]',timeout=20000);pg.click('[data-sugn]')
  for _ in range(40):
    if pg.evaluate("(JSON.parse(localStorage.getItem('bm-wiz')).d.name||'').includes(' ')"):break
    pg.wait_for_timeout(250)
  v=pg.input_value('input[data-tx="name"]');w=pg.evaluate("JSON.parse(localStorage.getItem('bm-wiz')).d.name")
  ok(len(v.split(' '))==2 and w==v,'criação: sugere nome e guarda no rascunho',(v,w))
  ok(not errs2,'sem erros na criação',errs2[:2]);b.close()
