"""Nuvem (Firebase falso), conflito entre abas, lixeira local e na nuvem, migração de registros antigos."""
import asyncio,json,os,sys
from playwright.async_api import async_playwright
B='http://127.0.0.1:8790/'
R=[]
def ok(n,c,i=''):R.append({'flow':n,'pass':bool(c),'info':str(i)[:300]});print('PASS' if c else 'FAIL',n,str(i)[:200],flush=True)
INIT="window.BM_FIREBASE_MODULE='/__test/fakefb.js';"
async def frame_name(p,v):
  fr=None
  for _ in range(40):
    fr=next((f for f in p.frames if 'ficha.html' in f.url),None)
    if fr:
      try:
        if await fr.locator('#nm').count() and await fr.evaluate("()=>!!(window.S||{}).attr && document.documentElement.dataset.ready!==undefined || document.querySelector('#nm').value!==''"):break
      except Exception:pass
    await p.wait_for_timeout(250)
  await fr.fill('#nm',v)
async def sheet_ready(p,ms=20000,named=True):
  # a aba só conta como aberta quando o iframe da ficha montou e já mostra o nome guardado
  for _ in range(ms//250):
    fr=next((f for f in p.frames if 'ficha.html' in f.url),None)
    if fr:
      try:
        if await fr.locator('#nm').count() and (not named or await fr.evaluate("()=>document.querySelector('#nm').value!==''")):return True
      except Exception:pass
    await p.wait_for_timeout(250)
  return False
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch();ctx=await b.new_context(viewport={'width':1200,'height':900});await ctx.add_init_script(INIT)
    p=await ctx.new_page();errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
    await p.goto(B+'robots.txt');await p.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-sheet-lang','pt');localStorage.setItem('bm-tarot-seen','1')")
    # --- migração: registros locais antigos sem v/rev continuam abrindo e ganham versão ao salvar
    old={f'Lold{i}':{'name':f'Antiga {i}','path':['Fool','Sun','Moon','Death','Tyrant'][i%5],'seq':9-i%3,'seqName':'','tier':'Low Sequence','sum':{},'created':1,'updated':1+i,'data':{'name':f'Antiga {i}','tier':'Low Sequence','path':['Fool','Sun','Moon','Death','Tyrant'][i%5],'det':2,'notes':'n'*i}} for i in range(10)}
    await p.evaluate(f"localStorage.setItem('bm-site-sheets',JSON.stringify({json.dumps(old)}))")
    await p.goto(B+'index.html#/fichas');await p.wait_for_timeout(1500)
    n=await p.locator('#list .panel').count();ok('migração: 10 fichas antigas aparecem',n==10,n)
    await p.goto(B+'index.html#/ficha/Lold3');await p.wait_for_timeout(2500)
    await frame_name(p,'Antiga 3 editada');await p.wait_for_timeout(4000)
    rec=await p.evaluate("JSON.parse(localStorage.getItem('bm-site-sheets')).Lold3")
    ok('migração: ficha antiga salva ganha v e rev, sem perder campos',rec.get('v')==1 and (rec.get('rev') or 0)>=1 and rec['data'].get('notes')=='nnn' and rec['data'].get('name')=='Antiga 3 editada',{k:rec.get(k) for k in ['v','rev','name']}|{'dname':rec['data'].get('name'),'notes':rec['data'].get('notes')})
    # --- lixeira local
    await p.goto(B+'index.html#/fichas');await p.wait_for_timeout(1200)
    await p.locator('[data-del="Lold0"]').click();await p.locator('[data-delok="Lold0"]').click();await p.wait_for_timeout(800)
    n=await p.locator('#list .panel').count();tr=await p.locator('#trash').count()
    ok('lixeira local: excluir move para a lixeira',n==9 and tr==1,(n,tr))
    await p.locator('#trash summary').click();await p.locator('[data-rst="Lold0"]').click();await p.wait_for_timeout(800)
    ok('lixeira local: restaurar',await p.locator('#list .panel').count()==10)
    await p.locator('[data-del="Lold1"]').click();await p.locator('[data-delok="Lold1"]').click();await p.wait_for_timeout(600)
    await p.locator('#trash summary').click();await p.locator('[data-prg="Lold1"]').click();await p.locator('[data-prgok="Lold1"]').click();await p.wait_for_timeout(600)
    gone=await p.evaluate("!('Lold1' in JSON.parse(localStorage.getItem('bm-site-sheets')))")
    ok('lixeira local: excluir de vez',gone)
    await p.evaluate("const a=JSON.parse(localStorage.getItem('bm-site-sheets'));a.Lold2.trashed=Date.now()-31*864e5;localStorage.setItem('bm-site-sheets',JSON.stringify(a))")
    await p.reload()
    for _ in range(40):
      gone=await p.evaluate("!('Lold2' in JSON.parse(localStorage.getItem('bm-site-sheets')))")
      if gone:break
      await p.wait_for_timeout(250)
    ok('lixeira local: some sozinha depois de 30 dias',gone)
    # --- conflito entre duas abas (local)
    a=p;b2=await ctx.new_page();b2.on('pageerror',lambda e:errs.append(str(e)))
    await a.goto(B+'index.html#/ficha/Lold4');await b2.goto(B+'index.html#/ficha/Lold4');await sheet_ready(a);await sheet_ready(b2);await a.wait_for_timeout(800)
    await frame_name(a,'Versão A');await a.wait_for_timeout(4000)
    await frame_name(b2,'Versão B');await b2.wait_for_timeout(4000)
    cf=await b2.locator('#cf').count();rec=await b2.evaluate("JSON.parse(localStorage.getItem('bm-site-sheets')).Lold4")
    ok('conflito local: a 2ª aba avisa em vez de apagar a 1ª',cf==1 and rec['data']['name']=='Versão A',(cf,rec['data']['name']))
    await b2.locator('#cfk').click();await b2.wait_for_timeout(1500)
    all_=await b2.evaluate("Object.values(JSON.parse(localStorage.getItem('bm-site-sheets'))).map(o=>o.data&&o.data.name)")
    ok('conflito local: guardar como cópia mantém as duas versões','Versão A' in all_ and 'Versão B (cópia)' in all_,[x for x in all_ if x and 'Vers' in x])
    await b2.close()
    # --- nuvem (Firebase falso): login, criar, conflito, lixeira
    await p.goto(B+'index.html#/entrar');await p.wait_for_timeout(1500)
    await p.locator('#g').click();await p.wait_for_timeout(1500)
    ok('nuvem: entrar com Google (falso)',await p.evaluate("!!localStorage.getItem('FAKEAUTH')"),p.url)
    await p.goto(B+'index.html#/fichas');await p.wait_for_timeout(1500)
    await p.locator('#blank').click();await p.wait_for_timeout(2500)
    cid=p.url.split('#/ficha/')[-1]
    ok('nuvem: criar ficha na nuvem',not cid.startswith('L') and len(cid)>5,cid)
    b2=await ctx.new_page();await b2.goto(B+'index.html#/ficha/'+cid);await sheet_ready(p,named=False);await sheet_ready(b2,named=False);await b2.wait_for_timeout(1500)
    await frame_name(p,'Nuvem A');await p.wait_for_timeout(4000)
    await frame_name(b2,'Nuvem B');await b2.wait_for_timeout(4000)
    doc=await b2.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['sheets/{cid}']")
    ok('conflito na nuvem: avisa e não apaga',await b2.locator('#cf').count()==1 and doc['data']['name']=='Nuvem A',(doc.get('rev'),doc['data']['name']))
    await b2.locator('#cfo').click();await b2.wait_for_timeout(1500)
    doc=await b2.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['sheets/{cid}']")
    ok('conflito na nuvem: gravar por cima de propósito',doc['data']['name']=='Nuvem B' and await b2.locator('#cf').count()==0,(doc.get('rev'),doc['data']['name']))
    await b2.close()
    # --- fila offline: sem rede a gravação fica no aparelho e sobe quando a conexão volta
    await p.goto(B+'index.html#/fichas');await p.wait_for_timeout(1000)
    await p.goto(B+'index.html#/ficha/'+cid);await p.wait_for_timeout(2500)
    await ctx.set_offline(True)
    await frame_name(p,'Nuvem Offline');await p.wait_for_timeout(3500)
    stk=await p.locator('#st').get_attribute('data-k');q=await p.evaluate(f"!!localStorage.getItem('bm_q_{cid}')")
    doc=await p.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['sheets/{cid}']")
    ok('fila offline: sem rede guarda no aparelho e mostra o estado',stk=='queued' and q and doc['data']['name']!='Nuvem Offline',(stk,q,doc['data']['name']))
    await ctx.set_offline(False);await p.wait_for_timeout(2500)
    doc=await p.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['sheets/{cid}']");q=await p.evaluate(f"!!localStorage.getItem('bm_q_{cid}')")
    ok('fila offline: ao voltar a rede envia e limpa a fila',doc['data']['name']=='Nuvem Offline' and not q and await p.locator('#st').get_attribute('data-k')=='saved',(doc['data']['name'],q,await p.locator('#st').text_content(),await p.locator('#st').get_attribute('data-k')))
    await p.goto(B+'index.html#/fichas');await p.wait_for_timeout(1500)
    await p.locator(f'[data-del="{cid}"]').click();await p.locator(f'[data-delok="{cid}"]').click();await p.wait_for_timeout(1000)
    doc=await p.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['sheets/{cid}']")
    ok('lixeira na nuvem: excluir marca trashed e tira o link público',bool(doc and doc.get('trashed')) and doc.get('pub') is False,doc and doc.get('trashed'))
    await p.locator('#trash summary').click();await p.locator(f'[data-rst="{cid}"]').click();await p.wait_for_timeout(1000)
    doc=await p.evaluate(f"JSON.parse(localStorage.getItem('FAKEFB'))['sheets/{cid}']")
    ok('lixeira na nuvem: restaurar',doc and 'trashed' not in doc)
    ok('sem erros de página',not errs,errs[:3])
    await b.close()
  json.dump(R,open(os.path.join(os.path.dirname(__file__),'cloud.json'),'w'),ensure_ascii=False,indent=1)
asyncio.run(main())
