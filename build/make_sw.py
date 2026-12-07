# Gera www/sw.js: rede primeiro (nunca serve versão velha com internet), mais pré-cache do essencial
# para o site e a ficha abrirem offline já na segunda visita. Uso: python3 make_sw.py bm-v19
import os,sys,glob
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www')
V=sys.argv[1]
rel=lambda p:os.path.relpath(p,W).replace(os.sep,'/')
pre=['./','index.html','ficha.html','manifest.webmanifest','favicon.svg','img/icon-192.png','css/tokens.css','css/site.css','css/ficha-fonts.css','config.js','convite.js',
     'data/sheet.json','data/pt.json','data/drg.json','data/sym.json','data/cam/idx.json','data/i18n-ui.json','data/i18n-long.json','data/fd.json','data/busca.json','data/news-old.json','js/ficha-data.js']
pre+=sorted(rel(p) for p in glob.glob(os.path.join(W,'js','*.js')) if not p.endswith('ficha-data.js'))
pre+=sorted(rel(p) for p in glob.glob(os.path.join(W,'fonts','*.woff2')))
for p in pre:assert p=='./' or os.path.exists(os.path.join(W,p)),p
sw=f"""// B&M Online: rede primeiro; nunca guarda /__/ (autenticação do Firebase) nem nada de outra origem, como o Firestore (item 890); a cópia local só entra sem conexão. Nunca serve versão velha com rede disponível.
// {V}: pré-cache do essencial na instalação, para o site e a ficha abrirem offline.
const C='{V}';
const PRE={pre!r};
self.addEventListener('install',e=>{{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>Promise.all(PRE.map(u=>c.add(new Request(u,{{cache:'reload'}})).catch(()=>{{}})))))}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(u.origin!==location.origin||u.pathname.startsWith('/__/'))return;
 e.respondWith(fetch(r).then(res=>{{if(res.ok&&res.type==='basic'){{const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}}return res}}).catch(()=>caches.match(r,{{ignoreSearch:r.mode==='navigate'}}).then(m=>m||(r.mode==='navigate'?caches.match(u.pathname.endsWith('ficha.html')?'ficha.html':'index.html'):undefined)).then(m=>m||Response.error())))}});
"""
open(os.path.join(W,'sw.js'),'w',encoding='utf8').write(sw);print('sw',V,len(pre),'arquivos no pré-cache')
