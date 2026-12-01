"""Varredura de inglês na ficha em PT: todas as abas, estados ricos e janelas abertas pelos botões não destrutivos."""
import json,re,sys
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8790/'
EN=set('the and of your you with roll rolls points point each when while this that from into after before must may can cannot only once per round scene session sheet ability abilities attribute success successes failure difficulty dice die bonus spend gain lose none sequence pathway potion digestion spirituality integrity determination sanity penalty derangement rung loss control acting ritual ingredients drink switch choose pick add remove copy load save delete close open apply undo yes no level levels rank ranks extra free left right total target needed automatic automatically'.split())
ALLOW=set('Fool Door Error Sun Moon Abyss Hermit Paragon Justiciar Mother Tyrant Death Darkness Chained Demoness B&M Beyonders Mysteries Online Lord Discord PDF TTRPG Backlund Tingen Spirit Body Divinity Uniqueness'.split())
STATES=[{'name':'Ana','tier':'High Sequence','path':'Fool','gain':2,'det':6,'detT':4,'san':3,'dig':40,'trans':2,'perm':[{'from':'Fool','to':'Door','at':3,'ok':True,'c':True}],'log':['Roll: 1 2 3 vs 6 → 0 (Failure)'],'dmg':['B','L',0,0,0,0,0,0,0,0]},
        {'name':'Bia','tier':'Low Sequence','path':'Sun','gain':1,'acting':True,'rung':2,'exh':1},
        {'name':'Caio','tier':'Beyond the Sequences','path':'Death','gain':0,'goo':False}]
def words(t):return re.findall(r"[A-Za-z][A-Za-z'’-]+",t)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':900});hits={};errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  def scan(where):
    txt=pg.evaluate("""(()=>{const out=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const e=n.parentElement;if(!e||e.closest('script,style,[data-noi18n],textarea,option:not(:checked)'))continue;const s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden')continue;const t=n.textContent.trim();if(t.length>2)out.push(t)}
      document.querySelectorAll('[aria-label],[title],[placeholder]').forEach(e=>['aria-label','title','placeholder'].forEach(a=>{const v=e.getAttribute(a);if(v)out.push(v)}));return out})()""")
    for t in txt:
      ws=[w for w in words(t) if w not in ALLOW];en=[w for w in ws if w.lower() in EN]
      if len(en)>=2 or (len(ws)<=3 and en and len(ws)==len(en)):hits.setdefault(t[:140],where)
  for i,st in enumerate(STATES):
    pg.goto(B+'robots.txt');pg.evaluate(f"localStorage.clear();localStorage.setItem('bm-sheet-lang','pt');localStorage.setItem('bm-sheet-v1',JSON.stringify({json.dumps(dict(sv=2,**st))}))")
    for tab in ['build','play','gear','mystic','journal','print']:
      pg.goto(B+f'ficha.html#{tab}');pg.wait_for_timeout(3000 if tab=='build' else 900);scan(f's{i}#{tab}')
      if tab in('play','mystic','build'):
        acts=pg.eval_on_selector_all('main button[data-act]','e=>[...new Set(e.map(b=>b.dataset.act))]')
        for a in acts:
          if re.search(r'del|reset|undo|clear|kill|imp|wipe|perm|goo|drink|ascend|inter|roll|copy|book|ex$',a):continue
          try:
            pg.click(f'main button[data-act="{a}"]',timeout=1500);pg.wait_for_timeout(250)
            if pg.evaluate("document.getElementById('ov').classList.contains('on')"):scan(f's{i}#{tab} dlg:{a}');pg.keyboard.press('Escape')
          except Exception:pass
  b.close()
for t,w in sorted(hits.items(),key=lambda x:x[1]):print(w,'|',t)
print('TOTAL',len(hits),'errs',errs[:2])
