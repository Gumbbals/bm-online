"""bm-v144 e bm-v145: tutorial interativo de um teste (951) e tour opcional da ficha (848)."""
from playwright.sync_api import sync_playwright
import re
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html#/treino');pg.wait_for_selector('#rtut #tugo',timeout=15000)
    pg.select_option('#tua','4');pg.select_option('#tub','3')
    ok(('7 dados' if lang=='pt' else '7 dice') in pg.locator('#tup').text_content(),T+' a parada soma Atributo e Habilidade (951)')
    pg.select_option('#tud','7')
    for _ in range(25):
      pg.click('#tugo');dice=[int(x) for x in pg.locator('.tud b').all_text_contents()]
      s=sum((2 if x==10 else 1) for x in dice if x>=7)-sum(1 for x in dice if x==1)
      res=pg.locator('.tures').text_content()
      if s<=0 and 1 in dice:exp=('Falha Catastrófica' if lang=='pt' else 'Catastrophic Failure')
      elif s<=0:exp=('falha' if lang=='pt' else 'failure')
      else:exp=str(s)
      if exp not in res:break
    ok(len(dice)==7 and exp in res,T+' a leitura confere com as contas da ficha (10 vale dois, 1 anula)',(dice,res))
    ok(pg.locator('.quiz>li').count()>=8,T+' as perguntas do treino continuam abaixo')
    pg.locator('.quiz button.qo').first.click();pg.wait_for_timeout(200)
    ok(pg.locator('#rtut .tud').count()==7,T+' responder o treino não apaga o tutorial')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 848: tour opcional da ficha, 5 passos, sem abrir sozinho
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('en','pt'):
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence'}))}",lang)
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('#stinv',timeout=15000)
    ok(pg.locator('#stpop').count()==0,T+' na primeira abertura, só um convite; o tour não abre sozinho (848)')
    pg.click('#stinv [data-stour="0"]');pg.wait_for_selector('#stpop')
    n=0
    while pg.locator('#stpop').count() and n<8:
      n+=1;pg.locator('#stpop button.pri').click();pg.wait_for_timeout(150)
    ok(n==5,T+' cinco passos até o fim',n)
    ok(pg.locator('#stinv').count()==0 and pg.locator('.sthi').count()==0,T+' ao terminar, o convite some e nada fica destacado')
    pg.reload();pg.wait_for_timeout(1200)
    ok(pg.locator('#stinv').count()==0,T+' não volta a convidar')
    pg.close()
  q=b.new_page();q.on('pageerror',lambda e:errs.append(str(e)));q.goto(B+'robots.txt');q.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-lang','pt');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence'}))")
  q.goto(B+'ficha.html#build');q.wait_for_selector('#stinv',timeout=15000)
  ok('Fazer o tour de 5 passos' in q.locator('#stinv').text_content() and q.locator('#stinv').is_visible(),'[pt] convite traduzido e visível na barra')
  q.click('#stinv [data-stour="-1"]');q.wait_for_timeout(200);q.reload();q.wait_for_timeout(1200)
  ok(q.locator('#stinv').count()==0,'“Agora não” também não volta a perguntar')
  ok(not errs,'sem erros',errs[:2]);b.close()
