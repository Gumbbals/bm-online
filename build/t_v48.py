"""bm-v48: ameaça a partir de Caminho e Sequência (Firebase falso)."""
from playwright.sync_api import sync_playwright
import json
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
C=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','www','data','cam','idx.json')))
sun=next(c for c in C if c['en'].startswith('Sun'));q7=next(q for q in sun['seqs'] if q['n']==7)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':1280,'height':900})
  c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','pt');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u_gmt',displayName:'Mestre',email:'g@t'}))")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1500)
  cid=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createCampaign('Mesa Ameaça','')})()")
  pg.goto(B+'index.html#/campanha/'+cid);pg.wait_for_selector('[data-tpath]',timeout=15000)
  for _ in range(20):
    pg.click('[data-tpath]')
    try:pg.wait_for_selector('.tpf .tpp',timeout=1500);break
    except Exception:pass
  pg.wait_for_selector('.tpf .tpp',timeout=5000)
  pg.select_option('.tpf .tpp',str(C.index(sun)));pg.select_option('.tpf .tps','7');pg.click('[data-tpgo]');pg.wait_for_timeout(800)
  nm=pg.locator('#thr input[data-f="n"]').first.input_value();hp=pg.locator('#thr .hp b').first.text_content()
  ok(q7['pt'] in nm and hp==f"0/{q7['int']}",'ameaça entra com nome e Integridade da Sequência',(nm,hp))
  ok(not errs,'sem erros',errs[:2]);b.close()
