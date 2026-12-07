"""bm-v129: resultado grande no centro com os dados recolhíveis (447) e símbolo do Caminho na rolagem de habilidade (449)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
def load(pg,lang):
  pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence',detT:3}))}",lang)
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('#rcv',timeout=15000);pg.wait_for_timeout(1200)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('en','pt'):
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));load(pg,lang);T=f'[{lang}]'
    pg.click('[data-act="roll"]');pg.wait_for_timeout(300)
    first=pg.evaluate("document.querySelector('#out').firstElementChild.className")
    ok('rbig' in first,T+' o resultado vem primeiro, grande (447)',first)
    ok(pg.evaluate("getComputedStyle(document.querySelector('#out .rbig')).textAlign")=='center',T+' resultado centralizado')
    ok(pg.locator('#out details.rdet[open] .dice .d').count()>0,T+' dados num bloco recolhível, aberto por padrão')
    sm=pg.locator('#out .rdet summary').text_content().strip()
    ok(sm==('Dice and details' if lang=='en' else 'Dados e detalhes'),T+' resumo traduzido',sm)
    ok(pg.locator('#out .rsym').count()==0,T+' rolagem comum não leva símbolo')
    pg.locator('#out .rdet summary').click();pg.click('[data-act="roll"]');pg.wait_for_timeout(300)
    ok(pg.locator('#out details.rdet').count()==1 and pg.locator('#out details.rdet[open]').count()==0,T+' fechado fica fechado na próxima rolagem')
    pg.locator('#out .rdet summary').click();pg.wait_for_timeout(100)
    pg.select_option('#rsq','8');pg.locator('[data-act="seqroll"]').last.click();pg.wait_for_timeout(800)
    ok(pg.locator('#out .rbig .rsym svg').count()==1,T+' rolagem de Sequência leva o símbolo do Caminho (449)')
    pg.close()
  m=b.new_page(viewport={'width':360,'height':800});m.on('pageerror',lambda e:errs.append(str(e)));load(m,'pt');m.click('[data-act="roll"]');m.wait_for_timeout(300)
  ok(m.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  ok(not errs,'sem erros',errs[:2]);b.close()
