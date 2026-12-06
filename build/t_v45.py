"""bm-v45: relação das pessoas e organizações no Diário."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['en','pt']:
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate("s=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',s);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Ana',tier:'Low Sequence',path:'Fool',npc:[{n:'Dunn',x:'Captain'}]}))}",lang)
    pg.goto(B+'ficha.html#journal');pg.wait_for_selector('select[data-iv="npc:0:r"]',timeout=15000)
    st=lambda:pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    pg.select_option('select[data-iv="npc:0:r"]','ally');pg.wait_for_timeout(400);ok(st()['npc'][0].get('r')=='ally',f'[{lang}] relação da pessoa guardada')
    pg.locator('[data-act="addorg"]').click();pg.wait_for_timeout(300);pg.fill('input[data-iv="org:0:n"]','Nighthawks');pg.fill('input[data-iv="org:0:c"]','Civilian clerk');pg.select_option('select[data-iv="org:0:s"]','contact');pg.wait_for_timeout(400)
    o=st().get('org') or [];ok(o and o[0]['n']=='Nighthawks' and o[0]['s']=='contact',f'[{lang}] organização com cargo e relação',o)
    if lang=='pt':ok('organizações' in pg.locator('main').text_content().lower(),'[pt] traduzido')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
