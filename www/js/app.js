import {base,$,$$,esc,L,setLang,onLang,t,core,caminhos,caminho,N,pathName,sym,toast,copy,fmtDate,devName,mountSheet,metaOf,LINKS,ICON,SOCIAL,socialRow,discordInfo,bindSocial,pathUse,offHTML} from './util.js';
import * as eng from './eng.js';
import * as soc from './soc.js';
import * as move from './move.js';
import {tarot,cmdk,bindCmdk,tour,credits,pathArt,emptyState,x as xt} from './x.js';
import * as store from './store.js';
import {PREGENS} from './pregen.js';
import {viewCampaigns,viewCampaign} from './camp.js';
import {viewCompendium} from './comp.js';

const app=$('#app');let cleanup=[];let MODE='local';let TOKEN=0,curTok=0;
// Cada renderização tem um token; limpezas registradas por uma renderização já substituída rodam na hora.
const addClean=f=>{if(curTok!==TOKEN){try{f()}catch(e){}return}cleanup.push(f)};
export const ctx={get mode(){return MODE},store,addClean,go:h=>{location.hash=h}};

// ---------- moldura ----------
function frame(){const s=t(),r=route()[0]||'';
 {const b=$('#srch');if(b){$('.lbl',b).textContent=xt().search;b.setAttribute('aria-label',xt().cmdTitle);b.onclick=()=>cmdk()}}
 const items=[['',s.nav.home],['fichas',s.nav.sheets],['criar',s.nav.create],['campanhas',s.nav.camps],['compendio',s.nav.comp]];
 $('#nav').innerHTML=items.map(([k,l])=>`<a href="#/${k}" ${(r===k||(k==='fichas'&&r==='ficha')||(k==='campanhas'&&r==='campanha'))?'aria-current="page"':''}>${esc(l)}</a>`).join('');
 // Item 30: no celular, barra inferior com 4 ícones no lugar do menu de três traços (o início fica no logo)
 {let bn=$('#bnav');if(!bn){bn=document.createElement('nav');bn.id='bnav';bn.className='bnav';document.body.append(bn)}bn.setAttribute('aria-label',L==='pt'?'Atalhos':'Shortcuts');
  const IC={fichas:'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h4"/>',criar:'<circle cx="12" cy="12" r="8.5"/><path d="M12 8v8M8 12h8"/>',campanhas:'<path d="M4 5c3-1 5-1 8 1 3-2 5-2 8-1v14c-3-1-5-1-8 1-3-2-5-2-8-1Z"/><path d="M12 6v14"/>',compendio:'<path d="M5 4h10a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3Z"/><path d="M5 17a3 3 0 0 1 3-3h10"/>'};
  bn.innerHTML=items.slice(1).map(([k,l])=>`<a href="#/${k}" ${(r===k||(k==='fichas'&&r==='ficha')||(k==='campanhas'&&r==='campanha'))?'aria-current="page"':''}><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${IC[k]}</svg><span>${esc(l)}</span></a>`).join('')}
 $('#lang').innerHTML=`<span class="${L==='pt'?'on':''}">PT</span><span class="${L==='en'?'on':''}">EN</span>`;$('#lang').setAttribute('aria-label',L==='pt'?'Switch to English':'Mudar para português');
 const u=store.user();const a=$('#acct');if(u&&!window._ntf){window._ntf=1;import('./notif.js').then(m=>m.mount(store)).catch(()=>{})}
 if(u){a.href='#/conta';a.innerHTML=`<span class="av">${esc((u.name||'?')[0].toUpperCase())}</span><span class="nm">${esc(u.name)}</span>`;a.title=s.account}
 else{a.href='#/entrar';a.textContent=s.signin;a.removeAttribute('title')}
 const f2=s.foot2,so=s.social;eng.chip();
 $('#social').innerHTML=`<a class="iconbtn" href="discord/" data-discord title="${esc(so.discordT)}" aria-label="${esc(so.discordT)}">${ICON.discord}</a><a class="iconbtn" href="${LINKS.apoia}" target="_blank" rel="noopener" title="${esc(so.apoiaT)}" aria-label="${esc(so.apoiaT)}">${ICON.apoia}</a>${L==='pt'?`<a class="iconbtn" href="${LINKS.live}" target="_blank" rel="noopener" title="${esc(so.liveT)}" aria-label="${esc(so.liveT)}">${ICON.live}</a>`:''}`;
 $('#foot').innerHTML=`<div class="fcol"><a class="brand" href="#/" aria-label="B&amp;M Online">${BRAND}<span><b>B&amp;M</b> Online</span></a><p class="legal">${esc(f2.legal)}</p></div>
  <nav class="fcol flinks" aria-label="Links"><a href="#/sobre">${esc(f2.about)}</a><a href="#/recrutamento">${L==='pt'?'Campanhas recrutando':'Campaigns recruiting'}</a><a href="#/privacidade">${esc(f2.privacy)}</a><a href="#/termos">${L==='pt'?'Termos':'Terms'}</a><a href="#/parceiros">${L==='pt'?'Parceiros':'Partners'}</a><a href="#/erratas" class="bkver">${esc(L==='pt'?`Livros versão ${LINKS.booksVer} · Erratas`:`Books version ${LINKS.booksVer} · Errata`)}</a><a href="#/acessibilidade">${esc(L==='pt'?'Acessibilidade':'Accessibility')}</a><a href="#/roteiro">${esc(L==='pt'?'Roteiro':'Roadmap')}</a> <button type="button" class="linkb" id="thb">${esc(themeLabel())}</button><button type="button" class="linkb" id="hcb" aria-pressed="${document.documentElement.classList.contains('hc')}">${esc(L==='pt'?'Alto contraste':'High contrast')}</button><button type="button" class="linkb" id="easyb" aria-pressed="${document.documentElement.classList.contains('easyf')}">${esc(L==='pt'?'Fonte de leitura fácil':'Easy-reading font')}</button><button type="button" class="linkb" id="notips" aria-pressed="${document.documentElement.classList.contains('notips')}">${esc(document.documentElement.classList.contains('notips')?(L==='pt'?'Ligar as dicas':'Turn tips on'):(L==='pt'?'Desligar as dicas':'Turn tips off'))}</button><a href="${L==='pt'?'caminhos/':'en/pathways/'}">${esc(L==='pt'?'Os 22 Caminhos':'The 22 Pathways')}</a><a href="#/perfil">${esc(eng.e().nav)}</a><a href="#/comunidade">${esc(soc.tx().comH)}</a><a href="#/apoiadores">${esc(soc.tx().supH)}</a><a href="#/galeria">${esc(eng.e().galH)}</a><a href="#/teste">${esc(eng.e().quizNav)}</a><a href="#/novidades">${esc(eng.e().newsH)}${eng.newsUnseen()?` <span class="dot" aria-label="${esc(eng.e().newsNew)}"></span>`:''}</a><a href="#/creditos">${esc(xt().credT)}</a>${(L==='pt'?[['faq','Perguntas frequentes'],['guia','Guias'],['compendio/escudo','Referência rápida'],['glossario','Glossário PT↔EN'],['compendio/rolador','Rolador'],['erratas','Erratas'],['versao','Versão do site']]:[['faq','FAQ'],['guia','Guides'],['compendio/escudo','Quick reference'],['glossario','PT↔EN glossary'],['compendio/rolador','Dice roller'],['erratas','Errata'],['versao','Site version']]).map(([k,l])=>`<a href="#/${k}">${esc(l)}</a>`).join('')}<a href="#" data-report>${esc(eng.e().report)}</a><a href="${LINKS.books}" target="_blank" rel="noopener">${esc(f2.books)}</a></nav>
  <div class="fcol fsoc"><a class="btn ghost sm" href="discord/" data-discord>${ICON.discord}<span class="lbl">${esc(so.discord)}</span></a><a class="btn ghost sm" href="${LINKS.apoia}" target="_blank" rel="noopener" title="${esc(so.apoiaT)}">${ICON.apoia}<span class="lbl">${esc(so.apoia)}</span></a>${L==='pt'?`<a class="btn ghost sm" href="${LINKS.live}" target="_blank" rel="noopener" title="${esc(so.liveT)}">${ICON.live}<span class="lbl">${esc(so.live)}</span></a>`:''}</div>
  ${socialRow(L,'fsocial')}`;
 bindSocial(document);fitHeader();try{showInstall()}catch(e){}
}
// Mede o cabeçalho e aperta em etapas até a navegação não encostar nas ferramentas, em qualquer largura ou zoom.
function fitHeader(){const bar=$('.bar'),nav=$('#nav'),tools=$('.tools'),H=document.documentElement;if(!bar||!nav||!tools)return;
 H.classList.remove('hd1','hd2','hd3','hm1','hm2','hm3');
 if(matchMedia('(max-width:1100px)').matches){const cut=()=>tools.getBoundingClientRect().right>bar.getBoundingClientRect().right-parseFloat(getComputedStyle(bar).paddingRight||0)+1||bar.scrollWidth>bar.clientWidth+1;for(const c of ['hm1','hm2','hm3']){if(!cut())break;H.classList.add(c)}return}
 const over=()=>{const a=nav.lastElementChild;if(!a)return false;return a.getBoundingClientRect().right+14>tools.getBoundingClientRect().left||bar.scrollWidth>bar.clientWidth+1};
 for(const c of ['hd1','hd2','hd3']){if(!over())break;H.classList.add(c)}}
{let ft=null;const later=()=>{clearTimeout(ft);ft=setTimeout(fitHeader,60)};addEventListener('resize',later);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fitHeader);
 try{new ResizeObserver(later).observe(document.querySelector('.tools'))}catch(e){}}
const BRAND=`<svg viewBox="0 0 48 48" width="30" height="30" aria-hidden="true"><circle cx="24" cy="24" r="21" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="24" cy="24" r="17" fill="none" stroke="currentColor" stroke-width=".7"/><path d="M24 8v4M24 36v4M8 24h4M36 24h4" stroke="currentColor" stroke-width="1.2"/><path d="M24 24 24 14M24 24l7 5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><circle cx="24" cy="24" r="1.8" fill="currentColor"/></svg>`;
$('#lang').onclick=()=>{setLang(L==='pt'?'en':'pt');eng.ev('lang')};
addEventListener('bm-ev',x=>{try{eng.ev(x.detail.k,x.detail)}catch(e){}});
self.__bmErr=[];const pushErr=m=>{try{self.__bmErr.push(String(m).slice(0,160));if(self.__bmErr.length>5)self.__bmErr.shift()}catch(x){}};
addEventListener('error',x=>pushErr(`${x.message} @${String(x.filename||'').split('/').pop()}:${x.lineno||0}`));
addEventListener('unhandledrejection',x=>pushErr(x.reason&&(x.reason.message||x.reason)||'rejeição'));
document.addEventListener('click',x=>{const b=x.target.closest('[data-report]');if(b){x.preventDefault();eng.report()}});
// Item 902: no celular, o campo em foco sobe para o meio da tela quando o teclado abre, e a barra inferior se esconde enquanto o teclado está aberto
document.addEventListener('focusin',e=>{const f=e.target;if(!f.matches||!f.matches('input:not([type=checkbox]):not([type=radio]),textarea,select')||!matchMedia('(pointer:coarse)').matches)return;setTimeout(()=>{try{f.scrollIntoView({block:'center'})}catch(x){}},320)});
if(window.visualViewport){const kb=()=>document.body.classList.toggle('kbd',visualViewport.height<innerHeight*.75);visualViewport.addEventListener('resize',kb)}
// Itens 938 e acessibilidade: âncoras internas (#id, não rotas #/...) rolam até o alvo, suave só sem “reduzir movimento”, e levam o foco junto.
document.addEventListener('click',x=>{const a=x.target.closest('a[href^="#"]');if(!a)return;const h=a.getAttribute('href');if(h.length<2||h[1]==='/')return;const tg=document.getElementById(h.slice(1));if(!tg)return;x.preventDefault();
 const rm=matchMedia('(prefers-reduced-motion: reduce)').matches;tg.scrollIntoView({behavior:rm?'auto':'smooth',block:'start'});if(!tg.hasAttribute('tabindex'))tg.setAttribute('tabindex','-1');tg.focus({preventScroll:true})});
$('#menu').onclick=()=>{const n=$('#nav');n.classList.toggle('open');$('#menu').setAttribute('aria-expanded',n.classList.contains('open'))};
{const closeNav=()=>{const n=$('#nav');if(n&&n.classList.contains('open')){n.classList.remove('open');$('#menu').setAttribute('aria-expanded','false');return true}return false};
 document.addEventListener('click',e=>{if(!e.target.closest('#nav,#menu'))closeNav()});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&closeNav())$('#menu').focus()});
 addEventListener('hashchange',closeNav)}
// Botões só de ícone: a dica do mouse repete o rótulo acessível.
{const tip=root=>{(root.querySelectorAll?root:document).querySelectorAll('button[aria-label]:not([title]),a[aria-label]:not([title])').forEach(b=>{if(!b.textContent.trim()||b.textContent.trim().length<=2)b.title=b.getAttribute('aria-label')})};
 let tq=0;new MutationObserver(()=>{if(tq)return;tq=requestAnimationFrame(()=>{tq=0;tip(document.body)})}).observe(document.body,{childList:true,subtree:true});tip(document.body)}
onLang(()=>{frame();render(true)});

// ---------- rotas ----------
const route=()=>location.hash.replace(/^#\/?/,'').split('/').filter(Boolean).map(decodeURIComponent);
let lastKey='',firstView=true;
let booted=false,BOOTP=null;
async function render(langOnly){
 const r=route(),key=r.join('/');
 // A ficha aberta não recarrega só por troca de idioma (a própria ficha traduz).
 if(langOnly&&r[0]==='ficha'){sheetbarText();return}
 const tok=++TOKEN;curTok=tok;if(r[0]&&!booted&&!EARLY.includes(r[0]))boot();
 cleanup.forEach(f=>{try{f()}catch(e){}});cleanup=[];
 $('#nav').classList.remove('open');$('#menu').setAttribute('aria-expanded','false');frame();
 if(!langOnly&&key!==lastKey){scrollTo(0,0)}lastKey=key;
 // Cada tela ganha um contêiner novo: os ouvintes de eventos da tela anterior somem com ele.
 const view=document.createElement('div');view.className=firstView?'view in':'view';
 // o herói pré-renderizado no index.html é reaproveitado (não pisca e não vira um novo LCP)
 const pre=firstView&&!r[0]?$('#app .hero'):null;firstView=false;
 app.replaceChildren(view);if(pre)view.appendChild(pre);else view.innerHTML=`<p class="empty"><span class="spin"></span> ${esc(t().load)}</p>`;
 if(r[0]&&!LIGHT.has(r[0])){try{await core()}catch(e){if(tok===TOKEN)view.innerHTML=!navigator.onLine?offHTML():`<p class="notice bad">${esc(t().loadErr)}</p>`;return}}
 if(tok!==TOKEN)return;
 const v=ROUTES[r[0]||'']||notFound;
 try{await v(view,r.slice(1),ctx)}catch(e){console.error(e);if(tok===TOKEN&&!navigator.onLine){view.innerHTML=offHTML();return}if(tok===TOKEN)view.innerHTML=`<div class="notice bad" role="alert">${esc(t().err)}</div><p class="muted sm">${esc(L==='pt'?'Se continuar, conte no Discord com a rota e a versão do site:':'If it keeps happening, tell us on Discord with the route and the site version:')} <code>#/${esc(key)}</code> · <a href="#/versao">${esc(L==='pt'?'versão do site':'site version')}</a></p><div class="row"><a class="btn ghost" href="#/">${esc(t().nav.home)}</a><a class="btn ghost" href="discord/" data-discord>Discord</a></div>`}
 if(tok!==TOKEN)return;
 const h1=$('h1',view)||$('#nmh',view);document.title=!r[0]?'B&M Online':((h1&&(h1.dataset.title||h1.textContent))||'B&M Online').trim()+' · B&M Online';
 view.classList.add('in');if(r[0]==='guia'||r[0]==='compendio'&&/^(regras|vol3)$/.test(r[1]||''))import('./gls.js').then(m=>tok===TOKEN&&m.wrap(view)).catch(()=>{});if(/^(compendio|regras|guia)$/.test(r[0]))import('./notes.js').then(m=>tok===TOKEN&&m.attach(view,key,ctx)).catch(()=>{});
}
addEventListener('hashchange',()=>render());
// cópia de segurança diária das fichas do aparelho, quando o navegador estiver ocioso
setTimeout(()=>{const go=()=>import('./more.js').then(m=>m.autoBackup()).catch(()=>{});('requestIdleCallback' in self)?requestIdleCallback(go,{timeout:8000}):go()},4000);
// Instalar o app (PWA): o botão só aparece da segunda visita em diante e só quando o navegador oferece a instalação.
let installEv=null;{try{if(!sessionStorage.getItem('bm-vs')){sessionStorage.setItem('bm-vs','1');localStorage.setItem('bm-visits',String((+localStorage.getItem('bm-visits')||0)+1))}}catch(e){}}
const showInstall=()=>{const f=$('#foot .fsoc');if(!installEv||!f||$('#inst',f))return;let n=0;try{n=+localStorage.getItem('bm-visits')||0}catch(e){}if(n<2)return;
 const b=document.createElement('button');b.type='button';b.id='inst';b.className='btn ghost sm';b.textContent=L==='pt'?'Instalar o app':'Install the app';
 b.onclick=async()=>{const ev=installEv;installEv=null;b.remove();try{ev.prompt();await ev.userChoice}catch(e){}};f.appendChild(b)};
addEventListener('beforeinstallprompt',e=>{e.preventDefault();installEv=e;showInstall()});
addEventListener('appinstalled',()=>{installEv=null;$('#inst')?.remove()});
// Versão nova publicada enquanto a aba estava aberta: avisa e deixa recarregar quando a pessoa quiser.
addEventListener('bm-sw-update',()=>{if($('#upd'))return;const b=document.createElement('div');b.id='upd';b.className='upd';b.setAttribute('role','status');
 b.innerHTML=`<span>${esc(L==='pt'?'Há uma versão nova do site.':'A new version of the site is available.')}</span><button type="button" class="btn sm">${esc(L==='pt'?'Recarregar':'Reload')}</button><button type="button" class="x" aria-label="${esc(L==='pt'?'Fechar':'Close')}">×</button>`;
 b.querySelector('.btn').onclick=()=>location.reload();b.querySelector('.x').onclick=()=>b.remove();document.body.appendChild(b)});
function sheetbarText(){const s=t().sheet,ls=$('#lsync');if(ls)ls.textContent=+ls.dataset.ts?s.lastSync+': '+fmtDate(+ls.dataset.ts)+(ls.dataset.dev?' · '+ls.dataset.dev:''):'';const bk=$('#bk');if(bk&&!bk.dataset.ro)bk.textContent='← '+s.back;const st=$('#st');if(st&&st.dataset.k)st.textContent=s[st.dataset.k]}
async function notFound(el){const s=t().nf;el.innerHTML=`<div class="emptyart"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="44" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="60" cy="60" r="36" fill="none" stroke="currentColor" stroke-width=".6" stroke-dasharray="2 4"/><path d="M60 60V34M60 60l14 10" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><circle cx="60" cy="60" r="3" fill="currentColor"/></svg><h1>${esc(s.title)}</h1><p class="sub">${esc(s.sub)}</p><div class="row" style="justify-content:center;flex-wrap:wrap"><a class="btn" href="#/">${esc(s.back)}</a><button class="btn ghost" type="button" id="nfq">${esc(xt().search)}</button></div><nav class="chips" style="justify-content:center;margin-top:16px" aria-label="Links">${[['fichas',t().nav.sheets],['criar',t().nav.create],['campanhas',t().nav.camps],['compendio',t().nav.comp],['compendio/rolador',L==='pt'?'Rolador':'Dice roller'],['compendio/escudo',L==='pt'?'Referência rápida':'Quick reference']].map(([k,l])=>`<a class="chip" href="#/${k}">${esc(l)}</a>`).join('')}</nav></div>`;$('#nfq',el).onclick=()=>cmdk()}
async function about(el){const s=t().about;el.innerHTML=`<article class="prose"><div class="kick">B&amp;M Online</div><h1>${esc(s.title)}</h1>${s.p.map(x=>`<p>${esc(x)}</p>`).join('')}<p class="row"><a class="btn ghost" href="${L==='pt'?LINKS.booksPT:LINKS.booksEN}" target="_blank" rel="noopener">${ICON.book}${esc(s.books)}${L==='pt'?' (português)':' (English)'}</a><a class="btn ghost" href="${L==='pt'?LINKS.booksEN:LINKS.booksPT}" target="_blank" rel="noopener" lang="${L==='pt'?'en':'pt-BR'}">${L==='pt'?'English books':'Livros em português'}</a><a class="btn ghost sm" href="${LINKS.books}" target="_blank" rel="noopener">${esc(L==='pt'?'Todas as versões':'All versions')}</a></p></article>`}
async function privacy(el){const s=t().privacy;el.innerHTML=`<article class="prose"><div class="kick">B&amp;M Online</div><h1>${esc(s.title)}</h1>${s.items.map(([h,p])=>`<h2>${esc(h)}</h2><p>${esc(p)}</p>`).join('')}</article>`}
export const rerender=()=>render();

// ---------- névoa ----------
(function fog(){const c=$('#fog'),g=c.getContext('2d');let W,H,blobs=[];const red=matchMedia('(prefers-reduced-motion: reduce)').matches;
 const size=()=>{W=c.width=innerWidth;H=c.height=innerHeight;blobs=Array.from({length:7},(_,i)=>({x:Math.random()*W,y:H*(.35+Math.random()*.7),r:180+Math.random()*260,v:.06+Math.random()*.12,a:.035+Math.random()*.04}))};
 const draw=()=>{g.clearRect(0,0,W,H);const gr=g.createRadialGradient(W*.5,-H*.2,0,W*.5,-H*.2,H*1.2);gr.addColorStop(0,'rgba(64,58,104,.35)');gr.addColorStop(1,'rgba(13,14,22,0)');g.fillStyle=gr;g.fillRect(0,0,W,H);
  for(const b of blobs){const q=g.createRadialGradient(b.x,b.y,0,b.x,b.y,b.r);q.addColorStop(0,`rgba(170,163,190,${b.a})`);q.addColorStop(1,'rgba(170,163,190,0)');g.fillStyle=q;g.beginPath();g.arc(b.x,b.y,b.r,0,7);g.fill();b.x+=b.v;if(b.x-b.r>W)b.x=-b.r}
  if(!red&&!document.hidden)requestAnimationFrame(draw)};
 size();addEventListener('resize',size);draw();document.addEventListener('visibilitychange',()=>{if(!document.hidden&&!red)draw()});})();

// ---------- início ----------
async function home(el){const s=t().home,h2=t().home2;
 const heroT=`<div class="herot"><h1 data-title="B&M Online"><span>${esc(s.eyebrow)}</span>${esc(s.title)}</h1><p class="lead">${esc(s.lead)}</p>
  <div class="row" style="margin-top:26px"><a class="btn lg" href="#/criar">${esc(s.cta1)}</a><a class="btn ghost lg" href="#/fichas">${esc(s.cta2)}</a><a class="btn ghost lg" href="#/campanhas">${esc(s.cta3)}</a></div><p class="sm" style="margin-top:14px"><a href="#/guia">${esc(s.guide)}</a></p><p class="sm muted hintro">${esc(s.intro)} <a href="#/faq/beyonder">${esc(s.introL)}</a></p></div>`;
 if(!$('.hero .herot',el))el.innerHTML=`<section class="hero">${heroT}<div class="ring"></div></section>`;
 let S;try{({S}=await core())}catch(e){el.insertAdjacentHTML('beforeend',`<p class="notice bad">${esc(t().loadErr)}</p>`);return}if(!el.isConnected)return;
 const names=S.P.map(p=>p[0]);const n=names.length;
 const ring=names.map((k,i)=>{const a=-Math.PI/2+i*2*Math.PI/n;return `<a class="sym" href="#/compendio/caminhos/${encodeURIComponent(k)}" style="left:${50+41*Math.cos(a)}%;top:${50+41*Math.sin(a)}%;--d:${i*40}ms" title="${esc(pathName(k))}" aria-label="${esc(pathName(k))}">${sym(k)}</a>`}).join('');
 const ticks=Array.from({length:60},(_,i)=>{const a=i*Math.PI/30,r1=i%5?30.5:29;return `<line x1="${50+r1*Math.cos(a)}" y1="${50+r1*Math.sin(a)}" x2="${50+32*Math.cos(a)}" y2="${50+32*Math.sin(a)}" stroke="currentColor" stroke-width="${i%5?.25:.5}"/>`}).join('');
 const rom=['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI'].map((x,i)=>{const a=-Math.PI/2+i*Math.PI/6;return `<text x="${50+25*Math.cos(a)}" y="${50+25*Math.sin(a)+1.4}" text-anchor="middle" font-family="Cinzel,serif" font-size="3.6" fill="currentColor">${x}</text>`}).join('');
 const feat=h2.feats.map((f,i)=>`<section class="fx ${i%2?'rev':''}"><div class="fxt"><div class="kick">${esc(f[0])}</div><h2>${esc(f[1])}</h2><ul class="ticks">${f[2].map(x=>`<li>${esc(x)}</li>`).join('')}</ul><a class="btn ghost" href="${f[4]}">${esc(f[3])} →</a></div>
  <a class="fxi" href="${f[4]}" tabindex="-1" aria-hidden="true"><img data-src="img/feat-${f[5]}-${L}.webp" alt="" width="1200" height="760" decoding="async" onerror="this.parentNode.classList.add('noimg')"></a></section>`).join('');
 {const rg=$('.ring',el);if(rg.querySelector('svg'))rg.insertAdjacentHTML('beforeend',ring);else rg.innerHTML=`<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="48" fill="none" stroke="currentColor" stroke-width=".3" opacity=".5"/><circle cx="50" cy="50" r="33" fill="none" stroke="currentColor" stroke-width=".6"/><circle cx="50" cy="50" r="22" fill="none" stroke="currentColor" stroke-width=".25" opacity=".6"/>${ticks}${rom}
  <g class="hands"><path class="mh" d="M50 50 50 33" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><path class="hh" d="M50 50 61 56" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></g><circle cx="50" cy="50" r="1.6" fill="currentColor"/></svg>${ring}`}
 el.insertAdjacentHTML('beforeend',`
  <section class="cont" id="cont" aria-labelledby="cont-h"></section>
  <section class="today" id="today" aria-labelledby="today-h"></section>
  <section class="tarot" id="tarot" aria-labelledby="tarot-h"></section>
  <section class="qzcta"><div><h2>${esc(eng.e().quizH)}</h2><p class="sub">${esc(eng.e().quizS)}</p></div><a class="btn" href="#/teste">${esc(eng.e().quizNav)}</a></section>
  <section class="statsbar">${h2.stats(S.STATS).map(([v,l])=>`<div><b>${v.toLocaleString(L==='pt'?'pt-BR':'en')}</b><span>${esc(l)}</span></div>`).join('')}</section>
  ${feat}
  <section class="duo"><div class="panel support"><div class="kick">${esc(h2.supK)}</div><h2>${esc(h2.supT)}</h2><p class="sub">${esc(h2.supP)}</p><div class="payopts"><div class="payopt"><a class="btn" href="${LINKS.apoia}" target="_blank" rel="noopener">${ICON.apoia}${esc(h2.supA)}</a><p class="muted sm">${esc(h2.supAN)}</p></div>${L==='pt'?`<div class="payopt"><a class="btn ghost" href="${LINKS.live}" target="_blank" rel="noopener">${ICON.live}${esc(h2.supB)}</a><p class="muted sm">${esc(h2.supLN)}</p></div>`:''}</div></div>
   <div class="panel dsc"><div class="kick">${esc(h2.dsK)}</div><h2>${esc(h2.dsT)}</h2><p class="sub">${esc(h2.dsP)}</p><div class="dsrow"><span class="gicon" id="gicon"></span><div><b id="gname">Project Beyonders &amp; Mysteries</b><div class="muted sm" id="gcount">&nbsp;</div></div></div><a class="btn" href="discord/" data-discord>${ICON.discord}<span class="lbl">${esc(h2.dsB)}</span></a>${socialRow(L,'hsocial')}</div></section>`);
 {const im=[...el.querySelectorAll('img[data-src]')],go=i=>{i.src=i.dataset.src;i.removeAttribute('data-src')};if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){io.unobserve(e.target);go(e.target)}}),{rootMargin:'300px'});im.forEach(i=>io.observe(i))}else im.forEach(go)}
 bindSocial(el);import('./more.js').then(m=>{if(el.isConnected)m.homeContinue($('#cont',el))}).catch(()=>{$('#cont',el)?.remove()});{const td=$('#today',el);if(td){if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>{if(es.some(x=>x.isIntersecting)){io.disconnect();if(td.isConnected)eng.today(td)}},{rootMargin:'100px 0px'});io.observe(td);addClean(()=>io.disconnect())}else eng.today(td)}}tarot($('#tarot',el));setTimeout(()=>{if(el.isConnected)tour()},900);
 // relógio com a hora local
 const now=new Date(),mm=now.getMinutes(),hh=now.getHours()%12;const mh=$('.mh',el),hhd=$('.hh',el);
 if(mh&&hhd){mh.setAttribute('transform',`rotate(${mm*6} 50 50)`);hhd.setAttribute('d','M50 50 50 39');hhd.setAttribute('transform',`rotate(${hh*30+mm/2} 50 50)`)}
 discordInfo().then(i=>{if(!i||!el.isConnected)return;const g=i.guild||{};$('#gname',el).textContent=g.name||'';$('#gcount',el).textContent=t().social.members(i.approximate_member_count??'—',i.approximate_presence_count??'—');
  if(g.icon)$('#gicon',el).innerHTML=`<img src="https://cdn.discordapp.com/icons/${g.id}/${g.icon}.png?size=96" alt="" width="48" height="48">`});
}

// ---------- login ----------
async function login(el,_,c){const s=t().auth;
 if(store.user()){location.hash='#/fichas';return}
 // a conta ainda está carregando (o Firebase só baixa quando precisa): espera, em vez de dizer que o login não existe
 if(c.mode===undefined){el.innerHTML=`<p class="empty"><span class="spin"></span> ${esc(t().load)}</p>`;await boot();if(store.user()){location.hash='#/fichas';return}}
 if(c.mode!=='cloud'){const cf=window.BM_FIREBASE&&window.BM_FIREBASE.apiKey;el.innerHTML=`<div class="auth"><h1>${esc(s.title)}</h1><p class="notice">${esc(cf?(L==='pt'?'Não foi possível conectar ao serviço de login agora. Confira a internet ou se um bloqueador está impedindo o site, e tente de novo. Suas fichas deste aparelho continuam salvas.':'Could not reach the sign-in service right now. Check your connection or whether a blocker is stopping the site, and try again. Sheets on this device are still saved.'):s.local)}</p>${cf?`<button class="btn" type="button" onclick="location.reload()">${L==='pt'?'Tentar de novo':'Try again'}</button> `:''}<a class="btn" href="#/fichas">${esc(t().nav.sheets)}</a></div>`;return}
 let up=false,keepM='';
 // itens 818, 926, 939: o erro aparece junto do campo que o causou, ligado por aria-describedby e aria-invalid; o e-mail digitado fica ao trocar entre entrar e criar conta
 const FLD={'auth/invalid-email':'em','auth/user-not-found':'em','auth/email-already-in-use':'em','auth/missing-email':'em','auth/wrong-password':'pw','auth/weak-password':'pw','auth/missing-password':'pw','auth/invalid-credential':'pw'};
 const draw=()=>{el.innerHTML=`<div class="auth panel"><h1 style="font-size:32px">${esc(up?s.up:s.title)}</h1><p class="sub">${esc(s.sub)}</p>
  <button class="btn gbtn" id="g" type="button"><svg width="18" height="18" viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9 3.6l6.7-6.7C35.6 2.4 30.2 0 24 0 14.6 0 6.6 5.4 2.6 13.2l7.8 6c1.9-5.6 7.2-9.7 13.6-9.7z"/><path fill="#4285F4" d="M46.1 24.6c0-1.6-.1-3.1-.4-4.6H24v9h12.4c-.5 2.9-2.2 5.3-4.6 6.9l7.4 5.8c4.3-4 6.9-9.9 6.9-17.1z"/><path fill="#FBBC05" d="M10.4 28.8c-.5-1.4-.8-3-.8-4.8s.3-3.3.8-4.8l-7.8-6C.9 16.4 0 20.1 0 24s.9 7.6 2.6 10.8l7.8-6z"/><path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.4-5.8c-2.1 1.4-4.8 2.3-8.5 2.3-6.4 0-11.7-4.1-13.6-9.7l-7.8 6C6.6 42.6 14.6 48 24 48z"/></svg>${esc(s.google)}</button>
  <div class="or">${esc(s.or)}</div>
  <form id="fm" novalidate>${up?`<label class="f">${esc(s.name)}<input type="text" id="nm" autocomplete="nickname" maxlength="40"></label>`:''}
   <label class="f">${esc(s.email)}<input type="email" id="em" autocomplete="email" required value="${esc(keepM)}" aria-describedby="er-em"></label><p class="err fer" id="er-em" role="alert"></p>
   <label class="f">${esc(s.pass)}<input type="password" id="pw" autocomplete="${up?'new-password':'current-password'}" required minlength="6" aria-describedby="er-pw"></label><p class="err fer" id="er-pw" role="alert"></p>
   <p class="err" id="er" role="alert"></p><button class="btn" style="width:100%" type="submit">${esc(up?s.up:s.in)}</button></form>
  <div class="row" style="justify-content:space-between;margin-top:14px"><button class="link" id="sw" type="button">${esc(up?s.toIn:s.toUp)}</button>${up?'':`<button class="link" id="fg" type="button">${esc(s.forgot)}</button>`}</div></div>`;
  const er=$('#er',el),clr=()=>{['em','pw'].forEach(k=>{const i=$('#'+k,el);if(i)i.removeAttribute('aria-invalid');$('#er-'+k,el).textContent=''});er.textContent=''},
   fail=e=>{console.warn(e);clr();const msg=s.errs[e&&e.code]||s.errs.def,f=FLD[e&&e.code];if(f){const i=$('#'+f,el);i.setAttribute('aria-invalid','true');$('#er-'+f,el).textContent=msg;i.focus()}else er.textContent=msg};
  $('#g',el).onclick=async()=>{er.textContent='';try{await store.signIn.google()}catch(e){fail(e)}};
  $('#sw',el).onclick=()=>{keepM=$('#em',el).value;up=!up;draw()};
  const fg=$('#fg',el);if(fg)fg.onclick=async()=>{const m=$('#em',el).value.trim();if(!m){fail({code:'auth/invalid-email'});return}try{await store.signIn.reset(m);er.textContent='';toast(s.sent)}catch(e){fail(e)}};
  $('#fm',el).onsubmit=async e=>{e.preventDefault();clr();const m=$('#em',el).value.trim(),p=$('#pw',el).value;
   if(!m||!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(m)){fail({code:'auth/invalid-email'});return}if(p.length<6){fail({code:up?'auth/weak-password':'auth/missing-password'});return}
   try{if(up)await store.signIn.create(m,p,($('#nm',el).value||'').trim());else await store.signIn.email(m,p)}catch(x){fail(x)}}};
 draw();
}
async function account(el){const s=t().acct;const u=store.user();if(!u){location.hash='#/entrar';return}
 el.innerHTML=`<div class="auth panel"><h1 style="font-size:32px">${esc(s.title)}</h1><p class="sub">${esc(u.email)}</p>
  <form id="fm"><label class="f">${esc(s.name)}<input type="text" id="nm" maxlength="40" value="${esc(u.name)}"></label><button class="btn ghost" type="submit">${esc(s.save)}</button></form>
  <hr style="border:0;border-top:1px solid var(--line2);margin:20px 0"><div id="acst" class="acst"><p class="muted sm"><span class="spin"></span></p></div>
  <hr style="border:0;border-top:1px solid var(--line2);margin:20px 0"><button class="btn bad" id="out" type="button">${esc(s.out)}</button><div id="acdel"></div></div>`;
 import('./acct.js').then(m=>m.panel(el,{store})).catch(e=>console.warn(e));
 $('#fm',el).onsubmit=async e=>{e.preventDefault();const v=$('#nm',el).value.trim();if(!v)return;await store.rename(v);toast(s.saved);frame()};
 $('#out',el).onclick=async()=>{await store.signIn.out();location.hash='#/'};
}

// ---------- lista de fichas ----------
function seqLabel(m){const s=t();if(m.seq===null||m.seq===undefined)return s.sheets.noPotion;return `${N(m.seqName||'')} · ${s.wiz.seq} ${m.seq}`}
export function sheetCard(m,actions=''){const s=t().sheets;
 return `<div class="panel"><a class="sc" href="#/ficha/${encodeURIComponent(m.id)}"><div class="sy${m.ico?' pic':''}">${m.ico&&/^data:image\/(webp|jpeg|png);base64,/.test(m.ico)?`<img src="${m.ico}" alt="" width="56" height="56">`:sym(m.path||'Fool')}</div><div style="min-width:0"><h3>${esc(m.name||s.unnamed)}</h3><div class="meta">${esc(pathName(m.path||'Fool'))}</div><div class="meta">${esc(seqLabel(m))}</div>${m.campaign?`<span class="badge">${esc(s.camp)}</span>`:''}${m.local?`<span class="badge dim">${esc(t().sheets.localBadge)}</span>`:''}</div></a>${Array.isArray(m.tags)&&m.tags.length?`<div class="tagl">${m.tags.map(x=>`<button type="button" class="tg" data-tgf="${esc(x)}">${esc(x)}</button>`).join('')}</div>`:''}${miniStats(m.sum)}${actions}</div>`}
function miniStats(sm){if(!sm||sm.integ==null)return '';const st=t().camp.stats;const pct=(a,b)=>b?Math.max(0,Math.min(100,Math.round(a/b*100))):0;
 return `<div class="bars"><div title="${esc(st.free)}"><span>${esc(st.free)}</span><i><u style="width:${pct(sm.free,sm.integ)}%"></u></i><b>${sm.free??'—'}/${sm.integ}</b></div><div title="${esc(st.spi)}"><span>${esc(st.spi)}</span><i class="sp"><u style="width:${pct(sm.spiCur,sm.spi)}%"></u></i><b>${sm.spiCur??'—'}/${sm.spi??0}</b></div><div title="${esc(st.det)}"><span>${esc(st.det)}</span><i class="dt"><u style="width:${pct(sm.detT,sm.det)}%"></u></i><b>${sm.detT??'—'}/${sm.det??'—'}</b></div></div>`}
async function sheets(el,_,c){const s=t().sheets;const u=store.user();
 let list=[],trash=[];try{list=await store.listSheets()}catch(e){console.error(e)}try{trash=await store.listTrash()}catch(e){console.warn(e)}
 const arch=list.filter(m=>m.archived);list=list.filter(m=>!m.archived);
 let srt='rec';try{srt=localStorage.getItem('bm-lsort')||'rec'}catch(e){}
 const byName=(a,b)=>String(a.name||'').localeCompare(String(b.name||''),L==='pt'?'pt-BR':'en',{sensitivity:'base'});
 if(srt==='name')list.sort(byName);else if(srt==='seq')list.sort((a,b)=>((a.seq??10)-(b.seq??10))||byName(a,b));const AR=L==='pt'?{b:'Arquivar',u:'Desarquivar',h:'Arquivadas',n:'Personagens mortos ou aposentados. Nada foi apagado: abra, desarquive ou exporte quando quiser.',ok:'Ficha arquivada.',uo:'Ficha de volta à lista.'}:{b:'Archive',u:'Unarchive',h:'Archived',n:'Dead or retired characters. Nothing was deleted: open, unarchive or export them whenever you like.',ok:'Sheet archived.',uo:'Sheet back on the list.'};
 const nLocal=u?store.local.count():0;const TG=L==='pt'?{b:'Etiquetas',l:'Etiquetas, separadas por vírgula (até 6)',ph:'ex.: principal, one-shot',sv:'Salvar',cn:'Cancelar',f:x=>`Só a etiqueta “${x}”`,all:'Mostrar todas',ok:'Etiquetas salvas.'}:{b:'Tags',l:'Tags, separated by commas (up to 6)',ph:'e.g. main, one-shot',sv:'Save',cn:'Cancel',f:x=>`Only the “${x}” tag`,all:'Show all',ok:'Tags saved.'};
 el.innerHTML=`<div class="head"><div><div class="kick">B&amp;M Online</div><h1>${esc(s.title)}</h1><p class="sub">${esc(s.sub)}</p></div>
  <div class="row"><a class="btn ghost sm help" href="#/faq/lost" aria-label="${esc(L==='pt'?'Ajuda desta tela':'Help for this screen')}" title="${esc(L==='pt'?'Ajuda desta tela':'Help for this screen')}">?</a><a class="btn" href="#/criar">${esc(s.newW)}</a><button class="btn ghost" id="blank" type="button">${esc(s.newB)}</button><button class="btn ghost" id="pre" type="button" aria-expanded="false" aria-controls="prebox">${esc(s.preB)}</button><button class="btn ghost" id="imp" type="button">${esc(s.imp)}</button>${list.length||arch.length?`<button class="btn ghost" id="expall" type="button">${esc(L==='pt'?'Exportar todas':'Export all')}</button>`:''}</div></div>
  ${!u?`<div class="notice">${esc(s.localNote)} ${c.mode==='cloud'?`<a href="#/entrar">${esc(s.localSign)}</a>`:''}</div>`:''}
  ${nLocal?`<div class="notice row"><span class="sp">${esc(s.move(nLocal))}</span><button class="btn sm" id="mv" type="button">${esc(s.moveBtn)}</button></div>`:''}
  <div id="prebox" hidden class="panel" style="margin-bottom:18px"><h3>${esc(s.preT)}</h3><p class="sub sm">${esc(s.preSub)}</p><div class="pregrid">${PREGENS.map((g,i)=>{const tx=L==='pt'?g[4]:g[5];return `<button type="button" class="pre" data-pre="${i}"><span class="sy">${sym(g[0])}</span><span><b>${esc(g[2])}</b><span class="meta">${esc(pathName(g[0]))} · ${esc(s.seq9)}</span><span class="sm">${esc(tx[0])}</span></span></button>`}).join('')}</div></div>
  <div id="impbox" hidden class="panel" style="margin-bottom:18px"><h3>${esc(s.impT)}</h3><p class="sub sm">${esc(s.impSub)}</p><textarea id="impt" spellcheck="false"></textarea><label class="sm" style="display:block;margin:6px 0">${esc(L==='pt'?'Ou escolha o arquivo de “Exportar todas”:':'Or pick the “Export all” file:')} <input type="file" id="impf" accept=".json,application/json"></label><p class="err" id="impe"></p><button class="btn" id="impgo" type="button">${esc(s.impGo)}</button></div>
  ${list.length>3?`<label class="fl lsort" style="max-width:260px;margin:0 0 12px">${esc(L==='pt'?'Ordenar por':'Sort by')}<select id="lsort">${[['rec',L==='pt'?'Editadas por último':'Last edited'],['name',L==='pt'?'Nome':'Name'],['seq',L==='pt'?'Sequência (mais alta primeiro)':'Sequence (highest first)']].map(([k,v])=>`<option value="${k}" ${k===srt?'selected':''}>${esc(v)}</option>`).join('')}</select></label>`:''}
  ${list.length>6?`<label class="fl" style="max-width:360px;margin:0 0 12px">${esc(L==='pt'?'Filtrar por nome, Caminho ou Sequência':'Filter by name, Pathway or Sequence')}<input id="lq" type="search" autocomplete="off"></label>`:''}
  <div id="bkp"></div>
  <div class="grid" id="list">${list.length?list.map(m=>sheetCard(m,`<div class="cardact"><span class="muted sm sp">${esc(s.upd)} ${esc(fmtDate(m.updated))}</span><button class="btn ghost sm" data-card="${esc(m.id)}" type="button">${esc(eng.e().cardBtn)}</button><button class="btn ghost sm" data-dup="${esc(m.id)}" type="button">${esc(s.dup)}</button><button class="btn ghost sm" data-tags="${esc(m.id)}" type="button">${esc(TG.b)}</button><button class="btn ghost sm" data-arc="${esc(m.id)}" type="button">${esc(AR.b)}</button><button class="btn bad sm" data-del="${esc(m.id)}" type="button">${esc(s.del)}</button></div>`)).join(''):arch.length?'':emptyState('sheets')}</div>
  ${arch.length?`<details class="panel arch" id="arch" style="margin-top:22px"><summary><b>${esc(AR.h)}</b> <span class="muted sm">· ${arch.length}</span></summary><p class="sub sm">${esc(AR.n)}</p><div class="grid">${arch.map(m=>sheetCard(m,`<div class="cardact"><span class="muted sm sp">${esc(s.upd)} ${esc(fmtDate(m.updated))}</span><button class="btn ghost sm" data-unarc="${esc(m.id)}" type="button">${esc(AR.u)}</button></div>`)).join('')}</div></details>`:''}
  ${trash.length?`<details class="panel trash" id="trash" style="margin-top:22px"><summary><b>${esc(s.trash)}</b> <span class="muted sm">· ${trash.length}</span></summary><p class="sub sm">${esc(s.trashNote)}</p>${trash.map(m=>`<div class="row" style="border-top:1px solid var(--line);padding:8px 0;flex-wrap:wrap"><span class="sp">${esc(m.name||s.unnamed)} <span class="muted sm">· ${esc(pathName(m.path||'Fool'))} · ${esc(s.daysLeft(store.trashLeft(m)))}</span></span><span class="row"><button class="btn sm" data-rst="${esc(m.id)}" type="button">${esc(s.restore)}</button><button class="btn bad sm" data-prg="${esc(m.id)}" type="button">${esc(s.purge)}</button></span></div>`).join('')}</details>`:''}`;
 $('#blank',el).onclick=async e=>{e.currentTarget.disabled=true;const id=await store.createSheet({name:'',path:'Fool',seq:9,seqName:'Seer',tier:'Low Sequence',sum:{}},{});eng.ev('sheet');location.hash='#/ficha/'+encodeURIComponent(id)};
 $('#pre',el).onclick=e=>{const bx=$('#prebox',el);bx.hidden=!bx.hidden;e.currentTarget.setAttribute('aria-expanded',String(!bx.hidden));if(!bx.hidden)bx.querySelector('button').focus()};
 if(_&&_[0]==='prontos'){history.replaceState(null,'','#/fichas');$('#pre',el).click()}
 $('#prebox',el).onclick=async e=>{const b=e.target.closest('[data-pre]');if(!b)return;b.disabled=true;const g=PREGENS[+b.dataset.pre],tx=L==='pt'?g[4]:g[5];
  const d={name:g[2],path:g[0],tier:'Low Sequence',arch1:g[3],who:tx[0],want:tx[1],stops:tx[2],pregen:1};
  try{const id=await store.createSheet({name:g[2],path:g[0],seq:9,seqName:g[1],tier:'Low Sequence',sum:{}},d);eng.ev('sheet');location.hash='#/ficha/'+encodeURIComponent(id)}catch(x){console.error(x);toast(t().sheet.err);b.disabled=false}};
 $('#impf',el).onchange=async e=>{const f=e.target.files&&e.target.files[0];if(!f)return;if(f.size>8e6){$('#impe',el).textContent=s.impErr;return}$('#impt',el).value=await f.text()};
 $('#imp',el).onclick=()=>{$('#impbox',el).hidden=!$('#impbox',el).hidden;$('#impt',el).focus()};
 $('#impgo',el).onclick=async()=>{try{const d=JSON.parse($('#impt',el).value.trim());
   if(d&&d.bm==='fichas'&&Array.isArray(d.sheets)){let n=0;for(const x of d.sheets){if(!x||typeof x!=='object'||!x.attr)continue;delete x._id;await store.createSheet({name:x.name||'',path:x.path||'Fool',seq:null,seqName:'',tier:x.tier||'',sum:{}},x);n++}if(!n)throw 0;toast(L==='pt'?(n===1?'1 ficha importada como nova':`${n} fichas importadas como novas`):(n===1?'1 sheet imported as new':`${n} sheets imported as new`));render();return}
   if(!d||typeof d!=='object'||!d.attr)throw 0;delete d._id;
   const id=await store.createSheet({name:d.name||'',path:d.path||'Fool',seq:null,seqName:'',tier:d.tier||'',sum:{}},d);location.hash='#/ficha/'+encodeURIComponent(id)}catch(e){$('#impe',el).textContent=s.impErr}};
 // Exporta todas as fichas (as deste aparelho e as da conta) num arquivo JSON que o Importar lê de volta.
 const ex=$('#expall',el);if(ex)ex.onclick=async()=>{ex.disabled=true;try{const all=[];for(const m of [...list,...arch]){try{const o=await store.getSheet(m.id);if(o&&o.data)all.push({...o.data,name:o.name||o.data.name||'',path:o.path||o.data.path||'Fool'})}catch(e){}}
   const b=new Blob([JSON.stringify({bm:'fichas',v:1,at:new Date().toISOString(),sheets:all},null,1)],{type:'application/json'});const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='bm-fichas-'+new Date().toISOString().slice(0,10)+'.json';document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1500);toast(L==='pt'?(all.length===1?'1 ficha exportada':`${all.length} fichas exportadas`):(all.length===1?'1 sheet exported':`${all.length} sheets exported`))}finally{ex.disabled=false}};
 const ls=$('#lsort',el);if(ls)ls.onchange=()=>{try{localStorage.setItem('bm-lsort',ls.value)}catch(e){}render()};
 const lq=$('#lq',el);if(lq)lq.oninput=()=>{const v=lq.value.trim().toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');$$('#list > .panel',el).forEach(c=>{c.hidden=!!v&&!c.textContent.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').includes(v)})};
 import('./more.js').then(async m=>{await m.autoBackup();if(el.isConnected)m.backupPanel($('#bkp',el),(meta,d)=>store.createSheet(meta,d),()=>render())}).catch(()=>{});
 const mv=$('#mv',el);if(mv)mv.onclick=async()=>{mv.disabled=true;const n=await store.importLocal(store.local.list().map(x=>x.id));toast(s.moved(n));render()};
 const tgFilter=v=>{let bar=$('#tgfb',el);if(!v){if(bar)bar.remove();$$('#list > .panel',el).forEach(p=>p.classList.remove('tgx'));return}
  if(!bar){bar=document.createElement('p');bar.id='tgfb';bar.className='notice row';$('#list',el).before(bar)}
  bar.innerHTML=`<span class="sp">${esc(TG.f(v))}</span><button class="btn ghost sm" type="button" data-tgclr="1">${esc(TG.all)}</button>`;
  $$('#list > .panel',el).forEach(p=>p.classList.toggle('tgx',![...p.querySelectorAll('[data-tgf]')].some(x=>x.dataset.tgf===v)))};
 el.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;
  if(b.dataset.tgf!==undefined){tgFilter(b.dataset.tgf);return}if(b.dataset.tgclr){tgFilter('');return}
  if(b.dataset.tags){const m=list.find(x=>x.id===b.dataset.tags);const card=b.closest('.panel');if(!m||!card||card.querySelector('.tgform'))return;
   const f=document.createElement('form');f.className='tgform';f.innerHTML=`<label class="f sm">${esc(TG.l)}<input type="text" maxlength="160" placeholder="${esc(TG.ph)}" value="${esc((m.tags||[]).join(', '))}"></label><div class="row"><button class="btn sm" type="submit">${esc(TG.sv)}</button><button class="btn ghost sm" type="button" data-tgno="1">${esc(TG.cn)}</button></div>`;
   card.appendChild(f);const inp=f.querySelector('input');inp.focus();
   f.onsubmit=async ev=>{ev.preventDefault();try{m.tags=await store.setTags(m.id,inp.value.split(','));toast(TG.ok);render()}catch(x){console.error(x);toast(t().sheet.err)}};return}
  if(b.dataset.tgno){b.closest('.tgform')?.remove();return}
  if(b.dataset.arc){b.disabled=true;try{await store.archiveSheet(b.dataset.arc,true);import('./more.js').then(m=>m.dropRecent(b.dataset.arc)).catch(()=>{});const aid=b.dataset.arc;toast(AR.ok,{label:L==='pt'?'Desfazer':'Undo',fn:async()=>{await store.archiveSheet(aid,false);render()}});render()}catch(x){console.error(x);toast(t().sheet.err);b.disabled=false}return}
  if(b.dataset.unarc){b.disabled=true;try{await store.archiveSheet(b.dataset.unarc,false);toast(AR.uo);render()}catch(x){console.error(x);toast(t().sheet.err);b.disabled=false}return}
  if(b.dataset.card){const m=list.find(x=>x.id===b.dataset.card);if(m)eng.sheetCardDialog(m);return}
  if(b.dataset.dup){const o=await store.getSheet(b.dataset.dup);if(!o)return;const {data,id,owner,ownerName,created,updated,campaign,gm,local,...meta}=o;meta.name=(meta.name||s.unnamed)+' (2)';const d=Object.assign({},data,{name:meta.name});await store.createSheet(meta,d,local?'local':'cloud');render()}
  if(b.dataset.del){const box=b.parentElement;box.innerHTML=`<span class="sp sm" style="color:var(--bad)">${esc(s.mvQ)}</span><button class="btn bad sm" data-delok="${esc(b.dataset.del)}" type="button">${esc(s.mvYes)}</button><button class="btn ghost sm" data-delno="1" type="button">${esc(s.no)}</button>`}
  if(b.dataset.delok){const did=b.dataset.delok;await store.deleteSheet(did);import('./more.js').then(m=>m.dropRecent(did)).catch(()=>{});toast(s.trashed,{label:L==='pt'?'Desfazer':'Undo',fn:async()=>{await store.restoreSheet(did);toast(s.restored);render()}});render()}
  if(b.dataset.rst){b.disabled=true;await store.restoreSheet(b.dataset.rst);toast(s.restored);render()}
  if(b.dataset.prg){const box=b.parentElement;box.innerHTML=`<span class="sp sm" style="color:var(--bad)">${esc(s.purgeQ)}</span><button class="btn bad sm" data-prgok="${esc(b.dataset.prg)}" type="button">${esc(s.purge)}</button><button class="btn ghost sm" data-delno="1" type="button">${esc(s.no)}</button>`}
  if(b.dataset.prgok){await store.purgeSheet(b.dataset.prgok);render()}
  if(b.dataset.delno)render()});
}

// ---------- ficha aberta ----------
async function publicView(el,[id]){const s=eng.e();let o=null;try{o=await store.getPublicSheet(id)}catch(e){}
 if(!o){el.innerHTML=`<p class="notice bad">${esc(s.pubNo)}</p><a class="btn ghost" href="#/">${esc(t().nav.home)}</a>`;return}
 el.innerHTML=`<div class="sheetbar"><h1 class="sp" style="font-size:var(--bm-fs-xl);margin:0">${esc(o.name||t().sheets.unnamed)}</h1><a class="btn sm" href="#/criar">${esc(s.pubMake)}</a></div><div class="notice">${esc(s.pubNote)}${o.ownerName?' · '+esc(o.ownerName):''}${o.updated?` · ${esc(L==='pt'?'atualizada':'updated')} ${esc(fmtDate(o.updated.toMillis?o.updated.toMillis():o.updated))}`:''}</div><div id="fb"></div>`;
 const sh=mountSheet($('#fb',el),{data:o.data||{},onState:()=>{}});addClean(()=>{try{sh.destroy()}catch(e){}})}
const QK='bm_q_';
const qGet=id=>{try{return JSON.parse(localStorage.getItem(QK+id)||'null')}catch(e){return null}};
const qPut=(id,p)=>{try{localStorage.setItem(QK+id,JSON.stringify(p))}catch(e){}};
const qDel=id=>{try{localStorage.removeItem(QK+id)}catch(e){}};
// Ícone da aba: símbolo do Caminho da ficha aberta (dourado), de volta ao padrão ao sair
function setPathIcon(path){const l=document.querySelector('link[rel="icon"]');if(!l)return;if(!l.dataset.def)l.dataset.def=l.getAttribute('href');
 const svg=path&&sym(path);if(!svg){l.setAttribute('href',l.dataset.def);l.setAttribute('type','image/svg+xml');return}
 const x=svg.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ').replace(/currentColor/g,'#c9a45c');l.setAttribute('href','data:image/svg+xml,'+encodeURIComponent(x))}
async function sheetView(el,[id]){const s=t().sheet;const u=store.user();
 let o=null;try{o=await store.getSheet(id)}catch(e){console.warn(e)}
 if(!o){el.innerHTML=`<p class="notice bad">${esc(s.notFound)}</p><a class="btn ghost" href="#/fichas">← ${esc(s.back)}</a>`;return}
 const ro=!o.local&&u&&o.owner!==u.uid;
 if(!ro)import('./more.js').then(m=>m.touchRecent({id,name:o.name,path:o.path,seq:o.seq,seqName:o.seqName})).catch(()=>{});
 core().then(()=>{if(el.isConnected)setPathIcon(o.path)}).catch(()=>{});addClean(()=>setPathIcon(null));
 let camps=[];if(!o.local&&!ro&&store.cloud()){try{camps=(await store.myCampaigns())}catch(e){}}
 el.innerHTML=`<div class="sheetbar"><a class="btn ghost sm" id="bk" ${ro?'data-ro="1"':''} href="${ro&&o.campaign?'#/campanha/'+encodeURIComponent(o.campaign):'#/fichas'}">← ${esc(ro?t().nav.camps:s.back)}</a><h2 class="sp" id="nmh">${esc(o.name||t().sheets.unnamed)}</h2>
  ${!o.local&&!ro?`<label class="row sm">${esc(s.camp)} <select id="cp"><option value="">${esc(s.none)}</option>${camps.map(c=>`<option value="${esc(c.id)}" ${o.campaign===c.id?'selected':''}>${esc(c.name)}</option>`).join('')}</select></label>`:''}
  ${!o.local&&!ro?`<button class="btn ghost sm" type="button" id="pub" aria-pressed="${o.pub?'true':'false'}">${esc(o.pub?eng.e().pubStop:eng.e().pubBtn)}</button><button class="btn ghost sm" type="button" id="shw" aria-pressed="${o.pub&&o.show?'true':'false'}" ${o.pub?'':'hidden'}>${esc(o.pub&&o.show?soc.tx().showStop:soc.tx().showBtn)}</button>`:''}
  <span class="status" id="st" data-k="${ro?'':o.local?'local':'saved'}">${ro?'':esc(o.local?s.local:s.saved)}</span>${!o.local&&!ro?`<span class="sm muted lsync" id="lsync" data-ts="${o.updated||''}" data-dev="${esc(o.dev||'')}"></span> <a class="sm" href="#/copias/${encodeURIComponent(o.id)}">${L==='pt'?'Cópias':'Copies'}</a>`:''}</div>
  ${ro?`<div class="notice">${esc(s.ro)}</div>`:''}<div id="cnb"></div><div id="fb"></div>`;
 if(!ro)import('./rv.js').then(m=>m.mount($('#cnb',el)&&$('#cnb',el).parentNode.insertBefore(document.createElement('div'),$('#cnb',el)),o)).catch(()=>{});
 if(!o.local&&o.campaign&&store.cloud()){Promise.all([import('./camp.js'),core().catch(()=>null)]).then(([m])=>{let CC=null;try{addClean(store.watchCampaign(o.campaign,C=>{CC=C;window._bmC=C;window._bmGmLockV=!!C.lockB;window._bmHideRV=!!C.hideR&&!(store.user()&&C.gm===store.user().uid);window._bmCbV=!!(C.ord&&Array.isArray(C.ord.l)&&C.ord.l.length);const gv=[...((store.user()&&C.give&&C.give[store.user().uid])||[]),...m.txIn(C,store.user())];window._bmGiveV=gv;if(window._bmSheet)window._bmSheet.send({bmGmLock:!!C.lockB,bmGive:gv,bmHideR:!!window._bmHideRV,bmCombat:window._bmCbV});m.rememberNext(o.campaign,C);const b=$('#cnb',el);if(b){const v=(C.valid||{})[id];b.innerHTML=(v?`<p class="sm vldp"><span class="badge vld">${esc(L==='pt'?'Ficha validada pelo Mestre em ':'Sheet validated by the GM on ')}${esc(new Date(v).toLocaleDateString(L==='pt'?'pt-BR':'en-GB'))}</span></p>`:'')+m.campNote(C,o.name,(store.user()||{}).uid)}},()=>{}))}catch(e){}
  // “Rolar na minha ficha”: manda o pedido do Mestre para o rolador da ficha aberta
  const b=$('#cnb',el);if(b)b.addEventListener('click',e=>{if(e.target.closest('[data-rqroll]')&&CC&&CC.req&&window._bmSheet)window._bmSheet.send({bmRoll:CC.req})})}).catch(()=>{})}
 const st=$('#st',el);let timer=null,pending=null,curCamp=o.campaign||null,rev=o.rev??0,held=null;
 const okSt=()=>{qDel(id);st.className='status ok';st.dataset.k=o.local?'local':'saved';st.textContent=o.local?s.local:s.saved;const ls=$('#lsync',el);if(ls){ls.dataset.ts=Date.now();ls.dataset.dev=devName();sheetbarText()}};sheetbarText();
 const showConflict=()=>{if($('#cf',el))return;const box=document.createElement('div');box.className='notice bad';box.id='cf';box.setAttribute('role','alert');
  box.innerHTML=`<p style="margin:0 0 8px">${esc(s.conflict)}</p><div class="row" style="flex-wrap:wrap"><button class="btn sm" type="button" id="cfk">${esc(s.keepBoth)}</button><button class="btn ghost sm" type="button" id="cfo">${esc(s.overwrite)}</button></div>`;
  $('.sheetbar',el).after(box);
  $('#cfk',box).onclick=async()=>{const p=held;if(!p)return;try{const meta={...p.meta,name:(p.meta.name||t().sheets.unnamed)+s.copySuffix};await store.createSheet(meta,{...p.data,name:meta.name},o.local?'local':'cloud');held=null;toast(s.keptCopy);render()}catch(x){console.error(x);toast(s.err)}};
  $('#cfo',box).onclick=async()=>{const p=pending||held;if(!p)return;try{rev=await store.saveSheet(id,{...p.meta,dev:devName()},p.data,{force:true});held=null;pending=null;box.remove();okSt()}catch(x){console.error(x);toast(s.err)}}};
 const flush=async()=>{if(!pending)return;const p=pending;if(held){held=p;pending=null;return}pending=null;st.className='status';st.textContent=s.saving;
  try{if(JSON.stringify(p.data).length>880000)throw Object.assign(new Error('big'),{big:1});const r=await store.saveSheet(id,{...p.meta,dev:devName()},p.data,{rev});if(r!=null)rev=r;lastMeta=p.meta;if(shown)store.refreshShow(id,p.meta).catch(()=>{});okSt()}
  catch(e){if(e.code==='conflict'){held=p;st.className='status bad';st.textContent=s.conflictSt;showConflict();return}
   if(!o.local&&!e.big&&(!navigator.onLine||/unavailable|offline|network/i.test((e.code||'')+' '+(e.message||'')))){qPut(id,p);pending=null;if(navigator.onLine)dispatchEvent(new Event('bm-cloud-down'));st.className='status warn';st.dataset.k='queued';st.textContent=s.queued;return}
   console.error(e);st.className='status bad';st.textContent=e.big?s.big:s.err}};
 // Fila de sincronização: sem rede, a gravação da nuvem fica guardada neste aparelho e é enviada quando a conexão volta.
 {const q=qGet(id);if(q&&!pending){pending=q;st.className='status warn';st.dataset.k='queued';st.textContent=s.queued}}
 const goOnline=async()=>{const q=qGet(id);if(!q)return;if(!pending)pending=q;qDel(id);await flush();if(st.dataset.k!=='queued')toast(s.synced)};
 addEventListener('online',goOnline);addClean(()=>removeEventListener('online',goOnline));if(navigator.onLine&&qGet(id))setTimeout(goOnline,500);
 let hadIco=!!((o.data||{}).ico),shown=!!(o.pub&&o.show),lastMeta={name:o.name,path:o.path,seq:o.seq,seqName:o.seqName,ico:o.ico};
 {const sb=$('#shw',el);if(sb)sb.onclick=async()=>{const on=!shown;sb.disabled=true;try{await store.setShow(id,on?lastMeta:null);shown=on;sb.setAttribute('aria-pressed',on?'true':'false');sb.textContent=on?soc.tx().showStop:soc.tx().showBtn;toast(on?soc.tx().showOn:soc.tx().showOff);if(on)eng.ev('show')}catch(x){console.error(x);toast(soc.tx().showFail)}sb.disabled=false}}
 {const pb=$('#pub',el);if(pb)pb.onclick=async()=>{const on=pb.getAttribute('aria-pressed')!=='true';pb.disabled=true;try{await store.setPublic(id,on);pb.setAttribute('aria-pressed',on?'true':'false');pb.textContent=on?eng.e().pubStop:eng.e().pubBtn;{const sb=$('#shw',el);if(sb){sb.hidden=!on;if(!on){shown=false;sb.setAttribute('aria-pressed','false');sb.textContent=soc.tx().showBtn}}}if(on){await copy(new URL('ver/?f='+encodeURIComponent(id),base()).href);toast(eng.e().pubOn)}else toast(eng.e().pubOff)}catch(x){console.error(x);toast(eng.e().pubFail)}pb.disabled=false}}
 let isNew=false;try{if(sessionStorage.getItem('bm-new')===id){sessionStorage.removeItem('bm-new');isNew=!ro}}catch(e){}
 if(isNew){const fb=$('#fb',el);fb.insertAdjacentHTML('beforebegin',`<p class="notice newtip" role="status">${esc(L==='pt'?'Personagem criado. Na aba Jogo, clique num atributo ou numa habilidade para rolar; o resultado aparece logo abaixo.':'Character created. On the Play tab, click an attribute or a skill to roll; the result shows right below.')} <span class="ntact">${$('#pub',el)?`<button class="btn sm" type="button" id="ntsh">${esc(L==='pt'?'Compartilhar ficha':'Share sheet')}</button>`:''}<a class="btn sm" href="#/campanhas">${esc(L==='pt'?'Enviar ao Mestre (entrar numa campanha)':'Send to the GM (join a campaign)')}</a><button class="btn ghost sm" type="button" id="ntx">${esc(L==='pt'?'Entendi':'Got it')}</button></span></p>`);$('#ntx',el).onclick=()=>$('.newtip',el)?.remove();
  {const b=$('#ntsh',el);if(b)b.onclick=()=>{const pb=$('#pub',el);if(pb){pb.scrollIntoView({block:'center'});pb.focus();pb.classList.add('pulse');setTimeout(()=>pb.classList.remove('pulse'),1600)}}}}
 const sh=mountSheet($('#fb',el),{data:o.data||{},tab:isNew?'play':'build',onState:(state,info)=>{if(ro)return;if(info&&info.ico&&hadIco===false){eng.ev('pic')}hadIco=!!(info&&info.ico);$('#nmh',el).textContent=state.name||t().sheets.unnamed;if(el.isConnected)document.title=(state.name||t().sheets.unnamed)+' · B&M Online';pending={meta:metaOf(info,state),data:state};clearTimeout(timer);timer=setTimeout(flush,1200)},
  onGiveItem:x=>import('./give.js').then(m=>m.giveItem(x,curCamp,store,sh)),
  onShare:j=>{if(!ro&&curCamp&&store.user())store.addJournal(curCamp,j.x,j.c).then(()=>toast(t().sheet.shared)).catch(()=>toast(t().err))},
  onRoll:(text,ch)=>{if(!ro&&curCamp&&store.user())(/^🔒 /.test(text)?store.addSecret(curCamp,text.slice(3),ch):store.addRoll(curCamp,text,ch)).catch(e=>{console.warn(e);if(/^🔒 /.test(text))toast(L==='pt'?'A rolagem secreta não foi enviada: as regras do Firestore precisam ser atualizadas pelo dono do site.':'The secret roll was not sent: the site owner needs to update the Firestore rules.')})}});
 window._bmSheet=sh;if(window._bmGmLockV!==undefined)sh.send({bmGmLock:window._bmGmLockV,bmGive:window._bmGiveV||[],bmHideR:!!window._bmHideRV,bmCombat:!!window._bmCbV});addClean(()=>{window._bmGmLockV=undefined;window._bmGiveV=undefined;sh.destroy();clearTimeout(timer);flush()});
 const cp=$('#cp',el);if(cp)cp.onchange=async()=>{const c=camps.find(x=>x.id===cp.value)||null;try{await store.attachSheet(id,c);curCamp=c?c.id:null;toast(c?t().camp.attached:'✓')}catch(e){console.error(e);toast(s.err)}};
 const unload=()=>flush();addEventListener('pagehide',unload);addClean(()=>removeEventListener('pagehide',unload));
 const bu=e=>{if(pending&&!o.local){flush();e.preventDefault();e.returnValue=''}};addEventListener('beforeunload',bu);addClean(()=>removeEventListener('beforeunload',bu));
}

// ---------- criação guiada ----------
const WKEY='bm-wiz';
// Pontos gratuitos de criação (7/5/3 de atributos, 13/8/5 de habilidades e os de antecedentes) ainda não distribuídos.
const freePts=i=>{const sum=o=>Object.values(o||{}).reduce((t,x)=>t+Math.max(0,(x.allot||0)-(x.used||0)),0);return {a:sum(i&&i.ag),b:sum(i&&i.ab),g:Math.max(0,((i&&i.bgT)||0)-((i&&i.bgTot)||0))}};
let _FD=null;
async function wizard(el,args=[]){const s=t().wiz;const {S}=await core();
 if(!_FD)_FD=fetch('data/fd.json').then(r=>r.json()).then(x=>{_FD=x;return x}).catch(()=>{_FD=null});
 let W;try{W=JSON.parse(localStorage.getItem(WKEY)||'null')}catch(e){}
 const want=args[0]&&S.P.some(x=>x[0]===args[0])?args[0]:null;
 if(!W||!W.d||want)W={step:want?1:0,d:{tier:'Low Sequence',path:want||'Fool',buy:0,det:1,detT:1}};
 if(want)history.replaceState(null,'','#/criar');
 let info=null;const saveW=()=>{try{localStorage.setItem(WKEY,JSON.stringify(W))}catch(e){}};
 el.innerHTML=`<div class="head"><div><div class="kick">B&amp;M Online</div><h1>${esc(s.title)}</h1><p class="sub">${esc(s.sub)} <a href="#/fichas/prontos">${esc(t().sheets.preLink)}</a></p></div><button class="btn ghost sm" id="rs" type="button">${esc(s.reset)}</button></div>
  <nav class="steps" id="steps" aria-label="${esc(s.title)}"></nav><div class="budget" id="bud">${esc(s.frameLoad)}</div><div id="body"></div><div id="fb" hidden></div><div class="wnav" id="wn"></div>`;
 const body=$('#body',el),fb=$('#fb',el);
 const sh=mountSheet(fb,{data:W.d,focus:['attr'],wiz:true,onReady:i=>{info=i;bud()},onState:(st,i)=>{W.d=st;info=i;saveW();bud();if(W.step===7)draw()}});
 addClean(()=>sh.destroy());
 const patch=p=>{Object.assign(W.d,p);saveW();sh.send({bmPatch:p})};
 const T=k=>S.TIERS[k];
 // Cada pendência aponta o passo que a resolve; as de passos ainda não alcançados não aparecem em vermelho.
 const stepOf=en=>/Determination/.test(en)?3:/ceiling|Supernatural Gift/.test(en)?4:/can't go above/.test(en)?5:/Sequence Points/.test(en)?2:/Out of range/.test(en)?6:7;
 let openIss=false;
 function bud(){if(!info){return}const w=info.warns||[],we=info.warnsEN||w;const items=w.map((x,i)=>({tx:x,st:stepOf(we[i]||'')}));
  const now=items.filter(x=>x.st<=W.step),later=items.filter(x=>x.st>W.step);
  const fr=freePts(info),frN=fr.a+fr.b+fr.g;
  const chip=!items.length?(frN>0&&W.step>=4?`<span class="later">${esc(s.freeShort(frN))}</span>`:info.left>0&&W.step>=7?`<span class="later">${esc(s.unspent(info.left).split('.')[0])}</span>`:`<span class="ok">${esc(s.ok)}</span>`):`<button type="button" class="isschip ${now.length?'bad':'later'}" id="issb" aria-expanded="${openIss}">${esc(now.length?s.issues(now.length):s.laterN(later.length))} ▾</button>`;
  $('#bud',el).innerHTML=`<span>${esc(s.left)}: <b class="${info.left<0?'bad':''}">${info.left}</b> / ${info.cu}</span><span>${info.seq===null?esc(t().sheets.noPotion):`${esc(s.seq)} <b>${info.seq}</b> · ${esc(N(info.name))}`}</span>${chip}
   ${items.length&&openIss?`<div class="isslist">${items.map(x=>`<div class="${x.st<=W.step?'bad':''}"><span>${esc(x.tx)}</span><button type="button" class="link" data-go="${x.st}">${esc(s.fixAt(x.st+1,s.steps[x.st]))}</button></div>`).join('')}</div>`:''}`}
 function steps(){$('#steps',el).innerHTML=s.steps.map((x,i)=>`<button type="button" data-go="${i}" class="${i===W.step?'on':i<W.step?'done':''}" ${i===W.step?'aria-current="step"':''}><i>${i+1}</i>${esc(x)}</button>`).join('')}
 const optB=(k,v,title,txt)=>`<button type="button" class="opt" data-k="${k}" data-v="${esc(v)}" aria-pressed="${W.d[k]===v}"><b>${esc(title)}</b>${txt?`<span>${esc(txt)}</span>`:''}</button>`;
 let _dupL=null;
 async function draw(){steps();const d=W.d,st=W.step;let h='';
  // Alta Sequência: na etapa da Sequência, o card de múltiplos caminhos da própria ficha aparece abaixo (trocas feitas antes da campanha)
  const mseq=(()=>{const tr=T(d.tier);return tr.sp?10-(tr.sp+Math.min(d.buy||0,tr.cap-tr.sp)):null})(),multi=st===2&&mseq!==null&&mseq<=4;
  fb.hidden=!((st>=4&&st<=6)||multi);
  if(st===0){h=`<div class="panel"><h2>${esc(s.steps[0])}</h2><p class="sub">${esc(s.tierH)}</p><div class="opts" style="margin:14px 0 20px">${Object.keys(S.TIERS).map(k=>optB('tier',k,N(k),s.tierPts(T(k).cu,T(k).bg,T(k).sp))).join('')}</div>
   <div class="two"><label class="f">${esc(s.name)}<input type="text" data-tx="name" value="${esc(d.name||'')}" maxlength="80"><button type="button" class="btn ghost sm" data-sugn="1" style="margin-top:6px;align-self:flex-start">${esc(L==='pt'?'Sugerir um nome de Loen':'Suggest a Loen name')}</button></label><label class="f">${esc(s.player)}<input type="text" data-tx="player" value="${esc(d.player||'')}" maxlength="60"></label></div>
   <label class="f">${esc(s.who)}<input type="text" data-tx="who" value="${esc(d.who||'')}"></label><label class="f">${esc(s.want)}<input type="text" data-tx="want" value="${esc(d.want||'')}"></label><label class="f">${esc(s.stops)}<input type="text" data-tx="stops" value="${esc(d.stops||'')}"></label></div>`}
  if(st===1){const p=S.P.find(x=>x[0]===d.path)||S.P[0];
   // grupos de Caminhos (mesma tabela da ficha, em data/fd.json); sem o arquivo, a lista segue na ordem de sempre
   // sem esperar: se os grupos ainda não chegaram, desenha na ordem de sempre e redesenha quando chegarem
   let G=_FD&&_FD.G||null;if(!G&&_FD&&_FD.then&&!_FD._w){_FD._w=1;_FD.then(()=>{if(W.step===1&&el.isConnected&&_FD&&_FD.G)draw()})}
   const order=G?G.flatMap(g=>g[2].map(k=>[k,g])):S.P.map(x=>[x[0],null]);const byK=Object.fromEntries(S.P.map(x=>[x[0],x]));
   const pc=x=>`<button type="button" class="pcard" data-path="${esc(x[0])}" aria-pressed="${d.path===x[0]}" aria-label="${esc(pathName(x[0]))}">${pathArt(x[0],{sizes:'(max-width:600px) 30vw, 140px'})||`<span class="tc-noart">${sym(x[0])}</span>`}<span class="nm">${esc(N(x[0]))}</span></button>`;
   let prev=null;const cards=order.filter(([k])=>byK[k]).map(([k,g])=>{const hd=g&&g!==prev?`<div class="pgrp">${esc(N(g[0]))} · ${esc(N(g[1]))}</div>`:'';prev=g;return hd+pc(byK[k])}).join('');
   const gp=G&&G.find(g=>g[2].includes(p[0])),nb=gp?gp[2].filter(k=>k!==p[0]):[];
   const nbl=gp?`<div class="meta">${nb.length?`${esc(L==='pt'?'Vizinhos':'Neighbors')}: ${esc(nb.map(k=>N(k)).join(', '))}. ${esc(L==='pt'?`Troca a partir da Sequência ${p[0]==='Fool'||gp[2].includes('Fool')?3:4} (Permutabilidade, Cap. 6).`:`Switch from Sequence ${gp[2].includes('Fool')?3:4} on (Permutability, Ch. 6).`)}`:esc(L==='pt'?'Único Caminho do grupo: sem vizinho para trocar.':'Only Pathway in its group: no neighbor to switch to.')}</div>`:'';
   h=`<div class="panel"><h2>${esc(s.pathH)}</h2><p class="sub">${esc(s.pathSub)}</p><div class="pcards">${cards}</div></div>
   <div class="panel" style="margin-top:16px"><div class="sc"><div class="sy">${sym(p[0])}</div><div><h3>${esc(pathName(p[0]))}</h3><div class="meta">${esc(s.prof)}: ${esc(N(p[1]))} · ${esc(s.pri)}: ${esc(N(p[2]))} · ${esc(s.sec)}: ${esc(N(p[3]))}</div><div class="meta">${esc(s.sig)}: ${esc(N(p[4]))}, ${esc(N(p[5]))}</div>${nbl}</div></div>
   <label class="f" style="margin-top:14px">${esc(s.why)}<textarea data-tx="why" rows="2" maxlength="600">${esc(d.why||'')}</textarea></label></div>`}
  if(st===2){const tr=T(d.tier);
   if(!tr.sp)h=`<div class="panel"><h2>${esc(s.seqH)}</h2><p class="notice">${esc(s.mund)}</p></div>`;
   else{const maxB=tr.cap-tr.sp,cur=Math.min(d.buy||0,maxB);const seqOf=b=>10-(tr.sp+b);
    let abl='';try{const pi=S.P.findIndex(x=>x[0]===d.path);const cp=pi>=0?await caminho(pi):null;const sq=cp&&cp.seqs.find(x=>+x.n===seqOf(cur));
     if(sq)abl=`<div class="two" style="margin:10px 0"><div><span class="kick">${esc(s.integ)}</span> <b>${esc(sq.int)}</b></div><div><span class="kick">${esc(s.spi)}</span> <b>${esc(sq.esp)}</b></div></div><p class="sub sm">${esc(L==='pt'?`Perfil ${cp.perfil||''} do Caminho: a Espiritualidade é a reserva gasta para usar os poderes e a Integridade são as caixas de dano antes de cair. As duas crescem a cada Sequência conforme o perfil.`:`${cp.perfil_en||''} Pathway profile: Spirituality is the reserve you spend to use powers, and Integrity is the damage boxes before you drop. Both grow each Sequence by the profile.`)}</p><h3 style="margin-top:12px">${esc(s.ab)}</h3>`+sq.h.map(x=>`<div class="abl"><b>${esc(L==='pt'?x[1]:x[3])}</b><p>${esc(L==='pt'?x[2]:x[4])}</p></div>`).join('')}catch(e){}
    h=`<div class="panel"><h2>${esc(s.seqH)}</h2><p class="sub">${esc(s.seqSub)}</p><div class="opts" style="margin-top:14px">${Array.from({length:maxB+1},(_,b)=>{const n=seqOf(b);return `<button type="button" class="opt" data-buy="${b}" aria-pressed="${cur===b}"><b>${esc(s.seq)} ${n} · ${esc(N(S.SEQ[d.path][n]))}</b><span>${b?`${s.extra}: ${b} (−${b*10})`:esc(N(d.tier))}</span></button>`}).join('')}</div></div>
    <div class="panel" style="margin-top:16px"><div class="sc"><div class="sy">${sym(d.path)}</div><div><h3>${esc(N(S.SEQ[d.path][seqOf(cur)]))}</h3><div class="meta">${esc(pathName(d.path))} · ${esc(s.seq)} ${seqOf(cur)}</div></div></div>${abl}</div>`}}
  if(st===3){const A=S.ARCHX;const tg=v=>{const a=A.find(x=>x.en===v);return a?(L==='pt'?a.pt_t:a.en_t):''};
   const card=(k,a)=>`<button type="button" class="opt" data-k="${k}" data-v="${esc(a.en)}" aria-pressed="${d[k]===a.en}"><b>${esc(L==='pt'?a.pt:a.en)}</b><span>${esc(L==='pt'?a.pt_t:a.en_t)}</span></button>`;
   h=`<div class="panel"><h2>${esc(s.archH)}</h2><h3 style="margin:14px 0 8px">${esc(s.arch1)}</h3><div class="opts">${A.map(a=>card('arch1',a)).join('')}</div>
   <label class="f" style="margin-top:20px">${esc(s.arch2)}<select data-sel="arch2"><option value="">—</option>${A.filter(a=>a.en!==d.arch1).map(a=>`<option value="${esc(a.en)}" ${d.arch2===a.en?'selected':''}>${esc(L==='pt'?a.pt:a.en)}</option>`).join('')}</select></label>${d.arch2?`<p class="sub sm">${esc(s.trig)}: ${esc(tg(d.arch2))}</p>`:''}
   <h3 style="margin:18px 0 6px">${esc(s.det)}</h3><div class="row"><span class="stepper"><button type="button" data-det="-1" aria-label="−">−</button><b>${d.det||1}</b><button type="button" data-det="1" aria-label="+">+</button></span><span class="sub sm" style="flex:1;min-width:220px">${esc(s.detH)}</span></div>
   ${(()=>{const tr=T(d.tier),seq=tr.sp?10-(tr.sp+Math.min(d.buy||0,tr.cap-tr.sp)):null;const need=seq!==null&&seq<=7?10-seq:0;
     return need?`<p class="notice" style="margin-top:14px">${esc(s.detNeed(seq,need))}</p>${seq>=5?`<label class="chk"><input type="checkbox" data-ck="acting" ${d.acting?'checked':''}> ${esc(s.acting)}</label>`:''}`:''})()}</div>`}
  if(multi)sh.send({bmFocus:['multi'],wiz:true});
  if(st>=4&&st<=6){const k=[['attr'],['abil'],['bg','adv']][st-4];sh.send({bmFocus:k,wiz:true});const hh=[[s.attrH,s.attrSub],[s.abilH,s.abilSub],[s.bgH,s.bgSub]][st-4];h=`<h2>${esc(hh[0])}</h2><p class="sub">${esc(hh[1])}${st===4?` <button type="button" class="btn ghost sm" id="wundo">↶ ${esc(s.undo)}</button>`:''}</p>${st===6?`<p class="sub sm wopt">${esc(s.optAdv)}</p>`:''}`;
   // itens 79 e 81: quais Atributos e Habilidades aparecem nos textos das Sequências 9 a 7 do Caminho (contagem no texto, só como dica)
   if(st<6){try{const u=await pathUse(d.path,S.P);if(u){const L2=(st===4?u.a:u.b).filter(x=>x[1]).sort((x,y)=>y[1]-x[1]),no=(st===4?u.a:u.b).filter(x=>!x[1]).map(x=>N(x[0]));const pt=L==='pt';
    h+=`<p class="sub sm wuse">${esc(pt?`Nos poderes das Sequências 9 a 7 do ${pathName(d.path)} aparecem`:`The powers of Sequences 9 to 7 of the ${pathName(d.path)} mention`)}: ${L2.length?L2.slice(0,st===4?9:8).map(x=>`<b>${esc(N(x[0]))}</b> ×${x[1]}`).join(', '):esc(pt?'nenhum':'none')}.${st===4&&no.length?' '+esc(pt?`Nenhum poder dessas Sequências usa ${no.join(', ')}: pontos ali ajudam fora dos poderes.`:`No power of those Sequences uses ${no.join(', ')}: points there help outside your powers.`):''} <span class="muted">${esc(pt?'Dica, não regra.':'A hint, not a rule.')}</span></p>`}}catch(e){}}}
  if(st===7){const i=info||{};const w=i.warns||[];const A=S.ARCHX.find(x=>x.en===d.arch1);
   h=`<div class="side"><div class="panel"><h2>${esc(s.revH)}</h2><p class="sub">${esc(s.revSub)}</p>
    <div class="sc" style="margin:14px 0"><div class="sy">${sym(d.path)}</div><div><h3>${esc(d.name||t().sheets.unnamed)}</h3><div class="meta">${esc(pathName(d.path))}</div><div class="meta">${i.seq===null||i.seq===undefined?esc(t().sheets.noPotion):`${esc(N(i.name||''))} · ${esc(s.seq)} ${i.seq}`}</div><div class="meta">${esc(N(d.tier))}${A?' · '+esc(L==='pt'?A.pt:A.en):''}</div></div></div>
    <dl class="stats"><div><dt>${esc(t().camp.stats.free)}</dt><dd>${i.integ??'—'}</dd></div><div><dt>${esc(t().camp.stats.spi)}</dt><dd>${i.spi??'—'}</dd></div><div><dt>${esc(t().camp.stats.det)}</dt><dd>${d.det||1}</dd></div><div class="${i.left<0?'warn':''}"><dt>${esc(s.left)}</dt><dd>${i.left??'—'}</dd></div></dl>
    ${w.length?`<div class="notice bad" style="margin-top:16px">${w.map(x=>`<div>• <span class="trw">${esc(x)}</span></div>`).join('')}</div>`:''}${(()=>{const f=freePts(i);return f.a+f.b+f.g>0?`<p class="notice warnl" style="margin-top:16px">${esc(s.freeLeft(f.a,f.b,f.g))}</p>`:''})()}${i.left>0?`<p class="notice warnl" style="margin-top:16px">${esc(s.unspent(i.left))}</p>`:''}${!w.length&&!(i.left>0)&&!(()=>{const f=freePts(i);return f.a+f.b+f.g})()?`<p class="notice" style="margin-top:16px">${esc(s.ok)}</p>`:''}</div>
    <div class="panel"><p>${esc(s.where(!!store.user()))}</p><p class="notice warnl" id="dupn" hidden></p><button class="btn" id="fin" type="button" style="width:100%">${esc(s.finish)}</button></div></div>`}
  body.innerHTML=h;import('./wcfg.js').then(m=>m.hook({el,W,st,patch,draw,save:saveW})).catch(()=>{});
  $('#wn',el).innerHTML=`<button class="btn ghost" id="pv" type="button" ${st===0?'disabled':''}>← ${esc(s.prev)}</button>${st<7?`<button class="btn" id="nx" type="button">${esc(s.next)} →</button>`:''}`;
  {const dn=$('#dupn',el),nm=(d&&d.name||'').trim();const fk=v=>String(v||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').trim().toLowerCase();
   if(dn&&nm)(_dupL||(_dupL=store.listSheets())).then(ls=>{if(!dn.isConnected)return;const n=ls.filter(x=>fk(x.name)===fk(nm)).length;if(n){dn.textContent=L==='pt'?`Você já tem ${n===1?'um personagem':n+' personagens'} chamado "${nm}". Dá para criar assim mesmo; o nome pode ser mudado depois na ficha.`:`You already have ${n===1?'a character':n+' characters'} named "${nm}". You can still create this one; the name can be changed later on the sheet.`;dn.hidden=false}}).catch(()=>{})}
  const fin=$('#fin',el);if(fin)fin.onclick=async()=>{fin.disabled=true;sh.send({bmGet:1});await new Promise(r=>setTimeout(r,300));
   const meta=metaOf(info||{},W.d);
   // item 113: o “por que este Caminho” vira a primeira entrada do Diário
   const why=String(W.d.why||'').trim();if(why&&!(W.d.jr||[]).some(x=>x&&x.why))W.d.jr=[{t:s.whyT,x:why,why:1},...(W.d.jr||[])];
   try{const id=await store.createSheet(meta,W.d);eng.ev('sheet');eng.ev('wiz');try{localStorage.removeItem(WKEY);sessionStorage.setItem('bm-new',id)}catch(e){}location.hash='#/ficha/'+encodeURIComponent(id)}catch(e){console.error(e);fin.disabled=false;toast(t().sheet.err)}};
 }
 el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=W.d;
  if(b.id==='wundo'){sh.send({bmUndo:1});return}
  if(b.id==='issb'){openIss=!openIss;bud();return}
  if(b.dataset.go!==undefined){openIss=false;W.step=+b.dataset.go;saveW();draw();bud();scrollTo(0,0)}
  else if(b.dataset.sugn){import('./names.js').then(m=>{const i=b.closest('label').querySelector('input[data-tx="name"]');if(!i)return;i.value=m.npcName('loen');i.dispatchEvent(new Event('input',{bubbles:true}))}).catch(()=>{})}
  else if(b.id==='nx'){
   // item 66: só barra o Próximo quando há erro de regra deste passo, e diz qual
   const cur=((info&&info.warns)||[]).map((x,i)=>({tx:x,st:stepOf(((info.warnsEN||info.warns)||[])[i]||'')})).filter(x=>x.st===W.step);
   if(cur.length){openIss=true;bud();toast(s.blocked+cur[0].tx);return}
   W.step=Math.min(7,W.step+1);saveW();draw();bud();scrollTo(0,0)}
  else if(b.id==='pv'){W.step=Math.max(0,W.step-1);saveW();draw();bud();scrollTo(0,0)}
  else if(b.id==='rs'){try{localStorage.removeItem(WKEY)}catch(x){}render()}
  else if(b.dataset.k){const k=b.dataset.k,v=b.dataset.v;const p={[k]:v};if(k==='tier'){const tr=T(v);p.buy=Math.min(d.buy||0,Math.max(0,tr.cap-tr.sp))}if(k==='arch1'&&d.arch2===v)p.arch2='';patch(p);draw()}
  else if(b.dataset.path){patch({path:b.dataset.path});draw()}
  else if(b.dataset.buy!==undefined){patch({buy:+b.dataset.buy});draw()}
  else if(b.dataset.det){const n=Math.max(1,Math.min(10,(d.det||1)+(+b.dataset.det)));patch({det:n,detT:n});draw()}});
 el.addEventListener('input',e=>{const x=e.target;if(x.dataset.tx){patch({[x.dataset.tx]:x.value})}});
 el.addEventListener('change',e=>{const x=e.target;if(x.dataset.sel){patch({[x.dataset.sel]:x.value});draw()}if(x.dataset.ck){patch({[x.dataset.ck]:x.checked})}});
 draw();
}

// Páginas leves que não precisam dos dados do jogo (core) para abrir.
const LIGHT=new Set(['rolar','referencia','glossario','faq','erratas','versao','guia']);
// Tema (itens 912 e 913): Noite (padrão do B&M), Papel ou Sistema (segue o aparelho); a classe html.paper troca os tokens
const THEMES=['night','paper','system'];
function themeNow(){try{return localStorage.getItem('bm-theme')||'night'}catch(e){return 'night'}}
function themeLabel(){const k=themeNow(),pt=L==='pt';return (pt?'Tema: ':'Theme: ')+({night:pt?'Noite':'Night',paper:pt?'Papel':'Paper',system:pt?'Sistema':'System'})[k]}
function themeApply(){const k=themeNow();document.documentElement.classList.toggle('paper',k==='paper'||(k==='system'&&matchMedia('(prefers-color-scheme: light)').matches));const m=document.querySelector('meta[name=theme-color]');if(m)m.setAttribute('content',getComputedStyle(document.documentElement).getPropertyValue('--bm-night').trim()||'#0d0e16')}
try{matchMedia('(prefers-color-scheme: light)').addEventListener('change',themeApply)}catch(e){}
document.addEventListener('click',e=>{const b=e.target.closest('#thb');if(!b)return;const k=THEMES[(THEMES.indexOf(themeNow())+1)%3];try{localStorage.setItem('bm-theme',k)}catch(x){}themeApply();b.textContent=themeLabel()});
const lazy=k=>async(el,a,c)=>(await import('./more.js')).routes[k](el,a,c);
// Item 43: Perfil e Conta como duas abas de uma página só (as rotas continuam, para os links antigos).
function pacTabs(el,cur){if(!el||el.querySelector('.pactabs'))return;const pt=L==='pt';const T=[['perfil',pt?'Perfil':'Profile'],['conta',pt?'Conta':'Account']];
 el.insertAdjacentHTML('afterbegin',`<nav class="pactabs tabs2" aria-label="${pt?'Perfil e conta':'Profile and account'}">${T.map(([k,n])=>`<a href="#/${k}"${k===cur?' aria-current="page"':''}>${esc(n)}</a>`).join('')}</nav>`)}
const ROUTES={'':home,imprimir:async(el,a,c)=>(await import('./prt.js')).view(el,a,c),lado:async(el,a,c)=>(await import('./side.js')).view(el,a,c),obs:async(el,a,c)=>(await import('./obs.js')).view(el,a,c),notas:async(el,a,c)=>(await import('./notes.js')).page(el,c),copias:async(el,a,c)=>(await import('./bk.js')).view(el,a,c),estilo:async el=>(await import('./estilo.js')).view(el),caminhos:(el,a)=>{location.replace('#/compendio/caminhos/'+a.join('/'))},recrutamento:async(el,a,c)=>(await import('./rec.js')).view(el,a,c),termos:lazy('termos'),parceiros:lazy('parceiros'),treino:lazy('treino'),acessibilidade:lazy('acessibilidade'),avancar:lazy('avancar'),roteiro:lazy('roteiro'),rolar:lazy('rolar'),referencia:lazy('referencia'),glossario:lazy('glossario'),faq:lazy('faq'),guia:lazy('guia'),erratas:lazy('erratas'),versao:lazy('versao'),entrar:login,conta:async(el,a,c)=>{await account(el,a,c);if(store.user())pacTabs(el,'conta')},fichas:sheets,ficha:sheetView,criar:wizard,campanhas:viewCampaigns,campanha:viewCampaign,compendio:viewCompendium,sobre:about,privacidade:privacy,creditos:async(el)=>{eng.ev('credits');return credits(el)},perfil:async(el,a,c)=>{await eng.profile(el);const b=$('#ppub',el);if(b)soc.profilePanel(b,c);pacTabs(el,'perfil')},comunidade:soc.community,u:soc.publicProfile,apoiadores:soc.supporters,teste:eng.quiz,novidades:eng.news,galeria:eng.gallery,ver:publicView};
// ---------- partida ----------
bindCmdk();eng.visit();
try{move.init()}catch(e){}
// Telas que não dependem da conta aparecem já, sem esperar o Firebase (≈500 KB) e o estado de login.
const EARLY=['','compendio','sobre','privacidade','creditos','teste','novidades','rolar','referencia','glossario','faq','erratas','versao','guia'];let early=false;
if(EARLY.includes(route()[0]||'')){early=true;render()}
// Quem nunca entrou e chega por uma tela pública não baixa o Firebase até ir para uma tela de conta.
async function lazyFB(){try{if(!early||localStorage.getItem('bm-authed'))return false;if(!indexedDB.databases)return false;const d=await indexedDB.databases();return !d.some(x=>/firebase/i.test(x.name||''))}catch(e){return false}}
function boot(){if(booted)return BOOTP;booted=true;return BOOTP=boot0()}
async function boot0(){MODE=await store.init();let first=true;store.onUser(()=>{eng.sync(store).then(()=>{if((route()[0]||'')==='perfil'&&store.user())render()});if(first){first=false;return}frame();const r=route()[0]||'';if(['entrar','conta','fichas','ficha','criar','campanhas','campanha'].includes(r))render()});if(early&&EARLY.includes(route()[0]||''))frame();else render()}
lazyFB().then(l=>{if(!l)return boot();const go=()=>{if(!EARLY.includes(route()[0]||'')){removeEventListener('hashchange',go);boot()}};document.addEventListener('click',e=>{const b=e.target.closest('#hcb,#easyb');if(!b)return;const k=b.id==='hcb'?'hc':'easyf',on=!document.documentElement.classList.contains(k);document.documentElement.classList.toggle(k,on);try{localStorage.setItem(k==='hc'?'bm-hc':'bm-easyf',on?'1':'0')}catch(x){}b.setAttribute('aria-pressed',String(on))});document.addEventListener('click',e=>{const b=e.target.closest('#notips');if(!b)return;const on=!document.documentElement.classList.contains('notips');
 try{localStorage.setItem('bm-notips',on?'1':'0');if(on){localStorage.setItem('bm-tour-done','1');localStorage.setItem('bm-tarot-seen','1')}}catch(x){}
 document.documentElement.classList.toggle('notips',on);b.setAttribute('aria-pressed',String(on));b.textContent=on?(L==='pt'?'Ligar as dicas':'Turn tips on'):(L==='pt'?'Desligar as dicas':'Turn tips off');toast(on?(L==='pt'?'Dicas desligadas.':'Tips turned off.'):(L==='pt'?'Dicas ligadas.':'Tips turned on.'))});
addEventListener('hashchange',go)});
