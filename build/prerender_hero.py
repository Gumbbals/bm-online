# Pré-renderiza o texto do herói da página inicial (PT e EN) dentro do index.html, para o maior elemento
# aparecer no primeiro quadro, sem esperar os módulos JS. O app troca pelo mesmo conteúdo depois.
import re,os,html
W=os.path.join(os.path.dirname(__file__),'..','www')
u=open(os.path.join(W,'js','util.js'),encoding='utf8').read()
def grab(start):
  i=u.index('home:{',start);o={}
  for k in ['eyebrow','title','lead','cta1','cta2','cta3','guide','intro','introL']:
    m=re.compile(k+r":'((?:[^'\\]|\\.)*)'").search(u,i);o[k]=m.group(1).replace("\\'","'")
  return o,i
pt,i=grab(0);en,_=grab(i+10)
e=lambda x:html.escape(x,quote=True)
import math
def jn(x):
  return str(int(x)) if float(x).is_integer() else repr(x)
a0=open(os.path.join(W,'js','app.js'),encoding='utf8').read()
i0=a0.index('innerHTML=`<svg viewBox="0 0 100 100"')+len('innerHTML=`');i1=a0.index('`',i0)
SVG=a0[i0:i1]
ticks=''.join(f'<line x1="{jn(50+(30.5 if i%5 else 29)*math.cos(i*math.pi/30))}" y1="{jn(50+(30.5 if i%5 else 29)*math.sin(i*math.pi/30))}" x2="{jn(50+32*math.cos(i*math.pi/30))}" y2="{jn(50+32*math.sin(i*math.pi/30))}" stroke="currentColor" stroke-width="{jn(.25 if i%5 else .5)}"/>' for i in range(60))
rom=''.join(f'<text x="{jn(50+25*math.cos(-math.pi/2+i*math.pi/6))}" y="{jn(50+25*math.sin(-math.pi/2+i*math.pi/6)+1.4)}" text-anchor="middle" font-family="Cinzel,serif" font-size="3.6" fill="currentColor">{x}</text>' for i,x in enumerate(['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']))
SVG=SVG.replace('${ticks}',ticks).replace('${rom}',rom).replace('${ring}','')
assert '${' not in SVG,SVG[:200]
def hero(o):
  return (f'<div class="view in"><section class="hero"><div class="herot"><h1 data-title="B&amp;M Online"><span>{e(o["eyebrow"])}</span>{e(o["title"])}</h1><p class="lead">{e(o["lead"])}</p>'
          f'<div class="row" style="margin-top:26px"><a class="btn lg" href="#/criar">{e(o["cta1"])}</a><a class="btn ghost lg" href="#/fichas">{e(o["cta2"])}</a><a class="btn ghost lg" href="#/campanhas">{e(o["cta3"])}</a></div><p class="sm" style="margin-top:14px"><a href="#/guia">{e(o["guide"])}</a></p><p class="sm muted hintro">{e(o["intro"])} <a href="#/faq/beyonder">{e(o["introL"])}</a></p></div><div class="ring">'+SVG+'</div></section></div>')
import json
js=('<script>(function(){var h=location.hash;if(h&&h!=="#"&&h!=="#/")return;var L="en";try{var s=localStorage.getItem("bm-lang");'
    'L=s==="pt"||s==="en"?s:((navigator.language||"").toLowerCase().indexOf("pt")===0?"pt":"en")}catch(e){}'
    'document.getElementById("app").innerHTML=L==="pt"?'+json.dumps(hero(pt))+':'+json.dumps(hero(en))+'})()</script>')
p=os.path.join(W,'index.html');s=open(p,encoding='utf8').read()
s=re.sub(r'\n<script id="bm-hero">.*?</script>','',s,flags=re.S)
tag='<main id="app" class="wrap" tabindex="-1"></main>'
assert tag in s
s=s.replace(tag,tag+'\n'+js.replace('<script>','<script id="bm-hero">',1),1)
open(p,'w',encoding='utf8').write(s);print('hero ok',len(js))
