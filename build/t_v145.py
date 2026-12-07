"""bm-v127: Desfazer no passo de Atributos (83), data da última revisão do Caminho (497), números com o separador do idioma (778), página temática sem conexão (889) e o service worker sem guardar /__/ (890)."""
from playwright.sync_api import sync_playwright
import re
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
import os
sw=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www','sw.js'),encoding='utf8').read()
ok("startsWith('/__/')" in sw and 'u.origin!==location.origin' in sw,'o service worker não guarda /__/ nem outra origem (890)')
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-wiz',JSON.stringify({{step:4,d:{{tier:'Low Sequence',path:'Fool',buy:0,det:1,detT:1}}}}))")
    pg.goto(B+'index.html#/criar');pg.wait_for_selector('#wundo',timeout=15000);pg.wait_for_timeout(2500)
    ok(pg.locator('#wundo').text_content().strip().endswith('Desfazer' if lang=='pt' else 'Undo'),T+' passo dos Atributos tem Desfazer (83)')
    pg.click('#wundo');pg.wait_for_timeout(400)
    ok(('Nada para desfazer' if lang=='pt' else 'Nothing to undo') in pg.locator('#toast').text_content(),T+' sem mudanças, avisa que não há o que desfazer e não volta a ficha em branco')
    fr=pg.frame_locator('iframe.frame')
    before=pg.evaluate("JSON.parse(localStorage.getItem('bm-wiz')).d.attr")
    fr.locator('[data-dot="attr:Strength"][data-v="3"]').click();pg.wait_for_timeout(1600)
    mid=pg.evaluate("JSON.parse(localStorage.getItem('bm-wiz')).d.attr")
    ok(mid and mid!=before,T+' marcar um atributo muda a ficha',str(mid)[:80])
    pg.click('#wundo');pg.wait_for_timeout(1600)
    after=pg.evaluate("JSON.parse(localStorage.getItem('bm-wiz')).d.attr")
    ok(after==before,T+' Desfazer volta o atributo',str(after)[:80])
    pg.goto(B+'index.html#/compendio/caminhos/Fool');pg.wait_for_selector('.crev',timeout=15000)
    t=pg.locator('.crev').text_content()
    ok(re.search(r'(Última revisão desta página|Page last revised): \d',t) and '2026' in t,T+' página do Caminho mostra a data da última revisão (497)',t)
    pg.goto(B+'index.html#/');pg.wait_for_timeout(1500)
    v=pg.locator('.statsbar b').all_text_contents()
    big=[x for x in v if len(re.sub(r'\D','',x))>=4]
    ok(not big or all(('.' in x) if lang=='pt' else (',' in x) for x in big),T+' números de 4 dígitos com o separador do idioma (778)',str(v))
    pg.close()
  for lang in ('pt','en'):
    c=b.new_context(service_workers='block');o=c.new_page();o.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    o.goto(B+'robots.txt');o.evaluate(f"localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    o.goto(B+'index.html#/');o.wait_for_timeout(1500)
    c.route('**/js/rec.js',lambda r:r.abort());c.set_offline(True)
    o.evaluate("location.hash='#/recrutamento'");o.wait_for_timeout(1500)
    ok(o.locator('.offpg').count()==1 and ('Sem conexão' if lang=='pt' else 'You are offline') in o.locator('.offpg h1').text_content(),T+' sem conexão e sem cópia: página temática (889)')
    c.unroute('**/js/rec.js');c.set_offline(False);o.wait_for_timeout(2500)
    ok(o.locator('.offpg').count()==0,T+' ao reconectar, a página volta sozinha')
    c.close()
  m=b.new_page(viewport={'width':360,'height':800});m.on('pageerror',lambda e:errs.append(str(e)))
  m.goto(B+'index.html#/compendio/caminhos/Fool');m.wait_for_selector('.crev',timeout=15000)
  ok(m.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  ok(not [e for e in errs if 'Failed to fetch' not in e and 'dynamically imported' not in e],'sem erros',errs[:2]);b.close()
