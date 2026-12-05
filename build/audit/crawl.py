"""Varredura: console, overflow, axe, alvos de toque, vazamento de idioma e peso, por rota x idioma x viewport."""
import asyncio,json,re,sys,os
from playwright.async_api import async_playwright
B='http://127.0.0.1:8790/'
AXE=open(os.path.join(os.path.dirname(__file__),'node_modules/axe-core/axe.min.js')).read()
SITE=['#/','#/criar','#/fichas','#/campanhas','#/compendio','#/compendio/caminhos','#/compendio/caminhos/fool','#/compendio/cartas','#/compendio/comparar','#/compendio/gerador','#/compendio/rolador','#/sobre','#/privacidade','#/creditos','#/perfil','#/conta','#/entrar','#/faq','#/guia','#/guia/perda','#/glossario','#/erratas','#/versao','#/compendio/tabelas','#/compendio/escudo','#/novidades']
FICHA=['build','play','gear','mystic','journal','print']
SHEET={'name':'Audit','player':'P','who':'w','tier':'High Sequence','path':'Fool','det':8,'detT':8,'arch1':'Curious','perm':[{'from':'Fool','to':'Door','at':4,'ok':True,'c':True}],'log':['Roll: 1 2 3 vs 6 → 0 (Failure)']}
EN_W=re.compile(r"\b(the|and|you|your|with|this|that|roll|rolls|sheet|pathway|Sequence|Spirituality|Integrity|Determination|damage|choose|from|for|is|are|not|no)\b")
PT_W=re.compile(r"\b(você|não|seu|sua|ficha|caminho|rolagem|dano|escolha|para|com|uma|um|dos|das|é|são|Sequência|Espiritualidade|Integridade|Determinação)\b",re.I)
JS_TEXT=r"""()=>{const out=[];const it=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,{acceptNode:n=>{const p=n.parentElement;if(!p||/SCRIPT|STYLE|NOSCRIPT|TEXTAREA/.test(p.tagName))return 2;const s=getComputedStyle(p);if(s.display==='none'||s.visibility==='hidden')return 2;return 1}});let x;while(x=it.nextNode()){const t=x.nodeValue.replace(/\s+/g,' ').trim();if(t.length>2&&/[A-Za-zÀ-ú]{3}/.test(t))out.push(t)}return out}"""
JS_TAP=r"""()=>{let small=0,tot=0,ex=[];document.querySelectorAll('a,button,input,select,textarea,[role=button],summary,label[for]').forEach(e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);if(!r.width||s.visibility==='hidden'||s.display==='none')return;if(e.closest('p,li')&&e.tagName==='A')return;tot++;if(r.width<24||r.height<24){small++;if(ex.length<6)ex.push((e.tagName+' '+(e.getAttribute('aria-label')||e.textContent||'').trim().slice(0,30)+' '+Math.round(r.width)+'x'+Math.round(r.height)))}});return {small,tot,ex}}"""
# v18: só conta estouro que a pessoa vê — rolagem horizontal real, ou conteúdo visível cortado além da tela.
# Decoração aria-hidden recortada (relógio do cabeçalho) não conta.
JS_OVF=r"""()=>{const d=document.documentElement;const w=d.clientWidth;const vis=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.right>w+1&&!e.closest('[aria-hidden=true],svg,canvas,[style*=overflow],.tw,.log')});const over=Math.max(d.scrollWidth-w,vis.length?Math.round(Math.max(...vis.map(e=>e.getBoundingClientRect().right))-w):0);let culprits=[];if(over>1){document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>w+1&&culprits.length<5&&!e.closest('[style*=overflow],.tw,.log'))culprits.push(e.tagName+'.'+(e.className||'').toString().slice(0,30)+' '+Math.round(r.right))})}return {over,culprits}}"""
async def visit(p,url,lang,errs):
  errs.clear()
  await p.goto(url);await p.wait_for_timeout(1300)
async def main():
  out=[];sel=sys.argv[1:] or ['site','ficha']
  async with async_playwright() as pw:
    b=await pw.chromium.launch()
    for vw,vh in [(360,740),(1440,900)]:
      ctx=await b.new_context(viewport={'width':vw,'height':vh});p=await ctx.new_page()
      errs=[];p.on('pageerror',lambda e:errs.append('pageerror: '+str(e)[:200]));p.on('console',lambda m:m.type=='error' and errs.append('console: '+m.text[:200]))
      await p.goto(B+'robots.txt')
      for lang in ['pt','en']:
        await p.evaluate(f"localStorage.setItem('bm-lang','{lang}');localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-tarot-seen','1');localStorage.setItem('bm-sheet-v1',JSON.stringify({json.dumps(SHEET)}))")
        targets=([('site',B+'index.html'+r) for r in SITE] if 'site' in sel else [])+([('ficha',B+f'ficha.html?{lang}#'+t) for t in FICHA] if 'ficha' in sel else [])+([('discord',B+'discord/')] if 'site' in sel else [])
        for kind,url in targets:
          errs.clear()
          try:
            await p.goto(url,wait_until='load');await p.wait_for_timeout(1500)
            if kind=='ficha':await p.wait_for_function("()=>[...document.querySelectorAll('main section')].some(s=>!s.hidden&&s.innerText.length>200)",timeout=15000)
          except Exception as e: errs.append('nav: '+str(e)[:100])
          r={'kind':kind,'url':url.replace(B,'/'),'lang':lang,'vw':vw}
          r['ovf']=await p.evaluate(JS_OVF)
          r['tap']=await p.evaluate(JS_TAP)
          await p.add_script_tag(content=AXE)
          ax=await p.evaluate("async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return r.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,ex:v.nodes.slice(0,2).map(n=>n.target.join(' ')+' :: '+(n.failureSummary||'').slice(0,120))}))}")
          r['axe']=ax
          txt=await p.evaluate(JS_TEXT)
          if lang=='pt': r['leak']=[t[:140] for t in txt if len(EN_W.findall(t))>=2 and len(PT_W.findall(t))==0][:40]
          else: r['leak']=[t[:140] for t in txt if len(PT_W.findall(t))>=2 and len(EN_W.findall(t))==0][:40]
          r['errs']=list(errs)
          r['title']=await p.title();r['textlen']=await p.evaluate('document.body.innerText.length')
          out.append(r);print(vw,lang,r['url'][:40],'ovf',r['ovf']['over'],'axe',sum(1 for v in ax if v['impact'] in('serious','critical')),'leak',len(r['leak']),'err',len(errs),flush=True)
      await ctx.close()
    await b.close()
  json.dump(out,open(os.path.join(os.path.dirname(__file__),'crawl_'+'_'.join(sel)+'.json'),'w'),ensure_ascii=False,indent=1)
asyncio.run(main())
