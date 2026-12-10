"""bm-v160: pontos de criação de atributo com botões +/−; “extra” explicado (relato de Kajmil, fórum Errors & Suggestions)."""
import json
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
def open_sheet(b,st,lang='en'):
  c=b.new_context(viewport={'width':1280,'height':900})
  pg=c.new_page();pg.errs=[];pg.on('pageerror',lambda e:pg.errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-stour','1');localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({json.dumps(st)}))")
  pg.goto(B+'ficha.html');pg.wait_for_timeout(1500);return c,pg
def go(pg,sel):
  for tb in ('#build','#play','#mystic','#gear'):
    if pg.locator(sel).count():return True
    if pg.locator(f'.tabs a[href="{tb}"]').count():pg.click(f'.tabs a[href="{tb}"]');pg.wait_for_timeout(500)
  return pg.locator(sel).count()>0
S_=lambda pg:pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
errs=[]
with sync_playwright() as p:
  b=p.chromium.launch()
  c,pg=open_sheet(b,{'sv':2,'name':'Kaj','path':'Tyrant','tier':'Low Sequence'})
  found=go(pg,'[data-st="cr:Strength"][data-d="1"]')
  ok(found,'botão + de pontos de criação em cada atributo')
  if found:
    h=lambda:pg.locator('h3:has-text("Physical")').first.text_content()
    before=h();pg.click('[data-st="cr:Strength"][data-d="1"]');pg.wait_for_timeout(400)
    S=S_(pg);ok(S['attr']['Strength']==2,'o + sobe o ponto de criação',S['attr'].get('Strength'))
    ok('1/7' in h() and '0/7' in before,'o contador do grupo conta o ponto',(before,h()))
    for _ in range(6):pg.click('[data-st="cr:Strength"][data-d="1"]');pg.wait_for_timeout(150)
    ok(S_(pg)['attr']['Strength']==5,'para no máximo de criação (5)')
    pg.click('[data-st="ex:Strength"][data-d="1"]');pg.wait_for_timeout(300)
    ok('4/7' in h(),'o “extra” não entra no grupo',h())
  ok(pg.locator('text=does not count toward the groups').count()==1,'aviso sobre o “extra”')
  errs+=pg.errs;c.close()
  c,pg=open_sheet(b,{'sv':2,'name':'Kaj','path':'Tyrant','tier':'Low Sequence'},'pt')
  go(pg,'[data-st="cr:Strength"]');pg.wait_for_timeout(1500)
  ok(pg.locator('text=não conta nos grupos').count()==1,'[pt] aviso traduzido')
  errs+=pg.errs;c.close();b.close()
ok(not errs,'sem erros de página',errs[:3])
