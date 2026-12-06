"""bm-v72: nenhum texto abaixo de 9 pt (12 px) na impressão da ficha."""
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
ok=lambda c,m,x='':print('PASS' if c else 'FAIL',m,x)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1000,'height':1300})
  pg.goto(B+'robots.txt');pg.evaluate("localStorage.clear();localStorage.setItem('bm-sheet-lang','pt');localStorage.setItem('bm-sheet-v1',JSON.stringify({sv:2,name:'Caio',path:'Sun',tier:'Mid Sequence',inv:[{n:'Revólver',q:1}],jr:[{t:'Sessão 1',x:'Texto'}]}))")
  pg.goto(B+'ficha.html#print');pg.wait_for_timeout(2000);pg.emulate_media(media='print');pg.wait_for_timeout(300)
  small=pg.evaluate("""(()=>{const out=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(!n.textContent.trim())continue;const e=n.parentElement;const cs=getComputedStyle(e);if(cs.display==='none'||cs.visibility==='hidden'||!e.getClientRects().length)continue;const fs=parseFloat(cs.fontSize);if(fs<11.99)out.push(fs+'px '+e.tagName+'.'+e.className+': '+n.textContent.trim().slice(0,30))}return out})()""")
  ok(not small,'impressão sem texto menor que 9 pt',small[:5]);b.close()
