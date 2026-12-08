"""bm-v155: a página Entrar nunca diz que o login não existe enquanto a conta ainda carrega; se o Firebase não carregar, explica e oferece tentar de novo."""
import time
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
NO=('not configured','não está configurado','ainda não foi configurado')
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    for start,nav,delay in (('index.html',True,4),('index.html#/entrar',False,4),('index.html',True,0)):
      c=b.new_context();pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
      def slow(route,request,d=delay):
        time.sleep(d);route.continue_()
      pg.route('**/vendor/firebase.js',slow)
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1')")
      pg.goto(B+start);pg.wait_for_timeout(300)
      if nav:pg.evaluate("location.hash='#/entrar'")
      seen=[]
      for i in range(30):
        seen.append(pg.locator('#app').inner_text());pg.wait_for_timeout(300)
      ok(not any(any(n in t for n in NO) for t in seen),f'[{lang}] {start} {"→ Entrar" if nav else ""} lento {delay}s: nunca mostra “login não configurado”')
      ok(pg.locator('#app input[type=email]').count()>0,f'[{lang}] {start} termina no formulário de entrar')
      c.close()
    c=b.new_context();pg=c.new_page();pg.route('**/vendor/firebase.js',lambda route,request:route.abort())
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-lang','{lang}')")
    pg.goto(B+'index.html#/entrar');pg.wait_for_timeout(3000);tx=pg.locator('#app').inner_text()
    ok(('conectar' in tx if lang=='pt' else 'reach' in tx) and pg.locator('#app button').count()>0,f'[{lang}] Firebase bloqueado: explica e oferece tentar de novo',tx[:120])
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
