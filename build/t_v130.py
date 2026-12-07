"""bm-v95: ficha em branco para imprimir (194) e relatório de qualidade das habilidades (585, 586)."""
from playwright.sync_api import sync_playwright
import subprocess,os,sys
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
H=os.path.dirname(os.path.abspath(__file__))
r=subprocess.run([sys.executable,os.path.join(H,'qa_abilities.py')],capture_output=True,text=True)
ok(r.returncode==0 and 'habilidades' in r.stdout and 'fora da régua: 0' in r.stdout,'relatório de qualidade roda e não há dificuldade fora da régua 4/6/8/10',r.stdout.strip()[:100])
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('en','pt'):
    pg=b.new_page(viewport={'width':1100,'height':1400});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Klein Moretti',path:'Fool',tier:'Mid Sequence',abil:{Dodge:3}}))}",lang)
    pg.goto(B+'ficha.html#print');pg.wait_for_selector('[data-ck="_pblank"]');pg.wait_for_timeout(1200);pg.check('[data-ck="_pblank"]');pg.wait_for_timeout(600)
    t=pg.locator('#vprint').inner_text()
    ok('Klein' not in t and pg.locator('.pblank .pbo').count()>=9+30+8,f'[{lang}] ficha em branco sem os dados do personagem, com bolinhas para preencher')
    pg.emulate_media(media='print');pg.wait_for_timeout(200)
    ok(not pg.locator('.pblank [data-act="print"]').is_visible(),f'[{lang}] os controles não saem na impressão')
    pg.emulate_media(media='screen');pg.click('.pblank [data-ck="_pblank"]');pg.wait_for_timeout(500)
    ok('Klein' in pg.locator('#vprint').inner_text(),f'[{lang}] desmarcar volta à ficha do personagem')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
