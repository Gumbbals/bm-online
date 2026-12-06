"""bm-v104: botões para cada rede social oficial no rodapé e no painel da comunidade."""
from playwright.sync_api import sync_playwright
import re
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
WANT={'YouTube':'youtube.com/@BeyondersMysteries','Instagram':'instagram.com/beyondersmysteries','TikTok':'tiktok.com/@beyondersmysterie0','X':'x.com/BeM_TTRPG','Bluesky':'bsky.app/profile/beyondersmysteries.bsky.social','Threads':'threads.com/@beyondersmysteries','Tumblr':'beyondersmysteries.tumblr.com'}
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang,h in [('pt','Siga o B&M'),('en','Follow B&M')]:
    for w in [360,1280]:
      pg=b.new_page(viewport={'width':w,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
      pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
      pg.goto(B+'index.html#/');pg.wait_for_selector('.fsocial a',state='attached',timeout=15000);pg.wait_for_timeout(500)
      for sel,where in [('.fsocial','rodapé'),('.hsocial','painel da comunidade')]:
        L=pg.evaluate(f"[...document.querySelectorAll('{sel} a')].map(a=>[a.textContent.trim(),a.href,a.target,a.rel])")
        got={t:u for t,u,_,_ in L}
        ok(all(k in got and v in got[k] for k,v in WANT.items()) and len(L)==len(WANT),f'[{lang} {w}] {where}: um botão por rede, cada um no perfil certo',[x[0] for x in L])
        ok(all(t=='_blank' and 'noopener' in r for _,_,t,r in L),f'[{lang} {w}] {where}: abre em outra aba com noopener')
      ok(h in pg.locator('.fsocial').inner_text(),f'[{lang} {w}] título da linha')
      pg.locator('.fsocial').scroll_into_view_if_needed()
      bx=[pg.locator('.fsocial a').nth(i).bounding_box() for i in range(len(WANT))]
      ok(all(x['width']>=36 and x['height']>=36 and x['x']>=0 and x['x']+x['width']<=w for x in bx),f'[{lang} {w}] alvos de toque de pelo menos 36 px e dentro da tela')
      ok(pg.evaluate("document.documentElement.scrollWidth<=document.documentElement.clientWidth"),f'[{lang} {w}] sem rolagem horizontal')
      pg.close()
  # sem JavaScript: o mapa do site também traz as redes
  import os;html=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www','index.html'),encoding='utf8').read();ns=html[html.index('<noscript><nav'):html.index('</nav></noscript>')]
  ok(all(v in ns for v in WANT.values()),'mapa sem JavaScript com as redes')
  ok(not errs,'sem erros',errs[:2]);b.close()
