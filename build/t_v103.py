"""bm-v103: Novidades no formato certo, faixa da ficha no celular e traduções que faltavam."""
from playwright.sync_api import sync_playwright
import re
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    pg=b.new_page(viewport={'width':360,'height':780});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-prof',JSON.stringify({{news:'2026-12-10T18:00'}}))")
    pg.goto(B+'index.html#/novidades');pg.wait_for_selector('.nw li',timeout=15000)
    lis=pg.evaluate("[...document.querySelectorAll('.nw li')].map(l=>l.textContent.trim())")
    ok(lis and min(len(x) for x in lis)>12,f'[{lang}] nenhum item de Novidades vira letra solta',min(lis,key=len)[:20])
    ok(pg.evaluate("JSON.parse(localStorage.getItem('bm-prof')).news")<'2026-12-10T18:00',f'[{lang}] data vista adiantada volta para a real')
    pg.close()
  # faixa fixa da ficha no celular
  for lang,op in [('pt','Opções'),('en','Options')]:
    pg=b.new_page(viewport={'width':360,'height':780});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'High Sequence',cnd:{{Prone:true}},exh:2}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_selector('#stmore',timeout=15000);pg.wait_for_timeout(300)
    ok(pg.locator('#stmore').is_visible() and op in pg.locator('#stmore').inner_text() and not pg.locator('#bigvb').is_visible(),f'[{lang}] celular: botões secundários atrás de Opções')
    h=pg.locator('.strip').bounding_box()['height'];ok(h<210,f'[{lang}] faixa fixa mais baixa',h)
    pg.locator('#stmore').click();pg.wait_for_timeout(150)
    ok(pg.locator('#bigvb').is_visible() and pg.locator('#langbtn').is_visible() and pg.locator('#stmore').get_attribute('aria-expanded')=='true',f'[{lang}] Opções abre os botões')
    pg.set_viewport_size({'width':1280,'height':900});pg.wait_for_timeout(200)
    ok(not pg.locator('#stmore').is_visible() and pg.locator('#bigvb').is_visible(),f'[{lang}] computador: tudo à vista, sem Opções')
    pg.close()
  # traduções que faltavam (PT)
  pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-lang','pt');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Caio',path:'Sun',tier:'High Sequence',mcf:true,inv:[{n:'Revolver',q:1,s:1,w:10}],_wi:0,cnd:{Prone:true},exh:2,sus:1}))")
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('[data-act="roll"]',timeout=15000);pg.wait_for_timeout(400)
  pg.locator('[data-act="roll"]').first.click();pg.locator('[data-act="attack"]').click();pg.wait_for_timeout(300)
  t=pg.evaluate("document.querySelector('main').innerText")
  for en in ['net successes','shots','Mythic dice at this stage','Immune to disease','Exhaustion','no dice','No dice','Sustaining','overflow']:
    ok(en not in t,f'PT sem “{en}”')
  ok('Exaustão 2 −3d' in t and 'Dados Míticos neste estágio' in t and 'tiros' in t,'PT com os termos traduzidos')
  pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Novidades antigas carregam de data/news-old.json: a página mostra todas
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page()
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-lang','pt')")
  pg.goto(B+'index.html#/novidades');pg.wait_for_selector('.nw',timeout=15000);pg.wait_for_timeout(500)
  import json,os
  old=len(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www','data','news-old.json'))))
  ok(pg.locator('.nw').count()>=20+old,'página Novidades com as recentes e as antigas',pg.locator('.nw').count())
  b.close()
