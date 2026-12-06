"""bm-v87: Vantagens e Defeitos com dados por situação mostram o selo (+2d / −2d) ao lado do atributo ou da habilidade (352)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('en','pt'):
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));T=f'[{lang}]'
    pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Mundane',adv:[{n:'Organization Friend',c:1},{n:'Spiritual Mentor',c:1}],dis:[{n:'Hunted',c:1},{n:'One-Eyed',c:1}]}))}",lang)
    pg.goto(B+'ficha.html#build');pg.wait_for_selector('.bonb',timeout=15000);pg.wait_for_timeout(800)
    if lang=='pt':pg.wait_for_function("[...document.querySelectorAll('.bts')].length>0&&[...document.querySelectorAll('.bts')].every(x=>/dado/.test(x.textContent))",timeout=12000)
    R=pg.evaluate("[...document.querySelectorAll('.bonb')].map(x=>[((x.closest('.row')||{}).querySelector?.('.n')?.firstChild?.textContent||'').trim(),x.firstElementChild.textContent,x.classList.contains('neg'),x.querySelector('.bts')?x.querySelector('.bts').textContent:''])")
    names=[r[0] for r in R]
    P,M,S,A,Mi,Pe=(('Presence','Manipulation','Stealth','Academics','Mysticism','Perception') if lang=='en' else ('Presença','Manipulação','Furtividade','Acadêmicos','Misticismo','Percepção'))
    ok(all(any(n.startswith(x) for n in names) for x in (P,M,A,Mi)),T+' vantagens: +2d em Presença e Manipulação, +1d em Acadêmicos e Misticismo',names)
    neg=[r for r in R if r[2]]
    ok(len(neg)==2 and all(r[1]=='−2d' for r in neg) and {r[0][:len(S)] for r in neg}>={S},T+' Defeito Caçado: −2d em Furtividade e Percepção',neg)
    ok(not any('visual' in r[3] or 'visual' in r[3] for r in R if r[0].startswith(Pe) and r[2] and 'One' in r[3]),T+' Caolho (“Percepção visual”) não vira selo geral')
    if lang=='pt':ok(all('dado' in r[3] for r in R),T+' explicação em português',R[0][3][:60])
  ok(not errs,'sem erros',errs[:2]);b.close()
