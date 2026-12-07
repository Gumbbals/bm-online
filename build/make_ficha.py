import sys
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src='../sheet/ficha_v3.html'
s=open(src).read()
i=s.find('<script>\n{');j=s.find('\n}\n</script>',i)
assert i>0 and j>0
s=s[:j]+'\n'+open('bridge.js').read()+s[j:]
a='<a href="index.html" target="_top" id="tomesa">Mesa B&amp;M</a>'
assert s.count(a)==1
s=s.replace(a,'<a href="./#/fichas" target="_top" id="tomesa">B&amp;M Online</a>')
open('../www/ficha.html','w').write(s);print(len(s))

# ---- v11: divide a ficha do site em casca + dados + fontes; o português só é baixado quando a ficha está em PT ----
import re
s=open('../www/ficha.html',encoding='utf8').read();n0=len(s)
a=s.index('<style id="bm-fonts">');b=s.index('</style>',a)
# v17: as fontes da ficha são os mesmos arquivos woff2 do site (subconjunto latino), em vez de base64 embutido
FF=[('Cinzel','Cinzel-400','400','normal'),('Cinzel','Cinzel-600','500 600','normal'),('Cinzel','Cinzel-700','700 900','normal'),
 ('EB Garamond','EBGaramond-400','400','normal'),('EB Garamond','EBGaramond-600','500 700','normal'),('EB Garamond','EBGaramond-It-400','400 700','italic')]
open('../www/css/ficha-fonts.css','w',encoding='utf8').write(''.join("@font-face{font-family:'%s';src:url(../fonts/%s.woff2) format('woff2');font-weight:%s;font-style:%s;font-display:swap}"%f for f in FF))
s=s[:a]+'<link rel="stylesheet" href="css/ficha-fonts.css">'+s[b+len('</style>'):]
a=s.index('<script>window.BM_SYM=');b=s.index('</script>',a);blk=s[a+len('<script>'):b]
p=blk.index(';window.BM_PT=');sym=blk[:p]
k=s.index('\nconst ABL=')+1;l=s.index('\n',k);abl=s[k+len('const ABL='):l];assert abl.endswith(';')
# v17: as habilidades (1,2 MB) saem do arquivo de dados: um JSON por Caminho, baixado só quando a ficha mostra aquele Caminho
import json as _json,os as _os
_A=_json.loads(abl[:-1]);_os.makedirs('../www/data/abl',exist_ok=True)
for _k,_v in _A.items():_json.dump(_v,open('../www/data/abl/'+_k.replace(' ','_')+'.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
s=s[:k]+"const ABL={},_ablP={};function ablNeed(p){if(!p||ABL[p]||_ablP[p])return;_ablP[p]=fetch('data/abl/'+encodeURIComponent(p.replace(/ /g,'_'))+'.json').then(r=>{if(!r.ok)throw r.status;return r.json()}).then(j=>{ABL[p]=j;render()}).catch(e=>{setTimeout(()=>{delete _ablP[p]},5000)})}"+s[l:]
old1="const A=(ABL[g.p]||{});"
assert s.count(old1)==1;s=s.replace(old1,"const A=(ABL[g.p]||(ablNeed(g.p),{}));if(!ABL[g.p]){h+=`<p class=\"muted\">Loading abilities…</p>`;return}")
old2="const A=(ABL[S.path]||{})[d.seq]||[];"
assert s.count(old2)==1;s=s.replace(old2,"const A=(ABL[S.path]||(ablNeed(S.path),{}))[d.seq]||[];")
a=s.index('<script>window.BM_SYM=');b=s.index('</script>',a)
# v17: os desenhos dos Caminhos chegam sem bloquear a primeira pintura; a ficha se redesenha quando chegam
s=s[:a]+'<script src="js/ficha-data.js" async onload="try{if(window.BM_decoSym)BM_decoSym();var e=document.getElementById(\'seal\');if(e&&window.seal&&window.D)e.innerHTML=seal(D())}catch(x){}"></script>'+s[b+len('</script>'):]
open('../www/js/ficha-data.js','w',encoding='utf8').write(sym+';\n')
# v18: descrição para buscadores (Lighthouse SEO) e canonical da ficha
if 'name="description"' not in s:
  s=s.replace('</title>','</title>\n<meta name="description" content="Digital character sheet for Beyonders &amp; Mysteries, the Lord of the Mysteries TTRPG: automatic calculations, dice, potions, Pathway switching and a printable A4 view.">\n<link rel="canonical" href="https://beyonders-mysteries.web.app/ficha.html">',1)
h='(function(){\nconst PT=window.BM_PT;if(!PT)return;';assert s.count(h)==1
s=s.replace(h,'window.BM_i18nInit=function(){\nconst PT=window.BM_PT;if(!PT)return;')
t=s.rindex('})();');assert s[t:].strip().startswith('})();') and '</body>' in s[t:] and s[t:].count('<script')==0
stub=r'''};
(function(){let L='en';try{const s=localStorage.getItem('bm-sheet-lang');if(s==='pt'||s==='en')L=s}catch(e){}
let p=null,ready=false;const H=document.documentElement;
const show=()=>H.classList.remove('bm-ptwait');
// v23: primeiro a parte curta (≈250 KB: rótulos e nomes), que já mostra a ficha; os textos longos chegam em seguida e a tradução é reaplicada.
const more=()=>fetch('data/i18n-long.json').then(r=>r.json()).then(j=>{Object.assign(window.BM_PT.A,j.A);window.BM_trLong=true;try{dispatchEvent(new Event('bm-trlong'))}catch(_){};const l=H.lang==='pt-BR'?'pt':'en';if(l==='pt'&&window.BM_setLang)window.BM_setLang('pt')}).catch(e=>console.warn(e));
const load=()=>p||(p=fetch('data/i18n-ui.json').then(r=>r.json()).then(j=>{window.BM_PT=j;ready=true;window.BM_i18nInit();show();more()}).catch(e=>{p=null;show();console.warn(e)}));
function go(l){if(ready)return;try{localStorage.setItem('bm-sheet-lang',l)}catch(e){}if(l==='pt')load()}
window.BM_setLang=go;
addEventListener('message',e=>{const d=e.data;if(!ready&&d&&(d.bmLang==='pt'||d.bmLang==='en'))go(d.bmLang)});
function btn(){if(document.getElementById('langbtn'))return;const b=document.createElement('button');b.id='langbtn';b.type='button';b.setAttribute('data-noi18n','');b.className='langbtn';
 const r=document.querySelector('.strip button[data-act=rules]'),w=r?r.parentNode:document.querySelector('.strip .wrap');if(!w)return;w.insertBefore(b,r?r.nextSibling:null);
 b.innerHTML='<span class="on">EN</span><span>PT-BR</span>';b.setAttribute('aria-label','Mudar para português');b.title='Mudar para português';
 b.addEventListener('click',()=>{const n=H.lang==='pt-BR'?'en':'pt';if(ready)window.BM_setLang(n);else go(n)})}
if(L==='pt'){H.classList.add('bm-ptwait');setTimeout(show,6000);load()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',btn);else btn();
})();'''
s=s[:t]+stub+s[t+len('})();'):]
s=s.replace('</head>','<style>.bm-ptwait body{visibility:hidden}</style>\n</head>',1) if '</head>' in s else '<style>.bm-ptwait body{visibility:hidden}</style>\n'+s
# comentários de linha inteira (“// ...”, com espaço depois das barras) ficam no fonte, não no arquivo publicado
s=re.sub(r'(?m)^[ \t]*// [^\n]*\n','',s)
open('../www/ficha.html','w',encoding='utf8').write(s);print('split',n0,'->',len(s))
