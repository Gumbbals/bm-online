"""bm-v143: preferências da conta (idioma, tema, som e outras) valem em qualquer aparelho (752)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  c=b.new_context(viewport={'width':1200,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
  pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','en');localStorage.setItem('bm-theme','paper');localStorage.setItem('bm-snd','1');localStorage.setItem('FAKEAUTH',JSON.stringify({uid:'u1',displayName:'A',email:'a@t'}))")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(2500)
  pr=pg.evaluate("(JSON.parse(localStorage.getItem('FAKEFB'))['users/u1/meta/prefs']||{}).v")
  ok(pr and pr.get('bm-lang')=='en' and pr.get('bm-theme')=='paper' and pr.get('bm-snd')=='1','as preferências do aparelho sobem para a conta (752)',pr)
  # “outro aparelho”: mesmas contas e dados da nuvem, preferências locais diferentes e mais antigas
  pg.goto(B+'robots.txt');pg.evaluate("['bm-lang','bm-theme','bm-snd','bm-prefs-at'].forEach(k=>localStorage.removeItem(k));localStorage.setItem('bm-lang','pt')")
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(2500)
  st=pg.evaluate("({lang:localStorage.getItem('bm-lang'),theme:localStorage.getItem('bm-theme'),snd:localStorage.getItem('bm-snd'),paper:document.documentElement.classList.contains('paper'),hl:document.documentElement.lang})")
  ok(st['lang']=='en' and st['theme']=='paper' and st['snd']=='1' and st['paper'] and st['hl']=='en','em outro aparelho, a conta traz idioma, tema e som',st)
  pg.evaluate("localStorage.setItem('bm-theme','night')");pg.wait_for_timeout(6000)
  pr=pg.evaluate("(JSON.parse(localStorage.getItem('FAKEFB'))['users/u1/meta/prefs']||{}).v")
  ok(pr.get('bm-theme')=='night','mudar aqui atualiza a conta',pr.get('bm-theme'))
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 782: texto do compêndio sem versão no idioma da pessoa aparece no outro idioma, com aviso
import json
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    c=b.new_context();pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    def rt(r,*_,lang=lang):
      body=json.loads(r.fetch().text());body['seqs'][0]['h'][0][2 if lang=='pt' else 4]='';r.fulfill(json=body)
    c.route('**/data/cam/0.json',rt)
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html#/compendio/caminhos/Fool');pg.wait_for_selector('.acard',timeout=15000);pg.wait_for_timeout(400)
    t=pg.locator('.acard').first.text_content()
    ok(pg.locator('.notr').count()==1 and ('Ainda sem tradução' if lang=='pt' else 'Not translated yet') in t and len(t)>200,f'[{lang}] habilidade sem tradução mostra o outro idioma com aviso (782)',t[:90])
    c.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
# Item 958: trilha de leitura por papel
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('pt','en'):
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html#/compendio/livros');pg.wait_for_selector('.trl',timeout=15000)
    h=pg.locator('.trl h3').all_text_contents()
    ok(len(h)==3 and pg.locator('.trl a[href^="#/compendio/regras/"]').count()>=10,f'[{lang}] trilha de leitura para jogador, Mestre e quem cria homebrew (958)',h)
    pg.locator('.trl a[href="#/compendio/regras/10"]').first.click();pg.wait_for_timeout(1500)
    ok(('Narrador' if lang=='pt' else 'Narrator') in pg.locator('h1,h2').first.text_content() or ('NARRADOR' if lang=='pt' else 'NARRATOR') in pg.content().upper(),f'[{lang}] o link abre o capítulo certo')
    pg.set_viewport_size({'width':360,'height':800});pg.goto(B+'index.html#/compendio/livros');pg.wait_for_selector('.trl',timeout=15000)
    ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),f'[{lang}] 360 px sem rolagem lateral')
    pg.close()
  ok(not errs,'sem erros',errs[:2]);b.close()
