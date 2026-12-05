"""bm-v26: relatório de erro com versão, navegador e últimos erros; tabelas de 1d10 com botão de rolar e cabeçalhos para
leitor de tela; arquivar fichas sem apagar (e exportar inclui as arquivadas)."""
from playwright.sync_api import sync_playwright
import json
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
INIT="""(()=>{window.__clip='';try{Object.defineProperty(navigator,'clipboard',{value:{writeText:t=>{window.__clip=t;return Promise.resolve()}},configurable:true})}catch(e){}window.open=()=>null})()"""
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    c=b.new_context(viewport={'width':1200,'height':900},accept_downloads=True);c.add_init_script(INIT);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    # relatório de erro
    pg.goto(B+'index.html#/faq');pg.wait_for_selector('.faq details',timeout=15000)
    pg.locator('[data-report]').first.click()
    for _ in range(40):
      tx=pg.evaluate('window.__clip')
      if tx:break
      pg.wait_for_timeout(250)
    ok('bm-v' in tx and ('Navegador' in tx or 'Browser' in tx) and '#/faq' in tx,f'[{lang}] relatório com página, versão e navegador',tx.replace('\n',' | ')[:160])
    ok('@' not in tx.split('\n')[0] and 'name' not in tx.lower(),f'[{lang}] relatório sem dados pessoais')
    # tabela de 1d10
    pg.goto(B+'index.html#/compendio/tabelas');pg.wait_for_selector('#tq',timeout=15000)
    pg.fill('#tq','D10' if lang=='pt' else 'D10');pg.wait_for_timeout(600)
    btn=pg.locator('[data-troll]')
    ok(btn.count()>=1,f'[{lang}] tabela de 1d10 com botão de rolar',btn.count())
    if btn.count():
      btn.first.click();pg.wait_for_timeout(300)
      ok(pg.locator('tr.hitr').count()==1,f'[{lang}] rolar marca uma linha')
      ok(len(pg.locator('[id^="trr"]').first.text_content())>3,f'[{lang}] resultado escrito',pg.locator('[id^="trr"]').first.text_content()[:80])
    ok(pg.locator('details.tbx table th[scope="col"]').count()>=2,f'[{lang}] cabeçalhos das tabelas marcados para leitor de tela')
    # arquivar
    pg.evaluate("""()=>{const all={};for(let i=0;i<3;i++)all['La'+i]={name:'Arq '+i,path:'Moon',seq:9,seqName:'',tier:'Low Sequence',sum:{},data:{name:'Arq '+i,path:'Moon',tier:'Low Sequence',attr:{Strength:2}},v:1,rev:3,created:1,updated:2+i};localStorage.setItem('bm-site-sheets',JSON.stringify(all))}""")
    pg.goto(B+'index.html#/fichas');pg.wait_for_selector('[data-arc]',timeout=15000)
    pg.locator('[data-arc="La1"]').click();pg.wait_for_selector('#arch',timeout=8000)
    ok(pg.locator('#list [data-arc]').count()==2 and 'Arq 1' in pg.locator('#arch').text_content(),f'[{lang}] arquivar tira da lista e põe em Arquivadas')
    rec=pg.evaluate("JSON.parse(localStorage.getItem('bm-site-sheets')).La1");ok(rec.get('archived') and rec['rev']==3 and rec['data']['name']=='Arq 1',f'[{lang}] arquivar não mexe nos dados nem na revisão')
    with pg.expect_download() as d:pg.click('#expall')
    data=json.load(open(d.value.path()));ok(len(data['sheets'])==3,f'[{lang}] exportar todas inclui as arquivadas',len(data['sheets']))
    pg.locator('#arch summary').click();pg.locator('[data-unarc="La1"]').click();pg.wait_for_timeout(1200)
    ok(pg.locator('#arch').count()==0 and pg.locator('#list [data-arc]').count()==3,f'[{lang}] desarquivar devolve à lista')
    c.close()
  ok(not errs,'sem erros de página',errs[:2]);b.close()
# atalhos de aba na ficha
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-lang','en')")
  pg.goto(B+'ficha.html#build');pg.wait_for_timeout(2000);pg.locator('body').click(position={'x':5,'y':5})
  pg.keyboard.press('3');pg.wait_for_timeout(500);ok(pg.evaluate('location.hash')=='#gear','ficha: tecla 3 abre Equipamento',pg.evaluate('location.hash'))
  pg.goto(B+'ficha.html#build');pg.wait_for_timeout(1500);pg.locator('#nm').first.focus()
  pg.keyboard.press('2');pg.wait_for_timeout(400);ok(pg.evaluate('location.hash')=='#build' and '2' in pg.locator('#nm').first.input_value(),'ficha: digitar num campo não troca de aba',pg.evaluate('location.hash'))
  ok(not errs,'ficha sem erros de página',errs[:2]);b.close()
# rolador com dados fixos: sucessos, 10 vale 2 abaixo de 10, cada 1 tira um sucesso, Falha Catastrófica
with sync_playwright() as p:
  b=p.chromium.launch();errs=[]
  for lang in ['pt','en']:
    pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')")
    pg.emulate_media(reduced_motion='reduce')
    pg.goto(B+'index.html#/compendio/rolador');pg.wait_for_selector('#rf',timeout=15000)
    def roll(dice,dif,meta,det=0):
      pg.evaluate("d=>{window.__d=d;crypto.getRandomValues=a=>{for(let i=0;i<a.length;i++)a[i]=(window.__d[i]||1)-1;return a}}",dice)
      pg.fill('#pool',str(len(dice)));pg.fill('#meta',str(meta));pg.fill('#esp','0');pg.fill('#det',str(det))
      pg.locator(f'#difs [data-d="{dif}"]').click();pg.locator('#rf button[type=submit]').click();pg.wait_for_timeout(300)
      return int(pg.locator('#res p b').first.text_content()),pg.locator('#res .verdict').text_content()
    n,v=roll([10,6,1],6,2);ok(n==2,f'[{lang}] rolador: 10 vale 2, 1 tira um (10,6,1 vs 6 = 2)',(n,v))
    n,v=roll([10,10,1],10,1);ok(n==1,f'[{lang}] rolador: na dificuldade 10 o 10 vale 1',(n,v))
    n,v=roll([1,2,3],6,1);ok('Catastr' in v,f'[{lang}] rolador: sem sucesso e com 1 é Falha Catastrófica',v)
    n,v=roll([2,3,4],6,1);ok('Catastr' not in v and n==0,f'[{lang}] rolador: sem sucesso e sem 1 não é catastrófica',(n,v))
    pg.close()
  ok(not errs,'rolador sem erros',errs[:2]);b.close()
# ícone da aba com o símbolo do Caminho; setas no rolador
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto(B+'robots.txt');pg.evaluate("""()=>{localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-site-sheets',JSON.stringify({Lx1:{name:'Klein',path:'Fool',seq:9,seqName:'',tier:'Low Sequence',sum:{},data:{name:'Klein',path:'Fool',tier:'Low Sequence'},v:1,rev:0,created:1,updated:2}}))}""")
  pg.goto(B+'index.html#/ficha/Lx1');pg.wait_for_timeout(3000)
  ok(pg.evaluate("document.querySelector('link[rel=icon]').href").startswith('data:image/svg'),'ícone da aba vira o símbolo do Caminho na ficha')
  pg.goto(B+'index.html#/fichas');pg.wait_for_timeout(1500);ok(pg.evaluate("document.querySelector('link[rel=icon]').getAttribute('href')")=='favicon.svg','ícone volta ao padrão fora da ficha')
  pg.goto(B+'index.html#/compendio/rolador');pg.wait_for_selector('#difs [data-d="6"]',timeout=15000)
  pg.locator('#difs [data-d="6"]').click();pg.keyboard.press('ArrowRight');pg.wait_for_timeout(200)
  ok(pg.locator('#difs [data-d="7"]').get_attribute('aria-pressed')=='true','rolador: seta muda a dificuldade')
  ok(not errs,'sem erros de página',errs[:2]);b.close()
