"""Busca (Ctrl K) leva às tarefas difíceis de achar: troca de caminho, personagem rápido, campanha, lixeira."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  for lang,qs in [('pt',[('troca','Trocar de caminho'),('pronto','Distribuição sugerida'),('código','Entrar numa campanha'),('lixeira','Recuperar ficha')]),('en',[('switch','Switch Pathway'),('quick','Suggested build'),('code','Join a campaign'),('trash','Recover a deleted')])]:
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1')")
    pg.goto(B+'index.html#/');pg.wait_for_timeout(1500)
    for q,exp in qs:
      pg.keyboard.press('Control+k');pg.wait_for_timeout(300);pg.fill('#cmdq',q);pg.wait_for_timeout(700)
      t=pg.inner_text('#cmdl');ok(exp in t,f'{lang}: “{q}” acha “{exp}”',t[:80].replace('\n',' | '))
      pg.keyboard.press('Escape');pg.wait_for_timeout(200)
  ok(not errs,'sem erros',errs[:2])
  b.close()
