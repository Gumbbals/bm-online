"""Páginas estáticas do compêndio: título, descrição, canonical, hreflang, conteúdo real, links e sitemap."""
import re,os,json
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790';W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www')
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
sm=open(os.path.join(W,'sitemap.xml'),encoding='utf8').read();locs=re.findall(r'<loc>([^<]+)</loc>',sm)
ok(len(locs)>=48,'sitemap com todas as páginas',len(locs))
ok(sm.count('hreflang="pt-BR"')>=46,'sitemap com hreflang')
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('console',lambda m:m.type=='error' and errs.append(m.text));bad=[]
  for u in [x for x in locs if '/caminhos/' in x or '/en/pathways/' in x]:
    path=u.replace('https://beyonders-mysteries.web.app','');r=pg.goto(B+path)
    if not r or r.status!=200:bad.append((path,r and r.status));continue
    d=pg.evaluate("""({t:document.title,d:(document.querySelector('meta[name=description]')||{}).content||'',c:(document.querySelector('link[rel=canonical]')||{}).href||'',
      h:[...document.querySelectorAll('link[rel=alternate][hreflang]')].map(l=>l.hreflang),h1:document.querySelectorAll('h1').length,n:document.querySelectorAll('.ab').length,lang:document.documentElement.lang,w:document.documentElement.scrollWidth-innerWidth})""")
    if not(30<=len(d['t'])<=75 and 70<=len(d['d'])<=170 and d['c']==u and set(d['h'])>={'pt-BR','en','x-default'} and d['h1']==1 and d['w']<=0 and (d['n']>=10 or path.rstrip('/').endswith(('caminhos','pathways')))):bad.append((path,d))
  ok(not bad,'46 páginas: título, descrição, canonical, hreflang, um h1, sem estouro',bad[:2])
  pg.goto(B+'/caminhos/fool/');links=pg.eval_on_selector_all('a[href^="/"]','e=>e.map(a=>a.getAttribute("href"))')
  dead=[l for l in set(links) if '#' not in l and pg.request.get(B+l).status!=200];ok(not dead,'links internos funcionam',dead)
  ok(not errs,'sem erros de console',errs[:3])
  b.close()
