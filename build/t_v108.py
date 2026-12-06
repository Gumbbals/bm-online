"""bm-v108: rastreador do Mestre — dano em grupo, efeitos que expiram por rodada, atalhos de teclado e desfazer."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch()
  for lang,W in [('pt',('Dano aos marcados','Acabou','Desfazer')),('en',('Damage selected','Ended','Undo'))]:
    c=b.new_context(viewport={'width':1280,'height':900});c.add_init_script("window.BM_FIREBASE_MODULE='/__test/fakefb.js';")
    pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-lang','{lang}');localStorage.setItem('FAKEAUTH',JSON.stringify({{uid:'g8',displayName:'M',email:'g@t'}}))")
    pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1000)
    r=pg.evaluate("(async()=>{const s=await import('/js/store.js');return await s.createCampaign('Mesa Oito','')})()")
    pg.goto(B+'index.html#/campanha/'+r);pg.wait_for_selector('[data-tadd]',timeout=15000)
    for n in ['Cultista A','Cultista B','Líder']:
      pg.click('[data-tadd]');pg.wait_for_timeout(120);k=pg.locator('.th').count()-1;pg.fill(f'.th >> nth={k} >> [data-f="n"]',n)
    pg.check('[data-tsel="0"]');pg.check('[data-tsel="1"]');pg.wait_for_timeout(150)
    pg.click('[data-tgrp="1"]');pg.wait_for_timeout(150);pg.click('[data-tgrp="1"]');pg.wait_for_timeout(150)
    hp=pg.locator('.th .hp b').all_inner_texts();ok(hp[0].startswith('2/') and hp[1].startswith('2/') and hp[2].startswith('0/'),f'[{lang}] dano em grupo só nos marcados',hp)
    ok(W[0] in pg.locator('#thr').text_content(),f'[{lang}] botão de dano em grupo')
    pg.click('[data-tundo]');pg.wait_for_timeout(150);hp=pg.locator('.th .hp b').all_inner_texts();ok(hp[0].startswith('1/') and hp[1].startswith('1/'),f'[{lang}] desfazer volta um passo',hp)
    pg.fill('.th >> nth=2 >> [data-f="ef"]','Atordoado');pg.fill('.th >> nth=2 >> [data-f="er"]','1');pg.wait_for_timeout(150)
    pg.locator('#thr h3, #thr').first.click(position={'x':5,'y':5}) if False else pg.evaluate("document.activeElement.blur()")
    for _ in range(3):pg.keyboard.press('n');pg.wait_for_timeout(120)
    t=pg.locator('body').inner_text();ok(pg.locator('.th >> nth=2 >> [data-f="ef"]').input_value()=='',f'[{lang}] efeito some ao virar a rodada')
    ok(W[1] in t,f'[{lang}] aviso do efeito que acabou')
    ok(W[2] in pg.locator('#thr').text_content(),f'[{lang}] desfazer disponível')
    pg.keyboard.press('p');pg.wait_for_timeout(150);ok(pg.locator('[data-tpz]').get_attribute('aria-pressed')=='true',f'[{lang}] atalho P pausa')
    pg.focus('.th >> nth=0 >> [data-f="n"]');pg.keyboard.press('p');pg.wait_for_timeout(120)
    ok(pg.locator('.th >> nth=0 >> [data-f="n"]').input_value().startswith('p') and pg.locator('[data-tpz]').get_attribute('aria-pressed')=='true',f'[{lang}] atalho não dispara dentro de um campo',(pg.locator('.th >> nth=0 >> [data-f="n"]').input_value(),pg.locator('[data-tpz]').get_attribute('aria-pressed')))
    ok(not errs,f'[{lang}] sem erros',errs[:2]);c.close()
  b.close()
