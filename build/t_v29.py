"""bm-v29: nota da sessão e contador de rodadas na aba Jogo."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['en','pt']:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate("s=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',s);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Ana',tier:'Low Sequence',path:'Fool'}))}",lang)
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('#snote',timeout=15000)
    st=lambda:pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    pg.fill('#snote','Dunn owes us a favor');pg.wait_for_timeout(600);ok(st().get('snote')=='Dunn owes us a favor',f'[{lang}] nota da sessão guardada')
    pg.locator('[data-st="rnd"][data-d="1"]').click();pg.locator('[data-st="rnd"][data-d="1"]').click();pg.wait_for_timeout(300);ok(st().get('rnd')==2,f'[{lang}] contador de rodadas',st().get('rnd'))
    pg.locator('[data-act="rndz"]').click();pg.wait_for_timeout(300);ok(st().get('rnd')==0,f'[{lang}] novo combate zera')
    pg.locator('[data-act="interlude"]').first.click();pg.wait_for_selector('#i_nt',timeout=8000)
    ok(pg.locator('#i_nt').input_value()=='Dunn owes us a favor',f'[{lang}] Interlúdio traz a nota')
    pg.locator('[data-act="doint"]').click();pg.wait_for_timeout(600);x=st()
    ok(not x.get('snote') and 'Dunn owes us a favor' in (x.get('jr') or [{}])[0].get('x',''),f'[{lang}] Interlúdio passa a nota ao Diário e limpa')
    if lang=='pt':ok('nota da sessão' in pg.locator('body').text_content().lower() or 'nota da sessão' in pg.locator('body').inner_text().lower(),'[pt] textos traduzidos')
    pg.close()
  ok(not errs,'sem erros de página',errs[:2]);b.close()
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page()
  pg.goto(B+'robots.txt');pg.evaluate("""()=>{localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');const all={};[['Zeca',9,1],['Ana',5,2],['Bruno',7,3],['Ícaro',8,4]].forEach(([n,q,u])=>all['Ls'+u]={name:n,path:'Sun',seq:q,seqName:'',tier:'Low Sequence',sum:{},data:{name:n,path:'Sun',tier:'Low Sequence'},v:1,rev:0,created:1,updated:u});localStorage.setItem('bm-site-sheets',JSON.stringify(all))}""")
  pg.goto(B+'index.html#/fichas');pg.wait_for_selector('#lsort',timeout=15000)
  names=lambda:[x.strip() for x in pg.locator('#list > .panel h3').all_inner_texts()]
  ok(names()[0]=='Ícaro','ordem padrão: editadas por último',names())
  pg.select_option('#lsort','name');pg.wait_for_selector('#lsort',timeout=8000);pg.wait_for_timeout(800);ok(names()==['Ana','Bruno','Ícaro','Zeca'],'ordenar por nome (com acento)',names())
  pg.select_option('#lsort','seq');pg.wait_for_timeout(800);ok(names()[0]=='Ana' and names()[-1]=='Zeca','ordenar por Sequência',names())
  pg.reload();pg.wait_for_selector('#lsort',timeout=15000);ok(pg.locator('#lsort').input_value()=='seq','ordem lembrada')
  b.close()
