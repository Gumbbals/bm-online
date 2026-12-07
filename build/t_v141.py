"""bm-v112: Livro de Regras inteiro no compêndio, com selo do capítulo, link por seção, exemplos recolhidos e busca no capítulo (534, 505, 506, 32, 910)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    pg.goto(B+'index.html#/compendio/regras/6');pg.wait_for_selector('.rbc h2',timeout=20000)
    ok(pg.locator('.nptoc li').count()==12,T+' doze partes no sumário')
    h=pg.locator('.rbc h2').inner_text();ok(('MYSTICISM' in h) if lang=='en' else ('MISTICISMO' in h),T+' capítulo 6',h)
    ok(pg.locator('.rbin li').count()>=5,T+' “neste capítulo” lista as seções')
    ok(pg.locator('.rbch').first.inner_text().endswith(('Ch. 6','Cap. 6')),T+' cada seção tem o selo do capítulo',pg.locator('.rbch').first.inner_text())
    pg.locator('.rbin a').nth(1).click();pg.wait_for_timeout(1200)
    ok('/compendio/regras/6/s-' in pg.url,T+' link direto da seção',pg.url)
    ok(pg.locator('details.rbex').count()>=1 and not pg.locator('details.rbex').first.get_attribute('open'),T+' exemplos de mesa recolhidos')
    pg.fill('.rbq','convergence' if lang=='en' else 'convergência');pg.wait_for_timeout(500)
    ok(pg.locator('.rbn').inner_text()[:1].isdigit(),T+' busca dentro do capítulo',pg.locator('.rbn').inner_text())
    w=pg.evaluate("(()=>{const a=document.querySelector('.rbc'),p=document.createElement('span');p.style.cssText='display:block;width:75ch;position:absolute;visibility:hidden';a.append(p);const r=[a.getBoundingClientRect().width,p.getBoundingClientRect().width];p.remove();return r})()");ok(w[0]<=w[1]+1,T+' largura de leitura limitada (75ch)',w)
    pg.set_viewport_size({'width':360,'height':800});pg.wait_for_timeout(200);ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),T+' 360 px sem rolagem lateral')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# busca global acha seções do Livro de Regras
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt')")
  pg.goto(B+'index.html#/');pg.wait_for_timeout(1200);pg.keyboard.press('Control+k');pg.wait_for_timeout(400)
  pg.keyboard.type('Lei da Convergência');pg.wait_for_timeout(1500)
  t=pg.evaluate("document.body.innerText");ok('Livro de Regras' in t,'grupo Livro de Regras na busca')
  link=pg.locator('a[href^="#/compendio/regras/6/s-lei-da-convergencia"]')
  ok(link.count()>=1,'leva à seção certa do capítulo 6',link.count())
  if link.count():link.first.click();pg.wait_for_timeout(1500);ok(pg.evaluate("document.activeElement&&document.activeElement.id")=='s-lei-da-convergencia','abre a seção com foco')
  ok(not errs,'sem erros',errs[:2]);b.close()
# Volume III: capítulos de regras (criação, uso e contenção)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    pg.goto(B+'index.html#/compendio/vol3/4');pg.wait_for_selector('.rbc h2',timeout=20000)
    h=pg.locator('.rbc h2').inner_text();ok(('CREATING' in h) if lang=='en' else ('CRIAÇÃO' in h),f'[{lang}] capítulo 2 do Volume III (criação)',h)
    ok(pg.locator('.rbc .kick').text_content().startswith('Volume III'),f'[{lang}] selo do Volume III')
    ok(pg.locator('.nptoc li').count()==7,f'[{lang}] só os capítulos de regras (o catálogo fica na aba Artefatos)')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# itens 526, 527: criar Artefato Selado com as regras do Volume III
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-site-sheets',JSON.stringify({Lg:{name:'Audrey',path:'Visionary',seq:9,tier:'Low Sequence',sum:{},data:{name:'Audrey'},v:1,rev:0,created:Date.now(),updated:Date.now()}}))")
  pg.goto(B+'index.html#/compendio/gerador');pg.wait_for_selector('#gcr',timeout=15000);pg.click('#gcr summary')
  pg.select_option('#gcq','5');pg.wait_for_timeout(200)
  ok(pg.locator('#gr [aria-pressed="true"]').inner_text()=='2','Característica de Sequência 5: Grau 2')
  pg.select_option('#gorg','s');pg.select_option('#gsq','8');pg.wait_for_timeout(200)
  t=pg.locator('#gband').inner_text();ok('Armadilha' in t,'selador 3 Sequências atrás: Armadilha',t)
  ok(pg.locator('#art').inner_text().count('+')>=1,'Armadilha: dois Defeitos')
  pg.check('#gpar');pg.wait_for_timeout(200);ok('Suja' in pg.locator('#gband').inner_text(),'Paragon conta uma faixa mais limpa')
  pg.select_option('#gsq','2');pg.uncheck('#gpar');pg.wait_for_timeout(200);ok('Limpa' in pg.locator('#gband').inner_text(),'selador 3+ à frente: Limpa')
  pg.fill('#gnm','Relógio de Bolso');pg.fill('#geff','Para o tempo por um segundo');pg.click('#gadd');pg.wait_for_selector('#gpick');pg.select_option('#gpick','Lg');pg.wait_for_timeout(800)
  a=pg.evaluate("JSON.parse(localStorage.getItem('bm-site-sheets')).Lg.data.art")
  ok(a and a[-1]['n']=='Relógio de Bolso' and a[-1]['g']==2 and a[-1]['q']==5 and a[-1]['f'] and a[-1]['p'],'vai para o cartão de Artefatos da ficha com Grau, Defeito e Protocolo',a[-1:] if a else a)
  ok(not errs,'sem erros',errs[:2]);b.close()
# item 535: risco de usar um Artefato
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt')")
  pg.goto(B+'index.html#/compendio/artefatos');pg.wait_for_selector('.rkc',timeout=15000);pg.click('.rkc summary')
  t=pg.locator('#rko').inner_text();ok('dificuldade 8' in t and 'Estabilidade' in t and 'Transgressão' in t,'Sequência 9 com efeitos de 6–5: contaminação dif. 8, Estabilidade e Transgressão',t[:120])
  pg.select_option('#rkw','5');pg.wait_for_timeout(100);ok('sem teste' in pg.locator('#rko').inner_text(),'no próprio patamar: sem teste')
  pg.uncheck('#rkp');pg.wait_for_timeout(100);ok('Protocolo quebrado' in pg.locator('#rko').inner_text(),'Protocolo quebrado vale em qualquer patamar')
  pg.select_option('#rkw','9');pg.select_option('#rkt','3');pg.wait_for_timeout(100);ok('Perda de Controle imediata' in pg.locator('#rko').inner_text(),'efeitos de 1–0: Perda de Controle imediata na falha')
  ok(not errs,'sem erros',errs[:2]);b.close()
