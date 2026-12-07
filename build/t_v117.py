"""bm-v86: modos de cena na aba Jogo (Combate, Exploração, Social) com rolagens prontas; o Combate esconde Interlúdio e Avanço (284, 285, 286)."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
def load(pg,lang):
  pg.goto(B+'robots.txt');pg.evaluate("l=>{localStorage.clear();localStorage.setItem('bm-sheet-lang',l);localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'C',path:'Fool',tier:'Low Sequence'}))}",lang)
  pg.goto(B+'ficha.html#play');pg.wait_for_selector('.qmbar',timeout=15000)
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ('en','pt'):
    pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
    load(pg,lang);T=f'[{lang}]'
    ok(pg.locator('.qmbar button').count()==4 and pg.locator('.qmrow').count()==0,T+' quatro modos, nenhum ativo de início')
    pg.click('[data-qm="e"]');pg.wait_for_selector('.qmrow')
    t=pg.locator('.qmrow').inner_text()
    ok(('Stealth' in t or 'Furtividade' in t) and ('Investigation' in t or 'Investigação' in t),T+' Exploração: Percepção, Investigação, Furtividade',t[:80])
    pg.click('[data-qm="s"]');t=pg.locator('.qmrow').inner_text()
    ok(('Subterfuge' in t or 'Lábia' in t or 'Subterfúgio' in t) and ('Etiquette' in t or 'Etiqueta' in t),T+' Social: Lábia, Expressão, Intimidação, Etiqueta',t[:80])
    vis=lambda h:pg.locator('.card h2',has_text=h).first.is_visible()
    I,A=('Interlude','Advancement') if lang=='en' else ('Interlúdio','Avanço')
    ok(vis(I) and vis(A),T+' fora do Combate, Interlúdio e Avanço à vista')
    pg.click('[data-qm="c"]');pg.wait_for_timeout(100)
    ok(not vis(I) and not vis(A),T+' Combate esconde Interlúdio e Avanço')
    ok(pg.locator('.card h2',has_text='Integrity' if lang=='en' else 'Integridade').first.is_visible(),T+' Integridade continua no Combate')
    n0=pg.locator('#out').inner_text()
    pg.locator('[data-qmr="4"]').click();pg.wait_for_timeout(300)
    ok(pg.locator('#ra').input_value()=='Dexterity' and pg.locator('#rb').input_value()=='Dodge',T+' botão do modo rola Destreza + Esquiva')
    ok(pg.locator('#out').inner_text()!=n0,T+' a rolagem aparece')
    ok(pg.locator('[data-qmr="0"]').inner_text().startswith(('Dexterity + Initiative','Destreza + Iniciativa')),T+' iniciativa: Destreza + Iniciativa (cap. 8)')
    pg.click('[data-tu="a"]');pg.click('[data-tu="r"]');pg.wait_for_timeout(150)
    ok(pg.locator('[data-tu="a"]').get_attribute('aria-pressed')=='true' and pg.locator('[data-tu="r"]').get_attribute('aria-pressed')=='true',T+' modo turno marca ação principal e reação usadas (279)')
    pg.click('[data-tu="new"]');pg.wait_for_timeout(150)
    ok(pg.locator('[data-tu="a"]').get_attribute('aria-pressed')=='false' and pg.locator('[data-tu="r"]').get_attribute('aria-pressed')=='true',T+' novo turno libera ação e movimento; a reação espera a rodada')
    pg.locator('.sessrnd .step button').last.click();pg.wait_for_timeout(200)
    ok(pg.locator('[data-tu="r"]').get_attribute('aria-pressed')=='false',T+' nova rodada libera a reação')
    pg.reload();pg.wait_for_selector('.qmbar')
    ok(pg.locator('[data-qm="c"]').get_attribute('aria-pressed')=='true',T+' o modo fica salvo na ficha')
    pg.click('[data-qm=""]');ok(vis(I),T+' "Todos" volta a mostrar tudo')
  m=b.new_page(viewport={'width':360,'height':800});m.on('pageerror',lambda e:errs.append(str(e)));load(m,'pt');m.click('[data-qm="s"]')
  ok(m.evaluate("document.documentElement.scrollWidth<=innerWidth"),'360 px sem rolagem lateral')
  ok(not errs,'sem erros',errs[:2]);b.close()
