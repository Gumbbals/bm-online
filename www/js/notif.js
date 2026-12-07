// Central de notificações (itens 836, 837, 839, 840, 842, 843, 844, 845): só no site, sem e-mail. Junta o que importa nas campanhas
// da pessoa (sessão marcada, aviso novo, resumo da sessão, entrega do Mestre esperando aceite), uma notificação por evento.
// Abrir a campanha marca como lido; dá para silenciar uma campanha; notificação do navegador só se a pessoa pedir e nunca na madrugada.
import {$,esc,L,toast} from './util.js';
const K='bm-ntf';const get=()=>{try{return Object.assign({seen:{},mute:{},push:false,q:[23,7]},JSON.parse(localStorage.getItem(K)||'{}'))}catch(e){return {seen:{},mute:{},push:false,q:[23,7]}}};
const put=o=>{try{const ks=Object.keys(o.seen);if(ks.length>400)ks.slice(0,ks.length-400).forEach(k=>delete o.seen[k]);localStorage.setItem(K,JSON.stringify(o))}catch(e){}};
const T=()=>L==='pt'?{b:'Notificações',none:'Nada novo nas suas campanhas.',all:'Marcar tudo como lido',next:d=>`Sessão marcada: ${d}`,notice:'Aviso novo do Mestre',recap:'Resumo da última sessão',give:n=>`O Mestre mandou ${n} coisa${n>1?'s':''} para a sua ficha`,mute:'Silenciar esta campanha',unmute:'Voltar a avisar',set:'Configurar',push:'Avisar pelo navegador quando o site estiver aberto em outra aba',quiet:'Sem avisos do navegador entre',and:'e',muted:'Campanhas silenciadas',noMuted:'Nenhuma.',denied:'O navegador bloqueou as notificações deste site.'}
:{b:'Notifications',none:'Nothing new in your campaigns.',all:'Mark all as read',next:d=>`Session scheduled: ${d}`,notice:'New notice from the GM',recap:'Recap of the last session',give:n=>`The GM sent ${n} thing${n>1?'s':''} to your sheet`,mute:'Mute this campaign',unmute:'Notify me again',set:'Settings',push:'Notify me through the browser when the site is open in another tab',quiet:'No browser notifications between',and:'and',muted:'Muted campaigns',noMuted:'None.',denied:'The browser blocked notifications for this site.'};
const h32=s=>{let h=0;for(const c of String(s))h=(h*31+c.charCodeAt(0))|0;return (h>>>0).toString(36)};
let ITEMS=[],CAMPS=[],store=null;
function events(C,uid){if(C.role==='gm')return [];const s=T(),E=[],dt=t0=>new Date(t0).toLocaleString(L==='pt'?'pt-BR':'en-GB',{weekday:'short',day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'});
 if(C.next&&C.next>Date.now())E.push(['next',h32(C.next),s.next(dt(C.next))]);
 if((C.notice||'').trim())E.push(['notice',h32(C.notice),s.notice]);if((C.recap||'').trim())E.push(['recap',h32(C.recap),s.recap]);
 const g=(C.give&&uid&&C.give[uid])||[];if(g.length)E.push(['give',h32(g.map(x=>x.id).join()),s.give(g.length)]);
 return E.map(([k,v,txt])=>({key:`${C.id}:${k}:${v}`,camp:C.id,name:C.name||'',txt}))}
const quiet=o=>{const h=new Date().getHours(),[a,b]=o.q;return a>b?(h>=a||h<b):(h>=a&&h<b)};
async function refresh(){const o=get(),u=store.user();if(!u)return;try{CAMPS=await store.myCampaigns()}catch(e){return}
 const all=CAMPS.flatMap(C=>events(C,u.uid));const first=!o.init;if(first){all.forEach(x=>o.seen[x.key]=1);o.init=1;put(o)}
 ITEMS=all.filter(x=>!o.seen[x.key]&&!o.mute[x.camp]);draw();
 if(o.push&&document.hidden&&!quiet(o)&&'Notification' in window&&Notification.permission==='granted'){o.told=o.told||{};ITEMS.filter(x=>!o.told[x.key]).slice(0,3).forEach(x=>{try{new Notification(x.name,{body:x.txt,tag:x.key})}catch(e){}o.told[x.key]=1});put(o)}}
function markCamp(id){const o=get();let n=0;ITEMS.filter(x=>x.camp===id).forEach(x=>{o.seen[x.key]=1;n++});if(n){put(o);ITEMS=ITEMS.filter(x=>x.camp!==id);draw()}}
function draw(){const b=$('#ntfb');if(!b)return;const n=ITEMS.length;b.querySelector('.ntfn').textContent=n?String(Math.min(n,9)):'';b.setAttribute('aria-label',`${T().b}${n?': '+n:''}`);b.classList.toggle('has',!!n);const p=$('#ntfp');if(p&&!p.hidden)panel()}
function panel(){const s=T(),o=get();let p=$('#ntfp');if(!p){p=document.createElement('div');p.id='ntfp';p.className='ntfp panel';p.setAttribute('role','dialog');p.setAttribute('aria-label',s.b);document.body.append(p)}
 const mutedC=CAMPS.filter(C=>o.mute[C.id]);
 p.innerHTML=`<div class="row" style="justify-content:space-between"><h2>${esc(s.b)}</h2>${ITEMS.length?`<button class="btn ghost sm" type="button" data-nall>${esc(s.all)}</button>`:''}</div>
  ${ITEMS.length?`<ul class="ntfl">${ITEMS.map(x=>`<li><a href="#/campanha/${encodeURIComponent(x.camp)}" data-nk="${esc(x.key)}"><b>${esc(x.name)}</b><span>${esc(x.txt)}</span></a><button class="btn ghost sm" type="button" data-nmute="${esc(x.camp)}">${esc(s.mute)}</button></li>`).join('')}</ul>`:`<p class="empty">${esc(s.none)}</p>`}
  <details class="ntfs"><summary>${esc(s.set)}</summary><label class="chk"><input type="checkbox" id="ntfpush" ${o.push?'checked':''}> ${esc(s.push)}</label>
  <p class="sm">${esc(s.quiet)} <select id="ntfq0">${Array.from({length:24},(_,h)=>`<option ${h===o.q[0]?'selected':''}>${h}</option>`).join('')}</select>h ${esc(s.and)} <select id="ntfq1">${Array.from({length:24},(_,h)=>`<option ${h===o.q[1]?'selected':''}>${h}</option>`).join('')}</select>h</p>
  <p class="sm"><b>${esc(s.muted)}:</b> ${mutedC.length?mutedC.map(C=>`${esc(C.name||'')} <button class="btn ghost sm" type="button" data-nun="${esc(C.id)}">${esc(s.unmute)}</button>`).join(' '):esc(s.noMuted)}</p></details>`;
 p.hidden=false}
export function mount(st){store=st;import('./prefs.js').then(m=>m.sync(st)).catch(()=>{});import('./tel.js').then(m=>{if(m.on())m.init(st)}).catch(()=>{});const tools=document.querySelector('header.top .tools');if(!tools||$('#ntfb'))return;
 const b=document.createElement('button');b.id='ntfb';b.type='button';b.className='ntfb';b.setAttribute('aria-label',T().b);b.title=T().b;b.setAttribute('aria-haspopup','dialog');
 b.innerHTML='<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15Z"/><path d="M10 20a2 2 0 0 0 4 0"/></svg><span class="ntfn"></span>';
 tools.insertBefore(b,tools.firstChild);
 b.onclick=()=>{const p=$('#ntfp');if(p&&!p.hidden){p.hidden=true;b.setAttribute('aria-expanded','false');return}panel();b.setAttribute('aria-expanded','true');const f=$('#ntfp a,#ntfp button');if(f)f.focus()};
 document.addEventListener('click',e=>{const p=$('#ntfp');if(!p||p.hidden)return;const x=e.target;
  if(x.closest('[data-nall]')){const o=get();ITEMS.forEach(i=>o.seen[i.key]=1);put(o);ITEMS=[];draw();panel();return}
  if(x.closest('[data-nmute]')){const o=get();o.mute[x.closest('[data-nmute]').dataset.nmute]=1;put(o);ITEMS=ITEMS.filter(i=>!o.mute[i.camp]);draw();panel();return}
  if(x.closest('[data-nun]')){const o=get();delete o.mute[x.closest('[data-nun]').dataset.nun];put(o);refresh().then(panel);return}
  if(x.closest('[data-nk]')){p.hidden=true;return}
  if(!x.closest('#ntfp')&&!x.closest('#ntfb'))p.hidden=true});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'){const p=$('#ntfp');if(p&&!p.hidden){p.hidden=true;b.focus()}}});
 document.addEventListener('change',async e=>{const o=get();if(e.target.id==='ntfpush'){if(e.target.checked&&'Notification' in window){let r=Notification.permission;if(r==='default')r=await Notification.requestPermission();if(r!=='granted'){e.target.checked=false;toast(T().denied);return}}o.push=e.target.checked;put(o)}
  if(e.target.id==='ntfq0'||e.target.id==='ntfq1'){o.q=[+$('#ntfq0').value,+$('#ntfq1').value];put(o)}});
 const onRoute=()=>{const m=location.hash.match(/^#\/campanha\/([^/?#]+)/);if(m)markCamp(decodeURIComponent(m[1]))};addEventListener('hashchange',onRoute);
 refresh().then(onRoute);setInterval(()=>{if(!document.hidden||get().push)refresh()},5*60e3);document.addEventListener('visibilitychange',()=>{if(!document.hidden)refresh()})}
// para os testes
export const _t={refresh,items:()=>ITEMS};
