"""bm-v153: notas pessoais e destaques no compêndio, nas regras e nos guias (572, 573)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
SEL="""(t=>{const w=document.createTreeWalker(document.querySelector('#app'),NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){if(n.parentElement.closest('.mynotes'))continue;const i=n.nodeValue.indexOf(t);if(i>=0){const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+t.length);const s=getSelection();s.removeAllRanges();s.addRange(r);document.dispatchEvent(new Event('selectionchange'));return true}}return false})"""
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    for cloud in (False,True):
      c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
      pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}{" conta" if cloud else ""}]'
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
      if cloud:pg.evaluate("localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u_n',displayName:'Nina',email:'n@t'}));localStorage.setItem('bm-authed','1')")
      pg.goto(B+'index.html#/guia/primeiro');pg.wait_for_selector('.mynotes',state='attached',timeout=20000)
      pg.evaluate("document.querySelector('.mynotes').open=true");pg.fill('#mynt','Ler antes da primeira sessão');pg.wait_for_timeout(1200)
      word=pg.evaluate("document.querySelector('.gsec td').textContent.trim().split(' ').slice(0,3).join(' ')")
      ok(pg.evaluate(SEL+f"({word!r})"),T+' seleciona um trecho',word)
      pg.wait_for_timeout(200);ok(pg.locator('.hlbtn').is_visible(),T+' o botão Destacar aparece junto da seleção')
      pg.click('.hlbtn');pg.wait_for_timeout(1000)
      ok(pg.locator('#app mark.hl').count()>=1,T+' o trecho fica destacado (573)')
      if cloud:
        d=pg.evaluate("JSON.parse(localStorage.getItem('FAKEFB'))['users/u_n/meta/notes']")
        ok(d and d['p']['guia/primeiro']['n']=='Ler antes da primeira sessão' and word in d['p']['guia/primeiro']['h'][0],T+' com conta, notas e destaques vão para a conta (572)')
        pg.evaluate("localStorage.removeItem('bm-notes')")
      pg.goto(B+'index.html#/compendio');pg.wait_for_timeout(800);pg.goto(B+'index.html#/guia/primeiro');pg.wait_for_selector('.mynotes',state='attached',timeout=20000);pg.wait_for_timeout(600)
      ok(pg.input_value('#mynt')=='Ler antes da primeira sessão' and pg.locator('#app mark.hl').count()>=1,T+' ao voltar à página, nota e destaque continuam')
      pg.goto(B+'index.html#/notas');pg.wait_for_timeout(1000);tx=pg.locator('#app').inner_text()
      ok('Ler antes da primeira sessão' in tx and word in tx,T+' #/notas lista tudo',tx[:60])
      pg.goto(B+'index.html#/guia/primeiro');pg.wait_for_selector('.mynotes',state='attached');pg.evaluate("document.querySelector('.mynotes').open=true");pg.click('[data-hrm="0"]');pg.wait_for_timeout(500)
      ok(pg.locator('#app mark.hl').count()==0,T+' tirar o destaque volta o texto ao normal')
      c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
