from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  pg=b.new_page(viewport={'width':412,'height':823});pg.on('pageerror',lambda e:errs.append(str(e)))
  reqs=[];pg.on('request',lambda r:reqs.append(r.url))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.setItem('bm-tour-done','1')")
  pg.goto(B+'index.html#/');pg.wait_for_timeout(3500)
  ok(not any('caminhos.json' in u for u in reqs),'início não baixa caminhos.json',[u.split('/')[-1] for u in reqs if '/data/' in u])
  # A seção "Hoje" carrega quando entra na tela (bm-v62): rola até ela antes de virar a carta.
  pg.evaluate("document.getElementById('today')&&document.getElementById('today').scrollIntoView()")
  for _ in range(40):
    if pg.query_selector('#dcard'):break
    pg.wait_for_timeout(250)
  pg.click('#dcard',force=True) if pg.query_selector('#dcard') else None;pg.wait_for_timeout(800)
  t=''
  for _ in range(40):
    t=pg.inner_text('#drev') if pg.query_selector('#drev') else ''
    if len(t)>60:break
    pg.wait_for_timeout(250)
  ok(len(t)>60,'revelação do dia aparece',t[:80].replace('\n',' | '))
  fonts=pg.evaluate("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+' '+f.weight)");ok(len(fonts)>=2,'fontes woff2 carregam',fonts)
  reqs.clear();pg.goto(B+'index.html#/compendio/caminhos/Sun')
  try:pg.wait_for_selector('#cards .acard',timeout=20000)
  except Exception:pass
  ok(not any('caminhos.json' in u for u in reqs),'página do Sol baixa só um Caminho',[u.split('/')[-1] for u in reqs if '/data/' in u])
  n=pg.eval_on_selector_all('#cards .acard','e=>e.length');ok(n>0,'habilidades do Sol aparecem',n)
  pg.fill('#q','sol')
  for _ in range(100):
    if 'caminhos.json' in ' '.join(reqs) and pg.eval_on_selector_all('#cards .acard','e=>e.length')>0:break
    pg.wait_for_timeout(250)
  r=pg.inner_text('#cards')[:80];ok('caminhos.json' in ' '.join(reqs) and pg.eval_on_selector_all('#cards .acard','e=>e.length')>0,'busca baixa tudo e acha',r.replace('\n',' | '))
  pg.goto(B+'index.html#/compendio/escada');pg.wait_for_timeout(2500);ok('·' in pg.inner_text('#cb') and 'undefined' not in pg.inner_text('#cb'),'escada sem undefined')
  pg.goto(B+'index.html#/compendio/cartas');pg.wait_for_timeout(2500);ok('NaN' not in pg.inner_text('#cb') and 'undefined' not in pg.inner_text('#cb'),'cartas sem NaN/undefined')
  # ficha: aba Habilidades em EN e PT
  for lang in ['en','pt']:
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({{sv:2,path:'Sun',gain:2,tier:'Low Sequence',name:'T'}}))")
    reqs.clear();pg.goto(B+'ficha.html#play');pg.wait_for_timeout(4000)
    txt=pg.inner_text('main');ok(('Solar Ritualistic Magic' in txt) if lang=='en' else ('Solar Ritualistic Magic' not in txt and 'Ritual' in txt),f'{lang}: texto das habilidades na tela')
    ok(any('/data/abl/' in u for u in reqs),f'{lang}: ficha baixa habilidades sob demanda',[u.split('/')[-1] for u in reqs if '/abl/' in u])
    ok('Loading abilities' not in txt and 'Carregando habilidades' not in txt,f'{lang}: habilidades carregadas, sem aviso preso')
  # bug 24: ficha embutida trava até carregar
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear()")
  pg.goto(B+'ficha.html?embed=1');pg.wait_for_timeout(800)
  ok(pg.evaluate("document.querySelector('main').inert===true && document.documentElement.classList.contains('bm-wait')"),'ficha embutida travada até os dados chegarem')
  pg.evaluate("window.postMessage({bmLoad:{name:'Teste'}},'*')");pg.wait_for_timeout(500)
  ok(pg.evaluate("document.querySelector('main').inert===false && !document.documentElement.classList.contains('bm-wait')"),'destrava quando os dados chegam')
  ok(not errs,'sem erros de página',errs[:3])
  b.close()
