"""bm-v24: perguntas frequentes, exportar/importar todas as fichas, filtro da lista, ficha (Grande Antigo revisado e sandbox,
aba lembrada, alerta de Integridade, campos numéricos) e dados com crypto na ficha."""
from playwright.sync_api import sync_playwright
import json
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
def until(pg,js,ms):
  for _ in range(ms//250):
    if pg.evaluate(js):return True
    pg.wait_for_timeout(250)
  return False
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    c=b.new_context(viewport={'width':1200,'height':900},accept_downloads=True);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    # perguntas frequentes, com link direto para uma pergunta
    pg.goto(B+'index.html#/faq/spend');pg.wait_for_selector('.faq details',timeout=15000)
    n=pg.locator('.faq details').count();ok(5<=n<=12,f'[{lang}] FAQ com até 12 perguntas',n)
    ok(pg.locator('#q-spend').get_attribute('open') is not None,f'[{lang}] link direto abre a pergunta')
    # sete fichas locais: filtro, exportar todas e importar o arquivo de volta como novas
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1500)
    for i in range(7):
      pg.evaluate("""n=>{const k='bm-site-sheets';const all=JSON.parse(localStorage.getItem(k)||'{}');all['Lt'+n]={name:'Teste '+n,path:n%2?'Sun':'Moon',seq:9,seqName:'',tier:'Low Sequence',sum:{},data:{name:'Teste '+n,path:n%2?'Sun':'Moon',tier:'Low Sequence',attr:{Strength:2}},v:1,rev:0,created:Date.now(),updated:Date.now()+n};localStorage.setItem(k,JSON.stringify(all))}""",i)
    pg.reload();pg.wait_for_selector('#lq',timeout=15000)
    pg.fill('#lq','teste 3');pg.wait_for_timeout(200);vis=pg.locator('#list > .panel:visible').count();ok(vis==1,f'[{lang}] filtro da lista',vis)
    with pg.expect_download() as d:pg.click('#expall')
    data=json.load(open(d.value.path()));ok(data.get('bm')=='fichas' and len(data['sheets'])==7,f'[{lang}] exportar todas (7)',len(data.get('sheets',[])))
    pg.click('#imp');pg.fill('#impt',json.dumps(data));pg.click('#impgo');pg.wait_for_timeout(1500)
    tot=pg.evaluate("Object.values(JSON.parse(localStorage.getItem('bm-site-sheets'))).filter(o=>!o.trashed).length");ok(tot==14,f'[{lang}] importar o arquivo cria fichas novas sem substituir',tot)
    c.close()
  # ficha: Grande Antigo com o ritual revisado e o sandbox; aba lembrada; alerta de Integridade; campos numéricos
  pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  base=dict(sv=2,name='Caio',tier='Beyond the Sequences',path='Death',uniq=True,gooF=True,anch=9,dmg=['L']*12+[0]*8)
  def load(extra):
    pg.goto(B+'robots.txt');pg.evaluate("s=>{localStorage.clear();localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-sheet-v1',JSON.stringify(s))}",dict(base,**extra))
    pg.goto(B+'ficha.html#play');pg.wait_for_timeout(2500)
  st=lambda:pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
  load({})
  ok(pg.locator('text=Sefirotic Accommodation Ritual').count()>=1,'ficha: card do ritual de Acomodação')
  ok('/50' in pg.locator('text=Sefirotic Accommodation Ritual').first.inner_text(),'regra atual do livro por padrão (50 sucessos)')
  pg.check('input[data-ck="gooRev"]');pg.wait_for_timeout(400)
  ok('/30' in pg.locator('text=Sefirotic Accommodation Ritual').first.inner_text(),'ritual revisado: meta de 30')
  # grupo completo, 10 sucessos acumulados, 5 Âncoras; dados forçados: um 1 e o resto 2 (Falha Catastrófica)
  load({'gooRev':True,'gooR':10,'anch':5,'goog':{'Death':True,'Darkness':True,'Twilight Giant':True}})
  pg.evaluate("(()=>{window.crypto.getRandomValues=a=>{for(let i=0;i<a.length;i++)a[i]=i===0?0:1;return a};return 1})()")
  pg.click('button[data-act="goorit"]');pg.wait_for_timeout(600);x=st()
  ok(x.get('gooR')==5 and x.get('anch')==4 and x.get('rung')==1,'Falha Catastrófica no ritual revisado: metade do progresso, perde Âncora, desce 1 degrau',{k:x.get(k) for k in ('gooR','anch','rung')})
  ok(pg.locator('button[data-act="goobeat"]').count()==1,'grande momento da história libera outro teste')
  pg.click('button[data-act="goobeat"]');pg.wait_for_timeout(400);ok(not pg.locator('button[data-act="goorit"]').is_disabled(),'depois do grande momento, o teste volta a ficar disponível')
  pg.locator('details:has(button[data-act="goosand"]) summary').click();pg.click('button[data-act="goosand"]');pg.wait_for_timeout(600);x=st()
  ok(x.get('goo') is True and 'sandbox' in (x.get('log') or [''])[0],'sandbox pula o ritual e fica marcado no registro')
  ok(pg.locator('h2.intlow').count()==1 and pg.locator('.lowtag').count()==1,'Integridade na metade ou menos com alerta em texto')
  ok(pg.evaluate("[...document.querySelectorAll('input[type=number]')].every(i=>i.inputMode==='numeric')"),'campos numéricos com teclado numérico')
  # aba lembrada: sem # na URL, volta à última aba
  pg.goto(B+'ficha.html#gear');pg.wait_for_timeout(1500);pg.goto(B+'ficha.html');pg.wait_for_timeout(2000)
  ok(pg.evaluate("location.hash")=='#gear','ficha reabre na última aba usada')
  pg.evaluate("localStorage.removeItem('bm-tab')");pg.goto(B+'ficha.html');pg.wait_for_timeout(2000)
  ok(pg.evaluate("location.hash") in ('#play','#build'),'sem aba guardada, abre Jogo (pronta) ou Construção (incompleta)',pg.evaluate("location.hash"))
  # a ficha sorteia com crypto
  pg.evaluate("(()=>{window.__c=0;const g=crypto.getRandomValues.bind(crypto);crypto.getRandomValues=a=>{window.__c++;return g(a)};return 1})()")
  pg.goto(B+'ficha.html#play');pg.wait_for_timeout(1500);pg.evaluate("(()=>{window.__c=0;const g=crypto.getRandomValues.bind(crypto);crypto.getRandomValues=a=>{window.__c++;return g(a)};return 1})()")
  pg.locator('[data-act="roll"]').first.click();pg.wait_for_timeout(400);ok(pg.evaluate("window.__c")>=1,'ficha sorteia com crypto.getRandomValues')
  ok(not errs,'sem erros de página',errs[:2]);b.close()
