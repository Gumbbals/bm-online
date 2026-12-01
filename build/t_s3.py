import asyncio,json
from playwright.async_api import async_playwright
B='http://127.0.0.1:8790/'
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch();p=await b.new_page(viewport={'width':1200,'height':900});errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
    async def load(st,h,lang='en'):
      await p.goto(B+'robots.txt');await p.evaluate(f"localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({json.dumps(st)}))")
      await p.goto(B+f'ficha.html?{lang}#{h}');await p.wait_for_timeout(1200)
    for path,buy in [('Fool',0),('Fool',1),('Fool',2),('Sun',0),('Sun',1),('Wheel of Fortune',1)]:
      st={'name':'T','tier':'High Sequence','buy':buy,'path':path,'det':9,'detT':9}
      await load(st,'build')
      mc=p.locator('.card:has(h2:text("Multiple pathways"))')
      has=await mc.count()
      add=await p.locator('[data-act="pmadd"]').count()
      first=''
      if add:
        await p.evaluate("document.querySelector('[data-act=pmadd]').click()");await p.wait_for_timeout(300)
        first=await p.locator('#pm0a option').all_inner_texts()
      await load(st,'play')
      pc=await p.locator('[data-act="perm"]').count()
      print(path,'seq',4-buy,'| multi card',has,'| add',add,'| switch-at options',first,'| play switch btn',pc)
    await load({'name':'T','tier':'High Sequence','buy':1,'path':'Fool','det':9,'detT':9},'build','pt')
    print('PT',(await p.locator('.card:has(h2:text("Múltiplos caminhos"))').inner_text())[:420].replace('\n',' | '))
    print('errs',errs);await b.close()
asyncio.run(main())
