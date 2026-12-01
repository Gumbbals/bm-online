import asyncio,json
from playwright.async_api import async_playwright
JS="""()=>{const e=document.activeElement;if(!e||e===document.body)return null;const s=getComputedStyle(e);const vis=(s.outlineStyle!=='none'&&parseFloat(s.outlineWidth)>0)||(s.boxShadow&&s.boxShadow!=='none');return [e.tagName,(e.getAttribute('aria-label')||e.textContent||'').trim().slice(0,25),vis]}"""
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch();p=await b.new_page(viewport={'width':1200,'height':900});res={}
    await p.goto('http://127.0.0.1:8790/robots.txt');await p.evaluate("localStorage.setItem('bm-lang','pt');localStorage.setItem('bm-sheet-lang','pt');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-sheet-v1',JSON.stringify({name:'K',tier:'Low Sequence',path:'Fool',det:3,detT:3}))")
    for u in ['index.html#/','index.html#/criar','index.html#/compendio','ficha.html?pt#build','ficha.html?pt#play']:
      await p.goto('http://127.0.0.1:8790/'+u);await p.wait_for_timeout(2500)
      seen=[];
      for i in range(40):
        await p.keyboard.press('Tab');r=await p.evaluate(JS)
        if r:seen.append(r)
      vis=sum(1 for r in seen if r[2]);res[u]=(len(seen),vis,[r for r in seen if not r[2]][:4])
      print(u,'focused',len(seen),'visible focus',vis,[r for r in seen if not r[2]][:3])
    # dialog trap: open drink overlay with keyboard?
    await b.close()
asyncio.run(main())
