"""bm-v158: configuração inicial da campanha numa tela só (601); QR nas fichas impressas (201); cenas na Forma Mítica (306); retirada da Dádiva (319)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'u_gm',displayName:'M',email:'m@t'}}))")
    pg.goto(B+'index.html#/campanhas');pg.wait_for_selector('#cnx',state='attached',timeout=15000)
    pg.fill('#cn','Noites de Tingen');pg.evaluate("document.querySelector('#cnx').open=true")
    pg.select_option('#cnt','Mid Sequence');pg.select_option('#cnl','pt');pg.check('[data-cnp="Fool"]');pg.check('[data-cnp="Door"]')
    pg.click('#fc button[type=submit]');pg.wait_for_timeout(2000)
    cid=pg.evaluate("location.hash").split('/')[-1];db=pg.evaluate("JSON.parse(localStorage.getItem('FAKEFB'))");C=db.get('campaigns/'+cid,{})
    code=C.get('code');cfg=db.get('codes/'+code,{}).get('cfg',{})
    ok(C.get('tier')=='Mid Sequence' and C.get('paths')==['Fool','Door'] and C.get('lang')=='pt',T+' a campanha nasce com nível, Caminhos e idioma (601)',(C.get('tier'),C.get('paths'),C.get('lang')))
    ok(cfg.get('tier')=='Mid Sequence' and cfg.get('paths')==['Fool','Door'],T+' e o convite já leva as regras para a criação guiada (64)',cfg)
    pg.goto(B+'index.html#/campanhas');pg.wait_for_selector('#cnx',state='attached',timeout=15000);pg.fill('#cn','Simples');pg.click('#fc button[type=submit]');pg.wait_for_timeout(1500)
    cid=pg.evaluate("location.hash").split('/')[-1];C=pg.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['campaigns/{cid}']")
    ok(not C.get('tier') and not C.get('paths'),T+' sem preencher o bloco, a campanha nasce como antes')
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# 201: QR no canto das fichas impressas
import re
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u_a',displayName:'Ana',email:'a@t'}))")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1000)
  sid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createSheet({name:'Ana',path:'Fool',seq:9,seqName:'Seer',tier:'Low Sequence',sum:{}},{name:'Ana',path:'Fool'})})()")
  pg.goto(B+'index.html#/imprimir/'+sid);pg.wait_for_selector('.prqr svg',timeout=15000)
  ok(pg.locator('.prqr svg rect, .prqr svg path').count()>0 and sid in pg.locator('.prqr').get_attribute('title'),'QR no canto da ficha impressa, apontando para ela (201)',pg.locator('.prqr').get_attribute('title'))
  # o QR precisa ler: decodifica com jsQR? só confere o tamanho do símbolo (versão ≥ 3 para a URL)
  vb=pg.evaluate("document.querySelector('.prqr svg').getAttribute('viewBox')")
  ok(vb and int(vb.split()[2])>=58,'símbolo QR com tamanho certo para o endereço',vb)
  b.close()
  ok(not errs,'sem erros',errs[:2])
# 306: cada cena completa na Forma de Criatura Mítica soma 1 Ponto de Transgressão (Livro de Regras, Cap. 5)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('en','pt'):
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-stour','1');localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Caio',path:'Sun',tier:'High Sequence',mcf:true}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_timeout(1500)
    for tb in ('#mystic','#play'):
      if pg.locator('[data-act="mscene"]').count():break
      if pg.locator(f'.tabs a[href="{tb}"]').count():pg.click(f'.tabs a[href="{tb}"]');pg.wait_for_timeout(500)
    if not pg.locator('[data-act="mscene"]').count():ok(False,f'[{lang}] botão de cena na forma');pg.close();continue
    t0=pg.evaluate("(JSON.parse(localStorage.getItem('bm-sheet-v1')).trans)||0")
    pg.click('[data-act="mscene"]');pg.wait_for_timeout(400);pg.click('[data-act="mscene"]');pg.wait_for_timeout(600)
    t1=pg.evaluate("(JSON.parse(localStorage.getItem('bm-sheet-v1')).trans)||0")
    ok(t1-t0==2,f'[{lang}] duas cenas na forma, +2 Pontos de Transgressão (306)',(t0,t1))
    tx=pg.locator('#fout').text_content()
    ok(('Rulebook, Ch. 5' in tx) if lang=='en' else ('Livro de Regras, Cap. 5' in tx),f'[{lang}] cita o capítulo',tx[:90])
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# 319: retirada da Dádiva pelo Doador (Volume IV, Cap. 3), com confirmação; na forma, reversão forçada
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,mcf in (('en',False),('pt',False),('en',True)):
    pg=b.new_page(viewport={'width':1280,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    st={'sv':2,'name':'Rei','path':'Fool','tier':'Low Sequence','adv':[{'id':'Non-Standard Boon','c':'4','n':''}],'bnr':6}
    if mcf:st.update({'tier':'High Sequence','mcf':True,'path':'Sun'})
    import json as _j
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-stour','1');localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({_j.dumps(st)}))")
    pg.goto(B+'ficha.html');pg.wait_for_timeout(1500)
    for tb in ('#build','#play','#mystic','#gear'):
      if pg.locator('[data-act="bnoff"]').count():break
      if pg.locator(f'.tabs a[href="{tb}"]').count():pg.click(f'.tabs a[href="{tb}"]');pg.wait_for_timeout(400)
    if not pg.locator('[data-act="bnoff"]').count():ok(False,f'[{lang}] botão de retirada da Dádiva');pg.close();continue
    pg.click('[data-act="bnoff"]');pg.wait_for_timeout(300)
    adv=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).adv||[]")
    ok(any(a.get('id')=='Non-Standard Boon' for a in adv),f'[{lang}] o primeiro toque só explica e pede confirmação (319)')
    pg.click('[data-act="bnoff2"]');pg.wait_for_timeout(700)
    S=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    ok(not any(a.get('id')=='Non-Standard Boon' for a in S.get('adv',[])) and S.get('bnr')==6,f'[{lang}] confirmada, a Dádiva sai e a Semelhança fica',S.get('bnr'))
    if mcf:ok(not S.get('mcf'),'[en] na forma, a retirada força a reversão')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
