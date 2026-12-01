import asyncio,json
from playwright.async_api import async_playwright
B='http://127.0.0.1:8790/'
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch();c=await b.new_context(locale='en-US',viewport={'width':1200,'height':900});p=await c.new_page();errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
    await p.goto(B+'robots.txt');await p.evaluate("localStorage.clear();localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-sheet-lang','en');localStorage.setItem('bm-tarot-seen','1')")
    await p.goto(B+'index.html#/criar');await p.wait_for_timeout(3000)
    for i in range(14):
      if await p.locator('main button:has-text("Curioso")').count():await p.locator('main button:has-text("Curioso")').first.click();await p.wait_for_timeout(300)
      h=(await p.locator('main h2').all_inner_texts())[:1]
      if h and 'Revis' in h[0]:break
      await p.locator('main button:has-text("Próximo")').last.click();await p.wait_for_timeout(2500)
    fr=next((f for f in p.frames if 'ficha.html' in f.url),None)
    print('iframe lang', await fr.evaluate("document.documentElement.lang") if fr else None)
    print('chip:',(await p.locator('main .later, main .ok').first.inner_text()) if await p.locator('main .later, main .ok').count() else None)
    print('review:',[t for t in await p.locator('main .notice').all_inner_texts()][:3])
    print('errs',errs);await b.close()
asyncio.run(main())
