# Gera páginas estáticas e indexáveis do compêndio (22 Caminhos × PT/EN + índices) e o sitemap.
# O conteúdo vem de www/data/caminhos.json (o mesmo do compêndio interativo). Sem JavaScript: o Google lê tudo.
# Uso: python3 make_static.py
import json,os,html,re,datetime
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www')
BASE='https://beyonders-mysteries.web.app'
D=json.load(open(os.path.join(W,'data','caminhos.json'),encoding='utf8'))
S=json.load(open(os.path.join(W,'data','sheet.json'),encoding='utf8'))
KEYS=[p[0] for p in S['P']]
ART={'Fool':'fool','Door':'door','Error':'error','Visionary':'visionary','Sun':'sun','Tyrant':'tyrant','Hanged Man':'hanged','White Tower':'whitetower','Darkness':'darkness','Death':'death','Twilight Giant':'twilight','Red Priest':'redpriest','Demoness':'demoness','Hermit':'hermit','Black Emperor':'blackemperor','Justiciar':'justiciar','Mother':'mother','Moon':'moon','Chained':'chained','Abyss':'abyss','Wheel of Fortune':'wheel','Paragon':'paragon'}
e=lambda x:html.escape(str(x),quote=True)
slug=lambda k:re.sub(r'[^a-z0-9]+','-',k.lower()).strip('-')
TODAY=datetime.date.today().isoformat()
T={'pt':dict(lang='pt-BR',dir='caminhos',idxT='Os 22 Caminhos Beyonder',idxD='Todas as Sequências, da 9 à 0, com as habilidades de cada poção dos 22 Caminhos de Beyonders & Mysteries, o RPG de Lord of the Mysteries.',
   seq='Sequência',spi='Espiritualidade',integ='Integridade',prof='Perfil',prim='Atributo primário',sec='Atributo secundário',vol='Volume',
   lead=lambda p:f"{p['pt']}: as dez Sequências, da 9 à 0, com as habilidades que cada poção concede em Beyonders & Mysteries.",
   desc=lambda p,s9:f"{p['pt']} em Beyonders & Mysteries: Sequências da 9 ({s9}) à 0, Espiritualidade, Integridade e todas as habilidades de cada poção.",
   title=lambda p:f"{p['pt']}: Sequências e habilidades · B&M Online",open='Abrir no compêndio interativo',create='Criar um personagem deste Caminho',
   other='Read in English',prt='Imprimir este Caminho',home='Início',comp='Compêndio',all='Todos os Caminhos',note='Textos de regras adaptados do livro de Beyonders & Mysteries. Lord of the Mysteries é obra de Cuttlefish That Loves Diving.',
   new='Nova',enh='Aprimorada',abil=lambda n:f"{n} habilidades"),
 'en':dict(lang='en',dir='en/pathways',idxT='The 22 Beyonder Pathways',idxD='Every Sequence, from 9 to 0, with the abilities of each potion across the 22 Pathways of Beyonders & Mysteries, the Lord of the Mysteries TTRPG.',
   seq='Sequence',spi='Spirituality',integ='Integrity',prof='Profile',prim='Primary attribute',sec='Secondary attribute',vol='Volume',
   lead=lambda p:f"The {p['en']}: all ten Sequences, from 9 to 0, with the abilities each potion grants in Beyonders & Mysteries.",
   desc=lambda p,s9:f"The {p['en']} in Beyonders & Mysteries: Sequences 9 ({s9}) to 0, Spirituality, Integrity and every ability of each potion.",
   title=lambda p:f"{p['en']}: Sequences and abilities · B&M Online",open='Open in the interactive compendium',create='Create a character on this Pathway',
   other='Ler em português',prt='Print this Pathway',home='Home',comp='Compendium',all='All Pathways',note='Rules text adapted from the Beyonders & Mysteries book. Lord of the Mysteries is a work by Cuttlefish That Loves Diving.',
   new='New',enh='Enhanced',abil=lambda n:f"{n} abilities")}
def url(L,k=None):return f"{BASE}/{T[L]['dir']}/"+(f"{slug(k)}/" if k else '')
def head(L,title,desc,canon,alt,img=None):
  t=T[L]
  return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0d0e16">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="pt-BR" href="{alt['pt']}">
<link rel="alternate" hreflang="en" href="{alt['en']}">
<link rel="alternate" hreflang="x-default" href="{alt['en']}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{img or BASE+'/img/og.jpg'}">
<meta property="og:site_name" content="Beyonders &amp; Mysteries">
<meta property="og:locale" content="{'pt_BR' if L=='pt' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="preload" href="/fonts/EBGaramond-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/Cinzel-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/tokens.css">
<link rel="stylesheet" href="/css/site.css">
<style>.st{{padding-block:28px 60px}}.st .crumb{{font-size:14px;color:var(--soft);margin-bottom:14px}}.st .crumb a{{color:var(--soft)}}.st h1{{margin:.1em 0 .3em}}
.st .meta{{display:flex;flex-wrap:wrap;gap:8px 18px;color:var(--soft);margin:10px 0 18px}}.st .seqh{{margin-top:34px;padding-top:14px;border-top:1px solid var(--line2)}}
.st .ab{{margin:14px 0}}.st .ab h3{{font-size:17px;margin:0 0 4px}}.st .ab .ty{{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--gold)}}.st .ab p{{margin:0;max-width:72ch}}
@media print{{header,footer,.ctas,.toc,.crumb,#toast,.skip{{display:none!important}}html,body{{background:#fff!important;color:#000!important}}.st{{padding:0}}.st .ab{{break-inside:avoid}}.st h2,.st h3{{color:#000;break-after:avoid}}.st .seqh{{break-before:page;border:0}}.st .ab .ty{{color:#555}}.st .meta{{color:#333}}.st .hero2 img{{width:120px}}a{{color:#000;text-decoration:none}}}}
.st .hero2{{display:grid;grid-template-columns:minmax(0,1fr) 180px;gap:24px;align-items:center}}.st .hero2 img{{width:180px;height:auto;border-radius:10px}}
@media(max-width:640px){{.st .hero2{{grid-template-columns:1fr}}.st .hero2 img{{width:140px}}}}
.st .grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px;margin-top:18px}}.st .grid a{{display:block;padding:14px 16px;border:1px solid var(--line2);border-radius:10px;color:var(--ink);text-decoration:none}}.st .grid a:hover{{border-color:var(--gold)}}.st .grid small{{display:block;color:var(--soft)}}
.sthd{{border-bottom:1px solid var(--line);background:var(--deep)}}.sthd .wrap{{display:flex;flex-wrap:wrap;align-items:center;gap:8px 22px;padding-block:14px}}.sthd .sb{{font:600 18px Cinzel,serif;color:var(--ink);text-decoration:none;letter-spacing:.04em}}.sthd .sb b{{color:var(--ink)}}
.sthd nav{{display:flex;flex-wrap:wrap;gap:6px 18px}}.sthd nav a{{font:500 13px Cinzel,serif;letter-spacing:.14em;text-transform:uppercase;color:var(--soft);text-decoration:none;padding-block:4px}}.sthd nav a:hover{{color:var(--gold)}}
.st .ctas{{display:flex;flex-wrap:wrap;gap:10px;margin:20px 0}}.st .toc{{display:flex;flex-wrap:wrap;gap:6px 14px;margin:8px 0 0;padding:0;list-style:none}}</style>
</head>
<body>
<header class="sthd"><div class="wrap"><a class="sb" href="/"><b>B&amp;M</b> Online</a>
<nav aria-label="{'Principal' if L=='pt' else 'Main'}"><a href="/#/">{t['home']}</a><a href="/#/compendio">{t['comp']}</a><a href="/{t['dir']}/">{t['all']}</a></nav></div></header>
<main class="wrap st" id="app">"""
FOOT=lambda L:f"""</main>
<footer class="foot"><div class="wrap"><p class="legal">{e(T[L]['note'])}</p></div></footer>
</body>
</html>
"""
def page(L,i):
  p,k,t=D[i],KEYS[i],T[L];seqs=sorted(p['seqs'],key=lambda s:-s['n'])
  name=p['pt'] if L=='pt' else p['en'];s9=next(s for s in seqs if s['n']==9);s9n=s9['pt'] if L=='pt' else s9['en']
  art=ART.get(k);img=f"{BASE}/img/art/pw_{art}-640.webp" if art else None
  h=head(L,t['title'](p),t['desc'](p,s9n),url(L,k),{'pt':url('pt',k),'en':url('en',k)},img)
  h+=f"""<nav class="crumb" aria-label="breadcrumb"><a href="/">B&amp;M Online</a> › <a href="/{t['dir']}/">{e(t['all'])}</a> › {e(name)}</nav>
<div class="hero2"><div><div class="kick">{e(t['vol'])} {'I' if p['vol']=='v1' else 'II'}</div><h1>{e(name)}</h1><p class="lead">{e(t['lead'](p))}</p>
<div class="meta"><span>{e(t['prof'])}: <b>{e(p['perfil'] if L=='pt' else p['perfil_en'])}</b></span><span>{e(t['prim'])}: <b>{e(p['prim'] if L=='pt' else p['prim_en'])}</b></span><span>{e(t['sec'])}: <b>{e(p['sec'] if L=='pt' else p['sec_en'])}</b></span></div>
<div class="ctas"><a class="btn" href="/#/compendio/caminhos/{e(k)}">{e(t['open'])}</a><a class="btn ghost" href="/#/criar">{e(t['create'])}</a><a class="btn ghost" href="{url('en' if L=='pt' else 'pt',k)}" hreflang="{'en' if L=='pt' else 'pt-BR'}" lang="{'en' if L=='pt' else 'pt-BR'}">{e(t['other'])}</a><button class="btn ghost" type="button" onclick="print()">{e(t['prt'])}</button></div>
<ul class="toc">{''.join(f'<li><a href="#s{s["n"]}">{s["n"]} · {e(s["pt"] if L=="pt" else s["en"])}</a></li>' for s in seqs)}</ul></div>
{f'<img src="/img/art/pw_{art}-320.webp" srcset="/img/art/pw_{art}-320.webp 320w, /img/art/pw_{art}-640.webp 640w" sizes="180px" width="320" height="451" alt="" loading="lazy">' if art else ''}</div>"""
  for s in seqs:
    sn=s['pt'] if L=='pt' else s['en']
    h+=f"""<section class="seqh" id="s{s['n']}" aria-labelledby="h{s['n']}"><h2 id="h{s['n']}">{e(t['seq'])} {s['n']}: {e(sn)}</h2>
<p class="meta"><span>{e(t['spi'])} {e(s['esp'])}</span><span>{e(t['integ'])} {e(s['int'])}</span><span>{e(t['abil'](len(s['h'])))}</span></p>"""
    for a in s['h']:
      an,at=(a[1],a[2]) if L=='pt' else (a[3],a[4])
      h+=f"""<article class="ab"><div class="ty">{e(t['enh'] if a[0]==1 else t['new'])}</div><h3>{e(an)}</h3><p>{e(at)}</p></article>"""
    h+='</section>'
  ld={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"B&M Online","item":BASE+"/"},{"@type":"ListItem","position":2,"name":t['all'],"item":url(L)},{"@type":"ListItem","position":3,"name":name,"item":url(L,k)}]}
  h+=f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>'
  return h+FOOT(L)
def index(L):
  t=T[L];h=head(L,t['idxT']+' · B&M Online',t['idxD'],url(L),{'pt':url('pt'),'en':url('en')})
  h+=f"""<nav class="crumb" aria-label="breadcrumb"><a href="/">B&amp;M Online</a> › {e(t['all'])}</nav><h1>{e(t['idxT'])}</h1><p class="lead">{e(t['idxD'])}</p>
<div class="ctas"><a class="btn" href="/#/compendio">{e(t['open'])}</a><a class="btn ghost" href="/{T['en' if L=='pt' else 'pt']['dir']}/" hreflang="{'en' if L=='pt' else 'pt-BR'}">{e(t['other'])}</a></div>"""
  for v in ['v1','v2']:
    h+=f"<h2>{e(t['vol'])} {'I' if v=='v1' else 'II'}</h2><div class=\"grid\">"
    for i,p in enumerate(D):
      if p['vol']!=v:continue
      s9=next(s for s in p['seqs'] if s['n']==9);s0=next(s for s in p['seqs'] if s['n']==0)
      h+=f"<a href=\"{url(L,KEYS[i])}\"><b>{e(p['pt'] if L=='pt' else p['en'])}</b><small>9 · {e(s9['pt'] if L=='pt' else s9['en'])} → 0 · {e(s0['pt'] if L=='pt' else s0['en'])}</small></a>"
    h+='</div>'
  return h+FOOT(L)
urls=[]
for L in ['pt','en']:
  d=os.path.join(W,*T[L]['dir'].split('/'));os.makedirs(d,exist_ok=True)
  open(os.path.join(d,'index.html'),'w',encoding='utf8').write(index(L));urls.append((url(L),'0.8'))
  for i,k in enumerate(KEYS):
    dd=os.path.join(d,slug(k));os.makedirs(dd,exist_ok=True)
    open(os.path.join(dd,'index.html'),'w',encoding='utf8').write(page(L,i));urls.append((url(L,k),'0.7'))
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
sm+=f'  <url><loc>{BASE}/</loc><lastmod>{TODAY}</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>\n'
sm+=f'  <url><loc>{BASE}/discord/</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.6</priority></url>\n'
def alts(u):
  for L,o in (('pt','en'),('en','pt')):
    if u.startswith(f"{BASE}/{T[L]['dir']}/"):
      v=u.replace(f"{BASE}/{T[L]['dir']}/",f"{BASE}/{T[o]['dir']}/");pu,eu=(u,v) if L=='pt' else (v,u)
      return f'<xhtml:link rel="alternate" hreflang="pt-BR" href="{pu}"/><xhtml:link rel="alternate" hreflang="en" href="{eu}"/>'
  return ''
for u,pr in urls:sm+=f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority>{alts(u)}</url>\n'
sm+='</urlset>\n'
open(os.path.join(W,'sitemap.xml'),'w',encoding='utf8').write(sm)
print('páginas',len(urls),'sitemap ok')
