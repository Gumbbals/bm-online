"""bm-v99: condições no cabeçalho, botões grandes, papel A4/Carta, cor da ficha e CLS abaixo de 0,1."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,cd,lb in [('en','Prone','Large buttons'),('pt','Caído','Botões grandes')]:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'Low Sequence',cnd:{{Prone:true}},exh:1}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('#vit .vn',state='attached',timeout=15000);pg.wait_for_timeout(400)
    t=pg.locator('#vit').text_content();ok(cd in t and pg.locator('#vit .cdtag').count()==2,f'[{lang}] condições no cabeçalho',t)
    ok(lb in pg.locator('#bigbb').inner_text(),f'[{lang}] botão de botões grandes')
    h0=pg.locator('[data-act="roll"]').first.bounding_box()['height'];pg.locator('#bigbb').click();pg.wait_for_timeout(200)
    h1=pg.locator('[data-act="roll"]').first.bounding_box()['height'];ok(h1>=47 and h1>h0,f'[{lang}] botões crescem',f'{h0}->{h1}')
    pg.reload();pg.wait_for_selector('#vit .vn',state='attached',timeout=15000);pg.wait_for_timeout(300)
    ok(pg.evaluate("document.documentElement.classList.contains('bigb')") and pg.locator('#bigbb').get_attribute('aria-pressed')=='true',f'[{lang}] preferência guardada')
    pg.locator('#bigbb').click()
    pg.goto(B+'ficha.html#print');pg.wait_for_selector('#pps',timeout=15000);pg.select_option('#pps','letter');pg.wait_for_timeout(200)
    ok('letter' in pg.evaluate("document.getElementById('pgsz').textContent"),f'[{lang}] papel Carta')
    pg.reload();pg.wait_for_selector('#pps',timeout=15000);ok(pg.locator('#pps').input_value()=='letter' and 'letter' in pg.evaluate("document.getElementById('pgsz').textContent"),f'[{lang}] papel guardado')
    pg.select_option('#pps','a4')
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('#c6',timeout=15000);pg.evaluate("const e=document.getElementById('c6');e.value='#3366cc';e.dispatchEvent(new Event('change',{bubbles:true}))");pg.wait_for_timeout(300)
    ok(pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--tint').trim()")=='#3366cc',f'[{lang}] cor da ficha aplicada')
    pg.locator('[data-act="tintoff"]').click();pg.wait_for_timeout(200)
    ok(pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--tint').trim()")=='',f'[{lang}] cor padrão de volta')
    pg.close()
  # CLS (item 876): mudança de layout abaixo de 0,1 nas páginas principais
  JS="window.__cls=0;new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)window.__cls+=e.value}).observe({type:'layout-shift',buffered:true})"
  for vp in [(390,844),(1280,900)]:
    worst=0
    for route in ['#/','#/compendio/caminhos/Fool','#/fichas','#/faq']:
      pg=b.new_page(viewport={'width':vp[0],'height':vp[1]});pg.add_init_script(JS)
      pg.goto(B+'robots.txt');pg.evaluate("localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
      pg.goto(B+'index.html'+route);pg.wait_for_timeout(2000);worst=max(worst,pg.evaluate('window.__cls'));pg.close()
    ok(worst<0.1,f'CLS abaixo de 0,1 em {vp[0]} px',round(worst,3))
  ok(not errs,'sem erros',errs[:2]);b.close()
