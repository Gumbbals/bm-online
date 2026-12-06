"""bm-v98: fórmula da parada no rolador, teste oposto, teste estendido e reação gasta na rodada."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
W={'en':('= ','di','Opposed:','Extended roll:','Reaction used this round'),'pt':('= ','dado','Teste oposto:','Teste estendido:','Reação gasta nesta rodada')}
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['en','pt']:
    w=W[lang]
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence'}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="roll"]',timeout=15000);pg.wait_for_timeout(300)
    pg.locator('[data-act="roll"]').first.click();pg.wait_for_timeout(300)
    f=pg.locator('#out .fml').inner_text() if pg.locator('#out .fml').count() else ''
    ok(w[0] in f and w[1] in f,f'[{lang}] fórmula da parada',f)
    pg.select_option('#ro','2');pg.wait_for_timeout(300);pg.locator('[data-act="roll"]').first.click();pg.wait_for_timeout(300)
    ok(w[2] in pg.locator('#out').inner_text(),f'[{lang}] resultado oposto')
    pg.check('[data-ck="_xon"]');pg.wait_for_timeout(300);pg.select_option('#ro','');pg.wait_for_timeout(300)
    for _ in range(3):pg.locator('[data-act="roll"]').first.click();pg.wait_for_timeout(150)
    t=pg.locator('#out').inner_text();a=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))._xa")
    ok(w[3] in t and isinstance(a,int),f'[{lang}] teste estendido acumula',a)
    ok(pg.locator('#xacc').inner_text().startswith(str(a)+'/'),f'[{lang}] contador visível atualiza',pg.locator('#xacc').inner_text())
    pg.locator('[data-act="xreset"]').click();pg.wait_for_timeout(200);ok(pg.locator('#xacc').inner_text().startswith('0/'),f'[{lang}] recomeçar zera')
    ok(pg.locator('.rxrow').count()==1 and w[4] in pg.locator('.rxrow').inner_text(),f'[{lang}] marcador de reação')
    pg.check('[data-ck="_rx"]');pg.wait_for_timeout(200);pg.locator('[data-act="newround"]').click();pg.wait_for_timeout(200)
    ok(not pg.locator('[data-ck="_rx"]').is_checked(),f'[{lang}] nova rodada limpa a reação')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# aviso de armazenamento: ficha grande e falha ao salvar
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,w1,w2 in [('en','is large','could not be saved'),('pt','está grande','não pôde ser salva')]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence'}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="roll"]',timeout=15000);pg.wait_for_timeout(300)
    pg.locator('[data-act="roll"]').first.click();pg.wait_for_timeout(200)
    ok(pg.locator('#szw').is_hidden(),f'[{lang}] sem aviso numa ficha normal')
    pg.evaluate("const LANG=localStorage.getItem('bm-sheet-lang');const o=JSON.parse(localStorage.getItem('bm-sheet-v1'));o.notes='x'.repeat(1100000);localStorage.clear();localStorage.setItem('bm-sheet-lang',LANG);localStorage.setItem('bm-sheet-v1',JSON.stringify(o))")
    pg.reload();pg.wait_for_selector('[data-act="roll"]',timeout=15000);pg.wait_for_timeout(300);pg.locator('[data-act="roll"]').first.click();pg.wait_for_timeout(300)
    ok(w1 in pg.locator('#szw').inner_text(),f'[{lang}] aviso de ficha grande',pg.locator('#szw').inner_text()[:80])
    pg.evaluate("(()=>{Storage.prototype.setItem=function(){throw new Error('QuotaExceededError')};return 1})()");pg.locator('[data-act="roll"]').first.click();pg.wait_for_timeout(300)
    ok(w2 in pg.locator('#szw').inner_text(),f'[{lang}] aviso quando o navegador recusa',pg.locator('#szw').inner_text()[:80])
    pg.close()
  ok(not errs,'sem erros (armazenamento)',errs[:2]);b.close()
