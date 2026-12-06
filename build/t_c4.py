from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['en','pt']:
    pg=b.new_page(viewport={'width':360,'height':780});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,name:'Q',tier:'Low Sequence',path:'Sun',attr:{{Strength:2,Dexterity:3,Stamina:2,Presence:2,Manipulation:2,Appearance:2,Perception:3,Intelligence:2,Wisdom:3}}}}))")
    pg.goto(B+'ficha.html#play');pg.wait_for_timeout(3500)
    first=pg.evaluate("document.querySelector('main .card h2').textContent")
    ok(('Quick rolls' if lang=='en' else 'Rolagens rápidas') in first,f'{lang}: rolagens rápidas é o 1º card da aba Jogo',first)
    chips=pg.eval_on_selector_all('[data-qr]','e=>e.map(x=>x.textContent)');ok(len(chips)>=3,f'{lang}: chips',chips)
    top=pg.evaluate("document.querySelector('[data-qr]').getBoundingClientRect().top");ok(top<780,f'{lang}: chip visível sem rolar',round(top))
    pg.click('[data-qr="1"]');pg.wait_for_timeout(500)
    q=pg.inner_text('#qout');ok(len(q)>10 and ('Dexterity' in q or 'Destreza' in q),f'{lang}: 1 toque rola e mostra o resultado ali',q[:90].replace('\n',' '))
    st=pg.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))._qr");ok(st and st[0]['a']=='Dexterity',f'{lang}: histórico guarda a última',st)
    # diálogo: foco entra, Esc fecha e devolve
    pg.evaluate("document.querySelector('[data-act=export]')&&0");
    btn=pg.query_selector('.strip button[data-act="rules"]')
    if btn:
      if pg.locator('#stmore').is_visible():pg.click('#stmore');pg.wait_for_timeout(150)  # celular: Regras fica em Opções (bm-v73)
      btn.focus();btn.click();pg.wait_for_timeout(300)
      inside=pg.evaluate("document.getElementById('ov').contains(document.activeElement)");ok(inside,f'{lang}: foco vai para o diálogo')
      for _ in range(6):pg.keyboard.press('Tab')
      ok(pg.evaluate("document.getElementById('ov').contains(document.activeElement)"),f'{lang}: Tab fica preso no diálogo')
      pg.keyboard.press('Escape');pg.wait_for_timeout(200)
      ok(not pg.evaluate("document.getElementById('ov').classList.contains('on')") and pg.evaluate("document.activeElement.dataset.act")=='rules',f'{lang}: Esc fecha e devolve o foco')
    else: ok(False,'botão export não encontrado na aba Jogo')
    lab=pg.evaluate("[...document.querySelectorAll('main select')].filter(s=>!s.getAttribute('aria-label')&&!s.getAttribute('aria-labelledby')&&!(s.id&&document.querySelector('label[for=\"'+s.id+'\"]'))&&!s.closest('label')).length");ok(lab==0,f'{lang}: todo select da aba Jogo tem nome',lab)
    pg.close()
  ok(not errs,'sem erros',errs[:3])
  b.close()
