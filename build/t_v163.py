"""bm-v148: peso da primeira visita (862), símbolos compactos (866), tempo até a ficha responder (409) e capturas de cada rota (930).
Grava build/audit/perf-ficha.json e build/audit/shots/*.png; o CI guarda os dois como artefato de cada deploy."""
import gzip,json,os,time
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
HERE=os.path.dirname(os.path.abspath(__file__));SH=os.path.join(HERE,'audit','shots');os.makedirs(SH,exist_ok=True)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1280,'height':800});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  tot={}
  def on(r):
    try:
      body=r.body();u=r.url;tot[u]=len(body) if u.endswith(('.webp','.woff2','.png','.jpg')) else len(gzip.compress(body,9))
    except Exception:pass
  pg.on('response',on);pg.goto(B+'index.html');pg.wait_for_timeout(3500);pg.remove_listener('response',on)
  kb=sum(tot.values())/1024
  ok(kb<500,'início abaixo de 500 KB na primeira visita, comprimido (862)',f'{kb:.0f} KB')
  sym=[u for u in tot if u.endswith('data/sym.json')]
  ok(sym and tot[sym[0]]<45*1024,'símbolos dos Caminhos em formato compacto (866)',sym and tot[sym[0]])
  ok(pg.locator('.ring .sym svg path').count()>=22,'os 22 símbolos aparecem no relógio')
  for y in range(0,9000,600):pg.evaluate(f"scrollTo(0,{y})");pg.wait_for_timeout(80)
  pg.wait_for_timeout(800)
  ok(all(pg.evaluate("[...document.querySelectorAll('.fxi img')].map(i=>i.complete&&i.naturalWidth>0)")),'as imagens de destaque carregam ao rolar')
  c.close()
  # 409: tempo até a ficha responder, gravado a cada deploy
  ms=[]
  for i in range(3):
    c=b.new_context(viewport={'width':1280,'height':800});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate("localStorage.setItem('bm-stour','1')")
    t0=time.time();pg.goto(B+'ficha.html');pg.wait_for_selector('#stx',timeout=20000);pg.wait_for_function("document.readyState==='complete'")
    ms.append(round((time.time()-t0)*1000));c.close()
  med=sorted(ms)[1];json.dump({'ficha_ms':ms,'mediana':med,'quando':time.strftime('%Y-%m-%dT%H:%M:%S')},open(os.path.join(HERE,'audit','perf-ficha.json'),'w'))
  ok(med<8000,'ficha responde em menos de 8 s (409)',f'{med} ms')
  # 930: captura de cada rota principal, nos dois idiomas
  R=['','fichas','criar','campanhas','compendio','compendio/caminhos/Fool/7','compendio/artefatos','guia','faq','referencia','rolar','novidades','versao','creditos','treino']
  n=0
  for lang in ('pt','en'):
    c=b.new_context(viewport={'width':1280,'height':800});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}')")
    for r in R:
      pg.goto(B+'index.html#/'+r);pg.wait_for_timeout(1200);pg.screenshot(path=os.path.join(SH,f"{lang}-{(r or 'inicio').replace('/','_')}.png"));n+=1
    c.close()
  ok(n==2*len(R),'capturas de todas as rotas (930)',n)
  ok(not errs,'sem erros',errs[:2]);b.close()
