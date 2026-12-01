"""Distribuição sugerida: em todos os 22 Caminhos gasta exatamente 7/5/3, 13/8/5 e os antecedentes, sem estourar tetos nem customização."""
import json
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
PATHS=['Fool','Door','Error','Visionary','Sun','Tyrant','Hanged Man','White Tower','Darkness','Death','Twilight Giant','Red Priest','Demoness','Hermit','Paragon','Black Emperor','Justiciar','Mother','Moon','Chained','Abyss','Wheel of Fortune']
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));bad=[]
  for path in PATHS:
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'T',tier:'Low Sequence',path:{json.dumps(path)}}}))")
    pg.goto(B+'ficha.html#build');pg.wait_for_timeout(900)
    pg.click('button[data-act="autobuild"]');pg.wait_for_timeout(250)
    info=pg.evaluate("""(()=>{const s=JSON.parse(localStorage.getItem('bm-sheet-v1'));const a=Object.values(s.attr).reduce((x,y)=>x+y,0)-9,ab=Object.values(s.abil).reduce((x,y)=>x+y,0),bg=Object.values(s.bg).reduce((x,y)=>x+y,0);
      const w=[...document.querySelectorAll('#vbuild .warn,#vbuild .bad, .warn')].map(e=>e.textContent).filter(t=>/overspent|above its ceiling|points? (left|unspent)/i.test(t));
      return {a,ab,bg,max:Math.max(...Object.values(s.attr)),amax:Math.max(...Object.values(s.abil)),w}})()""")
    if not(info['a']==15 and info['ab']==26 and info['bg']==7 and info['max']<=5 and info['amax']<=3 and not info['w']):bad.append((path,info))
  ok(not bad,'22 Caminhos: 15 pontos de atributo, 26 de habilidade, 7 de antecedente, sem aviso de estouro',bad[:3])
  # pergunta antes de substituir
  pg.click('button[data-act="autobuild"]');pg.wait_for_timeout(200);ok(pg.evaluate("document.getElementById('ov').classList.contains('on')"),'pede confirmação quando já há pontos')
  pg.keyboard.press('Escape')
  # PT
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.setItem('bm-sheet-lang','pt')");pg.goto(B+'ficha.html#build');pg.wait_for_timeout(4500)
  ok('Distribuição sugerida' in pg.text_content('button[data-act="autobuild"]'),'botão em PT')
  ok(not errs,'sem erros',errs[:2])
  b.close()
