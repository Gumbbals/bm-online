"""bm-v25: compêndio mostra a poção (método de atuação, ingredientes) e o ritual de cada Sequência, vindos da mesma fonte da ficha,
em PT traduzidos; nome da Sequência no outro idioma; tradutor do compêndio usa os arquivos em pré-cache."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['en','pt']:
    c=b.new_context(viewport={'width':1200,'height':900});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    reqs=[];pg.on('request',lambda r:reqs.append(r.url))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html#/compendio/caminhos/Fool');pg.wait_for_selector('#sum .sn',timeout=20000)
    try:pg.wait_for_selector('#sum .potn',timeout=15000);has=True
    except Exception:has=False
    ok(has,f'[{lang}] página do Caminho mostra poção e avanço')
    if has:
      ok(pg.locator('#sum .potn').get_attribute('open') is None,f'[{lang}] fechado por padrão (spoiler)')
      pg.locator('#sum .potn summary').click();t=pg.locator('#sum .potn').text_content()
      if lang=='en':ok('Lavos Squid' in t and 'Acting method' in t,'[en] ingredientes e método de atuação do Vidente',t[:120])
      else:ok('Método de atuação' in t and 'Revere fate' not in t and 'Lula de Lavos' in t,'[pt] poção e ingredientes traduzidos',t[:200])
    other=pg.locator('#sum .sn + .muted').inner_text();ok(('PT:' if lang=='en' else 'EN:') in other,f'[{lang}] nome da Sequência no outro idioma',other)
    gt=pg.locator('#sum .grpn').text_content() if pg.locator('#sum .grpn').count() else ''
    ok(('Door' in gt or 'Porta' in gt) and ('3' in gt),f'[{lang}] grupo do Caminho com vizinhos e Permutabilidade (Tolo: Seq. 3)',gt[:200])
    ok(pg.locator('#sum .grpn a[href="#/compendio/caminhos/Door"]').count()==1,f'[{lang}] vizinho com link')
    pg.locator('#sq [data-s="5"]').click();pg.wait_for_timeout(1500)
    ok(pg.locator('#sum .potn').count()==1 and pg.locator('#sum .grpn').count()==1,f'[{lang}] trocar de Sequência troca a poção sem duplicar',pg.locator('#sum .potn').count())
    pg.goto(B+'index.html#/compendio/caminhos/Sun');pg.wait_for_selector('#sum .grpn',timeout=15000);gt=pg.locator('#sum .grpn').text_content()
    ok('4' in gt and ('Visionary' in gt or 'Visionário' in gt),f'[{lang}] Sol: vizinhos do Mar do Caos, troca da Seq. 4',gt[:160])
    # link direto para uma habilidade: abre a Sequência, rola até o card e destaca
    pg.goto(B+'index.html#/compendio/caminhos/Fool/9');pg.wait_for_selector('#cards .acard[id]',timeout=15000)
    hid=pg.locator('#cards .acard[id]').nth(2).get_attribute('id');pg.goto(B+'robots.txt')
    pg.goto(B+'index.html#/compendio/caminhos/Fool/9/'+hid[2:]);pg.wait_for_selector('#cards .acard.hit',timeout=15000)
    ok(pg.locator('#cards .acard.hit').get_attribute('id')==hid,f'[{lang}] link de habilidade abre e destaca o card',hid)
    ok(pg.locator('#cards .acard .lnk').count()>=3,f'[{lang}] cada habilidade tem botão de copiar link')
    if lang=='pt':ok(not any(u.endswith('/data/i18n.json') for u in reqs),'compêndio PT não baixa o i18n.json inteiro')
    c.close()
  # busca: termo destacado, filtro por Sequência e link direto para a habilidade
  for lang in ['pt','en']:
    c=b.new_context(viewport={'width':1200,'height':900});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.goto(B+'index.html#/');pg.wait_for_timeout(1500);pg.keyboard.press('Control+k');pg.wait_for_selector('#cmdq',timeout=8000)
    pg.fill('#cmdq','seq 5')
    try:pg.wait_for_selector('#cmdl a[href*="/5"]',timeout=15000)
    except Exception:pass
    seqs=pg.locator('#cmdl a[href*="/5"]').count();other=pg.locator('#cmdl a[href^="#/compendio/caminhos/"]:not([href*="/5"])').count()
    ok(seqs>=10 and other==0,f'[{lang}] "seq 5" lista só Sequências 5',(seqs,other))
    pg.fill('#cmdq','vidente' if lang=='pt' else 'seer')
    try:pg.wait_for_selector('#cmdl mark',timeout=15000)
    except Exception:pass
    ok(pg.locator('#cmdl mark').count()>=1,f'[{lang}] termo buscado destacado nos resultados',pg.locator('#cmdl mark').count())
    pg.fill('#cmdq','seq 9 '+('adivinhação' if lang=='pt' else 'divination'))
    try:pg.wait_for_selector('#cmdl a[href*="/9/"]',timeout=20000)
    except Exception:pass
    hr=pg.locator('#cmdl a[href*="/9/"]').first.get_attribute('href') if pg.locator('#cmdl a[href*="/9/"]').count() else ''
    ok(hr.count('/')>=5,f'[{lang}] habilidade com link direto para o card',hr)
    c.close()
  # cópia de segurança diária: guarda as fichas do aparelho e restaura como cópias, sem substituir
  c=b.new_context();pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("""()=>{localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');const all={};for(let i=0;i<3;i++)all['Lb'+i]={name:'Bk '+i,path:'Sun',seq:9,seqName:'',tier:'Low Sequence',sum:{},data:{name:'Bk '+i,path:'Sun',tier:'Low Sequence',attr:{Strength:2}},v:1,rev:0,created:1,updated:2+i};localStorage.setItem('bm-site-sheets',JSON.stringify(all))}""")
  pg.goto(B+'index.html#/fichas');pg.wait_for_selector('#bkp details',timeout=15000)
  ok('3 fichas' in pg.locator('#bkp').text_content(),'cópia de segurança do dia aparece com o número de fichas',pg.locator('#bkp').text_content()[:120])
  pg.locator('#bkp summary').click();pg.locator('#bkp [data-bk]').first.click();pg.wait_for_timeout(2500)
  names=pg.evaluate("Object.values(JSON.parse(localStorage.getItem('bm-site-sheets'))).filter(o=>!o.trashed).map(o=>o.name)")
  ok(len(names)==6 and sum('(cópia de' in n for n in names)==3 and 'Bk 0' in names,'restaurar cria cópias e mantém as originais',names)
  pg.evaluate("(()=>{const k='bm-site-sheets',all=JSON.parse(localStorage.getItem(k));all.Lb0.data.notes='x'.repeat(2300000);localStorage.setItem(k,JSON.stringify(all));return 1})()")
  pg.reload();pg.wait_for_selector('#bkp .notice',timeout=15000);ok('%' in pg.locator('#bkp .notice').text_content(),'aviso quando o espaço do navegador está quase cheio')
  c.close()
  # nome do personagem no título da aba
  c=b.new_context();pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("""()=>{localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-site-sheets',JSON.stringify({Lx1:{name:'Klein Moretti',path:'Fool',seq:9,seqName:'',tier:'Low Sequence',sum:{},data:{name:'Klein Moretti',path:'Fool',tier:'Low Sequence'},v:1,rev:0,created:1,updated:2}}))}""")
  pg.goto(B+'index.html#/ficha/Lx1');pg.wait_for_timeout(3000);ok(pg.title().startswith('Klein Moretti'),'nome do personagem no título da aba',pg.title())
  c.close()
  ok(not errs,'sem erros de página',errs[:2]);b.close()
