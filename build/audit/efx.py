"""Ganhos de atributo das habilidades aplicados na ficha: valores, migração do “extra”, desligar, vários caminhos, PT."""
import asyncio,json,os,re
from playwright.async_api import async_playwright
B='http://127.0.0.1:8790/'
R=[]
def ok(n,c,i=''):R.append({'flow':n,'pass':bool(c),'info':str(i)[:300]});print('PASS' if c else 'FAIL',n,str(i)[:200],flush=True)
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch();p=await b.new_page(viewport={'width':1300,'height':900});errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
    async def load(st,lang='en',tab='build'):
      await p.goto(B+'robots.txt');await p.evaluate(f"localStorage.setItem('bm-sheet-lang','{lang}');localStorage.setItem('bm-sheet-v1',JSON.stringify({json.dumps(st)}))")
      await p.goto(B+f'ficha.html?{lang}#{tab}');await p.wait_for_timeout(1500)
    async def fin(a):
      return await p.evaluate("a=>{const rows=[...document.querySelectorAll('#vbuild .row.sm')];const i=[...document.querySelectorAll('#vbuild .row .n')].findIndex(x=>x.textContent.trim().startsWith(a));const r=document.querySelectorAll('#vbuild .row')[i+1];return r?r.querySelector('.v b').textContent:null}",a)
    await load({'name':'A','tier':'Low Sequence','path':'Fool','sv':2})
    ok('Vidente: Percepção 1 + habilidade 1 = 2',await fin('Perception')=='2',await fin('Perception'))
    await load({'name':'B','tier':'Mid Sequence','buy':1,'path':'Fool','sv':2})
    v={a:await fin(a) for a in ['Perception','Dexterity','Appearance','Manipulation']}
    ok('Sem Face, Seq. 6: Percepção 4, Destreza 2, Aparência 2, Manipulação 4',v=={'Perception':'4','Dexterity':'2','Appearance':'2','Manipulation':'4'},v)
    card=await p.locator('.card:has(h2:text("Attribute gains from abilities"))').inner_text()
    ok('card lista os 4 ganhos',card.count('Fool Pathway')==4,card[:300].replace('\n',' | '))
    await p.uncheck('[data-efx="Fool-8-Dexterity"]');await p.wait_for_timeout(300)
    ok('desligar um ganho tira o ponto',await fin('Dexterity')=='1')
    # migração: ficha antiga (sem sv) com o ganho somado à mão
    await load({'name':'Old','tier':'Low Sequence','path':'Fool','ex':{'Perception':1}})
    ok('ficha antiga: sem contagem dupla enquanto não decide',await fin('Perception')=='2',await fin('Perception'))
    ok('ficha antiga: pergunta antes de mexer',await p.locator('[data-act="efxconv"]').count()==1)
    await p.click('[data-act="efxconv"]');await p.wait_for_timeout(400)
    st=await p.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    ok('converter: extra vira automático, valor igual',await fin('Perception')=='2' and (st.get('ex') or {}).get('Perception',0)==0 and st.get('sv')==2,(await fin('Perception'),st.get('ex'),st.get('sv')))
    await load({'name':'Old2','tier':'Low Sequence','path':'Fool','ex':{'Perception':1}})
    await p.click('[data-act="efxkeep"]');await p.wait_for_timeout(400)
    st=await p.evaluate("JSON.parse(localStorage.getItem('bm-sheet-v1'))")
    ok('manter: extra fica e o automático desliga',await fin('Perception')=='2' and st['ex']['Perception']==1 and st['efxOff'].get('Fool-9-Perception'),st.get('efxOff'))
    # vários caminhos: Tolo até Seq. 5 e Porta a partir da 4 (troca pela poção) → Aprendiz (Porta 9) não conta
    await load({'name':'M','tier':'High Sequence','path':'Door','sv':2,'perm':[{'from':'Fool','to':'Door','at':4,'ok':True,'dr':True}]})
    keys=await p.eval_on_selector_all('[data-efx]','e=>e.map(x=>x.dataset.efx)')
    ok('vários caminhos: só os ganhos das Sequências bebidas',set(keys)=={'Fool-9-Perception','Fool-8-Dexterity','Fool-6-Appearance','Fool-6-Manipulation'},keys)
    await load({'name':'V','tier':'Mid Sequence','path':'Visionary','sv':2})
    rv=await p.locator('.card:has(h2:text("Attribute gains from abilities")) details').count()
    ok('Visionário: ganhos que repetem o aumento automático ficam em “Não somados”',rv==1)
    # PT
    await load({'name':'B','tier':'Mid Sequence','buy':1,'path':'Fool','sv':2,'ex':{}},'pt')
    t=await p.locator('.card:has(h2:text-matches("Ganhos de atributo"))').inner_text()
    EN=re.compile(r'\b(the|and|your|Sequence|Pathway|abilities|Untick|Attribute)\b')
    leak=[l for l in t.split('\n') if EN.search(l)]
    ok('PT sem inglês no card',not leak,leak[:3])
    ok('sem erros de página',not errs,errs[:3])
    await b.close()
  json.dump(R,open(os.path.join(os.path.dirname(__file__),'efx.json'),'w'),ensure_ascii=False,indent=1)
asyncio.run(main())
