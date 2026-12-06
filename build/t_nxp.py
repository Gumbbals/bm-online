import asyncio,json,sys
from playwright.async_api import async_playwright
B='http://127.0.0.1:8790/'
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch();p=await b.new_page(viewport={'width':1200,'height':900});errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
    for lang in ['en','pt']:
      # Death pathway, Sequence 5 (Mid Sequence tier sp3+buy2 => pts5 => seq5), digested
      st={'name':'INRI','tier':'Mid Sequence','buy':2,'path':'Death','det':6,'detT':6,'dig':100,'rev':{'Darkness-4':True}}
      await p.goto(B+'robots.txt');await p.evaluate(f"localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({json.dumps(st)}))")
      await p.goto(B+f'ficha.html?{lang}#play');await p.wait_for_timeout(1500)
      card=p.locator('.card:has([data-act="drink"])')
      print(lang,'opts',await p.locator('#nxp option').all_inner_texts())
      await p.select_option('#nxp','Darkness');await p.wait_for_timeout(400)
      t=(await card.inner_text()).replace('\n',' | ');i=t.find('NEXT POTION' if lang=='en' else 'PRÓXIMA');print(lang,'adv:',t[max(0,t.find('|',i-400)):i+160])
      await p.evaluate("document.querySelector('[data-act=drink]').click()");await p.wait_for_timeout(400)
      print(lang,'dlg:',(await p.locator('#ovc').inner_text()).replace('\n',' | ')[:500])
      await p.evaluate("const g=document.getElementById('d_gm');if(g&&!g.checked){g.checked=true;g.dispatchEvent(new Event('change',{bubbles:true}))};document.querySelector('[data-act=dodrink]').click()");await p.wait_for_timeout(800)
      print(lang,'res:',(await p.locator('#ovc').inner_text()).replace('\n',' | ')[:500])
      s=await p.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");print(lang,'state',s['path'],s.get('perm'),s.get('trans'),s.get('gain'))
      await p.goto(B+f'ficha.html?{lang}#play');await p.wait_for_timeout(1200)
      print(lang,'seal',(await p.locator('#seal').inner_text()).replace('\n',' | '))
      await p.evaluate("document.querySelector('[data-act=undodrink]').click()");await p.wait_for_timeout(600)
      s=await p.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))");print(lang,'after undo',s['path'],s.get('perm'),s.get('trans'),s.get('gain'))
    print('errs',errs);await b.close()
asyncio.run(main())
