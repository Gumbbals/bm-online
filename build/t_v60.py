"""bm-v60: trilha de navegação no compêndio."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,exp in [('pt',['Compêndio','Caminhos','Caminho do Tolo','Sequência 7']),('en',['Compendium','Pathways','Fool Pathway','Sequence 7'])]:
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html#/compendio/caminhos/Fool/7');pg.wait_for_selector('#crumb li:nth-child(4)',timeout=20000)
    items=[x.strip() for x in pg.locator('#crumb li').all_inner_texts()]
    ok(items==exp,f'[{lang}] trilha Compêndio › Caminhos › Caminho › Sequência',items)
    ok(pg.locator('#crumb [aria-current="page"]').count()==1,f'[{lang}] página atual marcada')
    pg.click('#sq [data-s="5"]');pg.wait_for_timeout(500)
    ok(pg.locator('#crumb li').last.inner_text().strip().endswith('5'),f'[{lang}] trilha acompanha a Sequência')
    pg.locator('#crumb a').nth(1).click();pg.wait_for_timeout(800);ok(pg.evaluate("location.hash")=='#/compendio/caminhos',f'[{lang}] link da trilha funciona',pg.evaluate("location.hash"))
    pg.goto(B+'index.html#/compendio/tabelas');pg.wait_for_selector('#crumb li',timeout=20000);ok(pg.locator('#crumb li').count()==2,f'[{lang}] trilha nas outras abas')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
