"""Fluxos críticos com asserções. Imprime PASS/FAIL por fluxo e grava flows.json."""
import asyncio,json,os
from playwright.async_api import async_playwright
B='http://127.0.0.1:8790/'
R=[]
def ok(name,cond,info=''):R.append({'flow':name,'pass':bool(cond),'info':str(info)[:300]});print('PASS' if cond else 'FAIL',name,str(info)[:160],flush=True)
async def clk(p,a):
  await p.evaluate("a=>document.querySelector('[data-act=\"'+a+'\"]').click()",a);await p.wait_for_timeout(200)
async def setst(p,st,lang='pt'):
  await p.goto(B+'robots.txt');await p.evaluate(f"localStorage.clear();localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-tarot-seen','1');"+(f"localStorage.setItem('bm-sheet-v1',JSON.stringify({json.dumps(st)}))" if st else ''))
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch();ctx=await b.new_context(viewport={'width':1200,'height':900});p=await ctx.new_page()
    errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
    # 1. criação guiada até "Criar ficha"
    await setst(p,None);await p.goto(B+'index.html#/criar');await p.wait_for_timeout(3000)
    for i in range(14):
      if await p.locator('main button:has-text("Curioso")').count():await p.locator('main button:has-text("Curioso")').first.click();await p.wait_for_timeout(300)
      btn=p.locator('main button:has-text("Próximo"), main button:has-text("Criar ficha")')
      if not await btn.count():break
      for _t in range(4):
        try:await p.locator('main button:has-text("Próximo"), main button:has-text("Criar ficha")').last.click(timeout=8000);break
        except Exception:await p.wait_for_timeout(700)
      await p.wait_for_timeout(2500)
    n=await p.evaluate("Object.keys(JSON.parse(localStorage.getItem('bm-site-sheets')||'{}')).length")
    ok('criação guiada: cria a ficha',n==1 and '#/ficha/' in p.url,p.url)
    # 2. ficha: drink first potion
    await setst(p,{'name':'F','tier':'Low Sequence','path':'Fool','det':3,'detT':3})
    await p.goto(B+'ficha.html?pt#play');await p.wait_for_timeout(2000)
    seq0=await p.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1')).gain||0")
    d=p.locator('[data-act="drink"]')
    if await d.count():
      await d.click();await p.wait_for_timeout(500)
      if await p.locator('#d_gm').count():await p.check('#d_gm')
      go=p.locator('#ovc button.pri').first
      if await go.count():await go.click();await p.wait_for_timeout(800)
    st=await p.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    ok('ficha: beber a próxima poção',(st.get('gain') or 0)==seq0+1,f"gain {seq0}->{st.get('gain')}")
    # 3. roll
    await p.goto(B+'ficha.html?pt#play');await p.wait_for_timeout(1500)
    await clk(p,'roll');await p.wait_for_timeout(400)
    out=await p.locator('#out').inner_text()
    ok('ficha: rolagem comum',('sucesso' in out.lower()) or ('falha' in out.lower()),out[:80])
    # 4. export/import roundtrip
    S=await p.evaluate("localStorage.getItem('bm-sheet-v1')")
    await p.goto(B+"ficha.html?pt#build");await p.wait_for_timeout(1500)
    await clk(p,'export');await p.wait_for_timeout(400)
    code=await p.locator('#ovc textarea').input_value()
    await clk(p,'close') if await p.locator('#ovc [data-act="close"]').count() else await p.keyboard.press('Escape')
    await p.evaluate("const s=JSON.parse(localStorage.getItem('bm-sheet-v1'));s.name='CHANGED';localStorage.setItem('bm-sheet-v1',JSON.stringify(s))")
    await p.goto(B+'ficha.html?pt#build');await p.wait_for_timeout(1500)
    await clk(p,'import');await p.wait_for_timeout(300);await p.fill('#imp',code);await clk(p,'doimp');await p.wait_for_timeout(800)
    S2=await p.evaluate("localStorage.getItem('bm-sheet-v1')")
    a=json.loads(code);c=json.loads(S2)
    diff=[k for k in a if k not in('log','_id','prev') and json.dumps(a[k],sort_keys=True)!=json.dumps(c.get(k),sort_keys=True)]
    ok('ficha: exportar e importar sem perda',not diff,f'campos diferentes: {diff[:8]}')
    # 5. pathway switch at 4
    await setst(p,{'name':'P','tier':'High Sequence','path':'Sun','det':9,'detT':9})
    await p.goto(B+'ficha.html?pt#play');await p.wait_for_timeout(1500)
    await p.check('#pmc');await clk(p,'perm');await p.wait_for_timeout(500)
    st=await p.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    ok('ficha: troca de caminho',st['path']!='Sun' and len(st['perm'])==1,st['path'])
    # 6. interlude
    await clk(p,'interlude');await p.wait_for_timeout(400)
    await clk(p,'doint');await p.wait_for_timeout(800)
    st=await p.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    ok('ficha: Interlúdio',(st.get('sess') or 1)>=2 and len(st.get('jr') or [])>=1,f"sess {st.get('sess')}")
    # 7. XSS: payload in name, notes, journal, npc, inventory
    pay='<img src=x onerror="window.__x=(window.__x||0)+1">'
    await setst(p,{'name':pay,'player':pay,'who':pay,'want':pay,'notes':pay,'bonds':pay,'der':pay,'gear':pay,'clues':pay,'jr':[{'t':pay,'x':pay}],'npc':[{'n':pay,'d':pay}],'inv':[{'n':pay,'q':1}],'art':[{'n':pay,'g':3,'d':pay}],'log':[pay],'adv':[{'n':pay,'c':1}],'tier':'Low Sequence','path':'Fool'})
    hits=0
    for t in ['build','play','gear','mystic','journal','print']:
      await p.goto(B+f'ficha.html?pt#{t}');await p.wait_for_timeout(1200);hits+=await p.evaluate("window.__x||0")
    ok('segurança: XSS nos campos da ficha',hits==0,f'{hits} execuções')
    await p.goto(B+'robots.txt')
    await p.evaluate("localStorage.setItem('bm-site-sheets',JSON.stringify({Lx:{name:'"+pay.replace('"','\\"')+"',path:'Fool',seq:9,data:{name:'"+pay.replace('"','\\"')+"'},created:1,updated:1}}))")
    hits=0
    for r in ['#/fichas','#/','#/perfil','#/campanhas']:
      await p.goto(B+'index.html'+r);await p.wait_for_timeout(1500);hits+=await p.evaluate("window.__x||0")
    ok('segurança: XSS na lista de fichas do site',hits==0,f'{hits} execuções')
    # 8. offline after first visit
    await setst(p,{'name':'Off','tier':'Low Sequence','path':'Fool'})
    await p.goto(B+'index.html#/');await p.wait_for_timeout(2500);await p.goto(B+'ficha.html?pt#play');await p.wait_for_timeout(2500)
    await ctx.set_offline(True)
    try:
      await p.goto(B+'ficha.html?pt#play');await p.wait_for_timeout(2500);t=await p.locator('#vplay').inner_text();ok('offline: ficha abre sem rede',len(t)>300,len(t))
    except Exception as e: ok('offline: ficha abre sem rede',False,e)
    try:
      await p.goto(B+'index.html#/fichas');await p.wait_for_timeout(2500);t=await p.locator('main').inner_text();ok('offline: site abre sem rede',len(t)>200,len(t))
    except Exception as e: ok('offline: site abre sem rede',False,e)
    await ctx.set_offline(False)
    # 9. language switch keeps data
    await setst(p,{'name':'Lang','tier':'Low Sequence','path':'Fool','det':4})
    await p.goto(B+'ficha.html?pt#build');await p.wait_for_timeout(1500)
    btn=p.locator('button:has-text("EN")').first
    if await btn.count():await btn.click();await p.wait_for_timeout(1200)
    st=await p.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    ok('i18n: trocar idioma não perde dados',st.get('name')=='Lang' and st.get('det')==4,st.get('name'))
    # 10. old-domain move: receive side tested in t_move; check move.js present
    ok('sem erros de página nos fluxos',not errs,errs[:3])
    await b.close()
  json.dump(R,open(os.path.join(os.path.dirname(__file__),'flows.json'),'w'),ensure_ascii=False,indent=1)
asyncio.run(main())
