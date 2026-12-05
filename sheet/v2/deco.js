/* ---- B&M sheet: drawings, pathway sigils and night background ---- */
(function(){
const SYM_=()=>window.BM_SYM||{};
const sym=(p,cls)=>{const s=SYM_()[p];return s?`<svg viewBox="${s[0]}" class="${cls||''}" aria-hidden="true" style="color:inherit">${s[1].replace(/currentColor/g,'currentColor')}</svg>`:''};
window.BM_symSVG=sym;
const I=(d,sw)=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="${sw||1.5}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
const IC={
 quill:I('<path d="M20 3c-7 1-11 6-12.5 12.5L6 21"/><path d="M7.8 15.5c3.5-.2 7.5-2.6 9.4-6.8"/><path d="M11 9.5h5.5"/>'),
 d10:I('<path d="M12 2.5 21 10 12 21.5 3 10Z"/><path d="M3 10l9 3.6L21 10M12 13.6v7.9"/>'),
 satchel:I('<path d="M4 9.5h16v10.5H4z"/><path d="M9 9.5V7a3 3 0 0 1 6 0v2.5"/><path d="M4 13.5h16M11 13.5v2h2v-2"/>'),
 eye:I('<path d="M2 12s3.8-6.5 10-6.5S22 12 22 12s-3.8 6.5-10 6.5S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/><circle cx="12" cy="12" r=".6" fill="currentColor"/><path d="M12 2v1.8M12 20.2V22M4.5 4.5l1.2 1.2M19.5 4.5l-1.2 1.2"/>'),
 book:I('<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5Z"/><path d="M4 20.5V5.5M20 18v3H6.5"/><path d="M8.5 7.5h7M8.5 10.5h5"/>'),
 scroll:I('<path d="M7 4h11a2 2 0 0 1 2 2v1h-4"/><path d="M16 7v11a3 3 0 0 1-3 3H6a3 3 0 0 0 3-3V6a2 2 0 0 0-2-2 2 2 0 0 0-2 2v2h4"/><path d="M11 10h3M11 13h3M11 16h2"/>'),
 heart:I('<path d="M12 20.5s-7.5-4.6-7.5-10.4A4.2 4.2 0 0 1 12 7.6a4.2 4.2 0 0 1 7.5 2.5c0 5.8-7.5 10.4-7.5 10.4Z"/><path d="M12 7.6 10.4 11l3 1.6-1.6 3.6"/>'),
 flame:I('<path d="M12 2.5c2.4 3.2 3.6 5 3.6 7.1a3.6 3.6 0 0 1-7.2 0c0-2.1 1.2-3.9 3.6-7.1Z"/><path d="M12 8.2c.9 1.2 1.3 1.9 1.3 2.6a1.3 1.3 0 0 1-2.6 0c0-.7.4-1.4 1.3-2.6Z"/><path d="M9.2 15h5.6v6.5H9.2zM8 21.5h8"/>'),
 anchor:I('<circle cx="12" cy="4.8" r="2"/><path d="M12 6.8v14.5M8 10h8M4 13.5c0 4.3 3.6 7.8 8 7.8s8-3.5 8-7.8M4 13.5l-1.5 1.5M20 13.5l1.5 1.5"/>'),
 triad:I('<circle cx="12" cy="5.8" r="2.4"/><circle cx="5.8" cy="17" r="2.4"/><circle cx="18.2" cy="17" r="2.4"/><path d="M10.8 7.9 7 14.9M13.2 7.9l3.8 7M8.2 17h7.6"/>'),
 tower:I('<path d="M12 2v3.5M10.3 3.8h3.4M8 21V10.5l4-4 4 4V21M4.5 21h15M10.8 21v-3.6a1.2 1.2 0 0 1 2.4 0V21M11 12.5h2"/>'),
 scales:I('<path d="M12 3.5v17M7.5 20.5h9M4.5 7h15M12 3.5l-1 1.5h2Z"/><path d="M4.5 7 2 13a2.6 2.6 0 0 0 5 0Zm15 0L17 13a2.6 2.6 0 0 0 5 0Z"/>'),
 blades:I('<path d="M4 4l11 11M20 4 9 15M13.5 17.5l3 3M10.5 17.5l-3 3M15 15l2.2-2.2M9 15l-2.2-2.2"/>'),
 pendulum:I('<path d="M6 3h12M12 3v11"/><path d="M12 14l-3 3.6 3 3.9 3-3.9Z"/><path d="M5 9.5c1.2 1 2.4 1.5 3.8 1.6M19 9.5c-1.2 1-2.4 1.5-3.8 1.6"/>'),
 ritual:I('<circle cx="12" cy="14.5" r="6.5"/><path d="M12 8v13M5.5 14.5h13"/><path d="M12 2.2c.9 1.2 1.3 1.9 1.3 2.5a1.3 1.3 0 0 1-2.6 0c0-.6.4-1.3 1.3-2.5ZM5 5.2c.7 1 1 1.5 1 2a1 1 0 0 1-2 0c0-.5.3-1 1-2ZM19 5.2c.7 1 1 1.5 1 2a1 1 0 0 1-2 0c0-.5.3-1 1-2Z"/>'),
 wing:I('<path d="M3 19c7 0 13.5-4.5 18-15-1.5 5.5-3.6 8.5-6.2 10 1.6-.2 2.8-.9 3.7-1.8-2 3.5-5 5.6-9 6.3 1.4.2 2.6 0 3.6-.5C10 19.6 6.5 19.9 3 19Z"/>'),
 mask:I('<path d="M4.5 4.5c5 2 10 2 15 0v6.2a7.5 7.5 0 0 1-15 0Z"/><path d="M8 9.8h2.2M13.8 9.8H16M9 14.5c2 1.4 4 1.4 6 0"/>'),
 brokenmask:I('<path d="M4.5 4.5h15v6.2a7.5 7.5 0 0 1-15 0Z"/><path d="M12.5 4.5 11 9l2.6 1.8-1.8 6.4"/><path d="M7.5 9.5h2M14.8 9.5h1.8"/>'),
 box:I('<path d="M4 9h16v11H4z"/><path d="M4 9l2-4.5h12L20 9"/><circle cx="12" cy="14.2" r="2.4"/><path d="M12 11.8V9M3 12.5h3M18 12.5h3"/>'),
 coin:I('<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="6"/><path d="M13.8 9.6a2.2 2.2 0 0 0-1.9-1c-1.2 0-2 .6-2 1.5 0 2 4.2 1.2 4.2 3.4 0 .9-.9 1.6-2.2 1.6a2.4 2.4 0 0 1-2.1-1.1M12 7.2v9.6"/>'),
 spiral:I('<path d="M12.6 12.2a.9.9 0 1 1-1.2-1.3 2.4 2.4 0 1 1 1.8 4 4.2 4.2 0 1 1 2.9-6.9 6 6 0 1 1-8.9 8"/>'),
 bandage:I('<path d="M3.8 15.5 15.5 3.8a3 3 0 0 1 4.3 4.3L8.1 19.8a3 3 0 0 1-4.3-4.3Z"/><path d="M9 9.6l5.4 5.4"/><circle cx="11" cy="12.6" r=".5" fill="currentColor"/><circle cx="12.6" cy="11" r=".5" fill="currentColor"/>'),
 star:I('<path d="M12 2.5l2 7.5 7.5 2-7.5 2-2 7.5-2-7.5L2.5 12 10 10Z"/>'),
 vial:I('<path d="M9.5 2.5h5M10.3 2.5v6L5.2 17a3 3 0 0 0 2.6 4.5h8.4a3 3 0 0 0 2.6-4.5l-5.1-8.5v-6"/><path d="M7 15h10"/><circle cx="10.5" cy="18" r=".7" fill="currentColor"/><circle cx="13.6" cy="17" r=".5" fill="currentColor"/>'),
 rings:I('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5.5"/><circle cx="12" cy="12" r="1.8"/><path d="M12 1.5v3M12 19.5v3M1.5 12h3M19.5 12h3"/>'),
 crown:I('<path d="M3.5 18 4.5 7.5l4.5 4.3L12 5l3 6.8 4.5-4.3 1 10.5Z"/><path d="M3.5 21h17"/><circle cx="12" cy="3.4" r=".9"/>'),
 people:I('<circle cx="8.8" cy="8" r="3"/><circle cx="16.6" cy="9.2" r="2.4"/><path d="M3 20c0-3.5 2.6-6 5.8-6s5.8 2.5 5.8 6M15.4 14.6c3 0 5.6 2 5.6 5.2"/>'),
 lens:I('<circle cx="10.5" cy="10.5" r="6.2"/><path d="M15 15l5.5 5.5M8 8.5a3 3 0 0 1 3-1.5"/>'),
 watch:I('<circle cx="12" cy="13.5" r="7.8"/><path d="M12 13.5V9.3M12 13.5l3 1.9M10 2.8h4M12 2.8v2.9"/><path d="M12 6.4v.8M19.4 13.5h-.8M12 20.6v-.8M4.6 13.5h.8"/>'),
 compass:I('<circle cx="12" cy="12" r="9"/><path d="M12 3.4 14.6 19 4.4 8.8h15.2L9.4 19Z"/>'),
 stamp:I('<circle cx="12" cy="9.5" r="6"/><circle cx="12" cy="9.5" r="3.2"/><path d="M8.2 14.2 6.5 21l5.5-2.6 5.5 2.6-1.7-6.8"/>'),
 card:I('<rect x="3" y="6" width="18" height="12.5" rx="1"/><path d="M7 10h6.5M7 13.2h10M7 15.6h5"/><circle cx="17" cy="10" r="1.3"/>'),
 scar:I('<path d="M5 19.5 19 5.5"/><path d="M7.6 13.4l3 3M10.6 10.4l3 3M13.6 7.4l3 3"/>'),
 portrait:I('<ellipse cx="12" cy="12" rx="7.2" ry="9.2"/><circle cx="12" cy="10" r="2.5"/><path d="M7.8 17.2c1-2 2.5-3 4.2-3s3.2 1 4.2 3"/>'),
 warn:I('<path d="M12 3 22 20.5H2Z"/><path d="M12 9.5v5M12 17.5h.01"/>'),
 fog:I('<path d="M3 9.5h12a3 3 0 1 0-3-3M3 13h18M5 16.5h11a3 3 0 1 1-3 3"/>'),
 code:I('<path d="M5 3.5h10l4 4V20.5H5Z"/><path d="M15 3.5v4h4M9.5 12l-2 2 2 2M14.5 12l2 2-2 2"/>'),
 load:I('<path d="M6 21h12M8 21V10M16 21V10M5 10h14l-7-6.5Z"/><path d="M10 14h4"/>')
};
window.BM_IC=IC;
const MAP=[[/^to fix/i,'warn'],[/^table and concept/i,'card'],[/^archetype/i,'mask'],[/^pathway and sequence/i,'SYM'],[/^attributes/i,'triad'],[/^abilities/i,'quill'],
 [/^backgrounds/i,'tower'],[/^advantages/i,'scales'],[/^integrity/i,'heart'],[/^spirituality/i,'flame'],[/^determination/i,'anchor'],[/^roll/i,'d10'],
 [/^combat/i,'blades'],[/^divination/i,'pendulum'],[/^ritual/i,'ritual'],[/^mythical/i,'wing'],[/^loss of control/i,'brokenmask'],[/^sealed artifacts/i,'box'],
 [/^money/i,'coin'],[/^load/i,'satchel'],[/^mind/i,'spiral'],[/^conditions/i,'bandage'],[/^lasting harm/i,'scar'],[/^experience/i,'star'],[/^advancement|^drink the/i,'vial'],
 [/^convergence/i,'rings'],[/^authority/i,'crown'],[/^people|^bonds/i,'people'],[/^clues/i,'lens'],[/^sessions|^interlude/i,'watch'],[/^social conflict/i,'mask'],
 [/^beyonder abilities/i,'star'],[/^beyonder effect/i,'compass'],[/^save and share|^copy this|^sheet code/i,'stamp'],[/^characters|^start a new|^load a sheet|^load the book|^delete/i,'portrait'],
 [/^quick rules/i,'book'],[/^not enough/i,'flame'],[/^gear|^equipment|^weapons|^armor/i,'satchel']];
const SRC=[[/^archetype/i,"Rulebook, Ch. 3 · Archetype and Determination"],[/^pathway and sequence/i,"Rulebook, Ch. 3 (Step 1, tier table) and Ch. 4"],[/^attribute gains/i,"Volumes I and II, each Sequence’s “Attributes”; Rulebook, Ch. 4"],[/^attributes/i,"Rulebook, Ch. 4 · Attribute Value Increase"],[/^abilities/i,"Rulebook, Ch. 3 · Abilities"],[/^backgrounds/i,"Rulebook, Ch. 3 · Backgrounds"],[/^integrity/i,"Rulebook, Ch. 3 · How Integrity fills; Ch. 4 · Spi./Int. table"],[/^spirituality/i,"Rulebook, Ch. 4 · Spi./Int. table; Ch. 5 · spending Spirituality"],[/^determination/i,"Rulebook, Ch. 3 · Determination; Ch. 9 · Stability"],[/^advancement/i,"Rulebook, Ch. 4 · Advancement and Acting; Ch. 9 · Transgressions"],[/^mind/i,"Rulebook, Ch. 9 · Stability"],[/^loss of control/i,"Rulebook, Ch. 9 · Loss of Control"],[/^conditions/i,"Rulebook, Ch. 8 · Conditions"],[/^experience/i,"Rulebook, Ch. 3 · Progression"],[/^multiple pathways/i,"Rulebook, Ch. 6 · Divine Laws"],[/^beyonder abilities/i,"Volumes I and II · Paths to the Divine"],[/^beyonder effect/i,"Rulebook, Ch. 5 · Creating Effects"],[/^mythical/i,"Rulebook, Ch. 5 · Mythical Creature Form"],[/^sealed artifacts/i,"Volume III · Sealed Artifacts"]];
const TABIC={tb:'quill',tp:'d10',tg:'satchel',tm:'eye',tj:'book',tq:'scroll'};
function curPath(){const s=document.getElementById('pw');if(s)return s.value;const t=document.querySelector('#seal .t');return t?t.firstChild.textContent.replace(/ Pathway$/,'').trim():'Fool'}
// Acessibilidade: dá nome a campos cujo rótulo é um <label> solto antes deles (ou o título do card),
// e anuncia os resultados das rolagens para leitores de tela.
let aid=0;
function a11y(){
 document.querySelectorAll('main select,main textarea,main input:not([type=hidden]):not([type=checkbox]):not([type=radio]),#ovc select,#ovc textarea,#ovc input').forEach(el=>{
  if(el.hasAttribute('aria-label')||el.hasAttribute('aria-labelledby')||el.closest('label')||(el.id&&document.querySelector('label[for="'+el.id+'"]')))return;
  let p=el.previousElementSibling;while(p&&(p.tagName==='BR'||p.tagName==='SPAN'&&!p.textContent.trim()))p=p.previousElementSibling;
  let lab=p&&p.tagName==='LABEL'&&!p.htmlFor&&!p.querySelector('input,select,textarea')?p:null;
  if(!lab&&!p){const par=el.parentElement,q=par&&par.previousElementSibling;if(par&&par.children[0]===el&&q&&q.tagName==='LABEL'&&!q.htmlFor)lab=q}
  if(!lab){const c=el.closest('.card,#ovc');const h=c&&c.querySelector('h2');if(h&&c.querySelectorAll('select,textarea,input:not([type=hidden])').length===1)lab=h}
  if(lab){if(!lab.id)lab.id='al'+(++aid);el.setAttribute('aria-labelledby',lab.id)}else if(el.placeholder)el.setAttribute('aria-label',el.placeholder)});
 document.querySelectorAll('main [id$="out"]:not([aria-live]):not([data-nolive])').forEach(o=>{o.setAttribute('aria-live','polite');o.setAttribute('role','status')});
}
document.addEventListener('keydown',e=>{const ov=document.getElementById('ov');if(!ov||!ov.classList.contains('on'))return;
 if(e.key==='Escape'){e.preventDefault();const x=ov.querySelector('[data-act="close"]');if(x)x.click();else ov.classList.remove('on');return}
 if(e.key!=='Tab')return;const f=[...ov.querySelectorAll('a[href],button:not([disabled]),input:not([disabled]),select:not([disabled]),textarea:not([disabled]),[tabindex]:not([tabindex="-1"])')].filter(x=>x.offsetParent!==null);
 if(!f.length){e.preventDefault();return}const a=f[0],z=f[f.length-1];
 if(e.shiftKey&&(document.activeElement===a||!ov.contains(document.activeElement))){e.preventDefault();z.focus()}else if(!e.shiftKey&&(document.activeElement===z||!ov.contains(document.activeElement))){e.preventDefault();a.focus()}});
const TT=x=>document.documentElement.lang==='pt-BR'&&window.BM_tr?window.BM_tr(x):x;const esc2=x=>String(x).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
// Campos de número: teclado numérico no celular (inputmode) e a roda do mouse não muda o valor sem querer.
function numFields(root){(root||document).querySelectorAll('input[type=number]:not([inputmode])').forEach(i=>i.setAttribute('inputmode','numeric'))}
addEventListener('wheel',e=>{const t=e.target;if(t&&t.type==='number'&&document.activeElement===t)t.blur()},{passive:true});
function decorate(root){a11y();numFields(root);
 (root||document).querySelectorAll('.card h2').forEach(h=>{if(h.querySelector('.ic'))return;const t=h.textContent.trim();const m=MAP.find(([r])=>r.test(t));const k=m?m[1]:'star';
  const sp=document.createElement('span');sp.className='ic'+(k==='SYM'?' sym':'');sp.innerHTML=k==='SYM'?sym(curPath()):IC[k];h.prepend(sp);
  // fonte da regra: capítulo e seção do livro logo abaixo do título do card
  const sr=SRC.find(([r])=>r.test(t));if(sr&&!(h.nextElementSibling&&h.nextElementSibling.classList.contains('cite'))){const c=document.createElement('p');c.className='cite';c.textContent=sr[1];h.after(c)}});
 const pw=document.getElementById('pw');
 if(pw&&!document.getElementById('pathgrid')){const card=pw.closest('.card');
  const head=document.createElement('div');head.className='pathhead';head.id='pathhead';
  const g=document.createElement('div');g.className='pathgrid';g.id='pathgrid';g.setAttribute('role','group');g.setAttribute('aria-label',TT('Choose a pathway'));
  g.innerHTML=[...pw.options].map(o=>`<button type="button" data-pathpick="${o.value}" aria-pressed="${o.value===pw.value}" title="${esc2(TT(o.value+' Pathway'))}">${sym(o.value)}<span>${o.value}</span></button>`).join('');
  const f2=pw.closest('.f2');f2.parentNode.insertBefore(head,f2);f2.parentNode.insertBefore(g,f2.nextSibling);
  const vol=[...pw.options].findIndex(o=>o.value===pw.value)<12?'Volume I':'Volume II';
  head.innerHTML=`${sym(pw.value)}<div><b>${esc2(TT(pw.value+' Pathway'))}</b><span>${vol} · ${esc2(TT('pick a sigil below or use the list'))}</span></div>`}
}
// os desenhos dos Caminhos podem chegar depois da 1ª pintura: troca só os ícones, sem redesenhar a ficha
window.BM_decoSym=function(){document.querySelectorAll('.card h2 .ic.sym').forEach(sp=>{sp.innerHTML=sym(curPath())});
 ['pathhead','pathgrid'].forEach(id=>{const e=document.getElementById(id);if(e)e.remove()});decorate()};
document.addEventListener('click',e=>{const b=e.target.closest('[data-pathpick]');if(!b)return;const pw=document.getElementById('pw');if(!pw)return;pw.value=b.dataset.pathpick;pw.dispatchEvent(new Event('change',{bubbles:true}))});
function tabs(){Object.entries(TABIC).forEach(([id,k])=>{const a=document.getElementById(id);if(a&&!a.querySelector('svg')){const t=a.textContent;a.innerHTML=IC[k]+`<span>${t}</span>`;a.setAttribute('aria-label',t)}})}
let busy=false;const mo=new MutationObserver(()=>{if(busy)return;busy=true;try{decorate();mo.takeRecords()}finally{busy=false}});
function start(){tabs();decorate();['main','#ov','#seal'].forEach(s=>{const el=document.querySelector(s);if(el)mo.observe(el,{childList:true,subtree:true})});bg();clock()}
/* pocket-watch drawing behind the masthead */
function clock(){const el=document.getElementById('clockbg');if(!el)return;const R=['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI'];let s='';
 for(let i=0;i<60;i++){const a=i*Math.PI/30,r1=128,r2=i%5?122:114;s+=`<line x1="${150+r1*Math.sin(a)}" y1="${150-r1*Math.cos(a)}" x2="${150+r2*Math.sin(a)}" y2="${150-r2*Math.cos(a)}" stroke-width="${i%5?.8:1.6}"/>`}
 R.forEach((n,i)=>{const a=i*Math.PI/6;s+=`<text x="${150+98*Math.sin(a)}" y="${150-98*Math.cos(a)+6}" text-anchor="middle" font-family="Cinzel,serif" font-size="17" fill="currentColor" stroke="none">${n}</text>`});
 el.innerHTML=`<g fill="none" stroke="currentColor">${s}<circle cx="150" cy="150" r="140" stroke-width="2"/><circle cx="150" cy="150" r="132" stroke-width=".8"/><circle cx="150" cy="150" r="70" stroke-width=".6" stroke-dasharray="2 5"/>
 <path d="M150 150 112 108" stroke-width="5" stroke-linecap="round"/><path d="M150 150 198 112" stroke-width="3" stroke-linecap="round"/><circle cx="150" cy="150" r="7" fill="currentColor"/></g>`}
/* night, fog, tentacles and stars on a canvas */
function bg(){const c=document.getElementById('bmbg');if(!c)return;const x=c.getContext('2d');
 function draw(){const w=c.width=innerWidth*Math.min(2,devicePixelRatio||1),h=c.height=innerHeight*Math.min(2,devicePixelRatio||1);
  x.fillStyle='#0d0e16';x.fillRect(0,0,w,h);
  let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
  for(let i=0;i<7;i++){const gx=rnd()*w,gy=h*(.45+rnd()*.6),r=(.25+rnd()*.35)*Math.max(w,h);const g=x.createRadialGradient(gx,gy,0,gx,gy,r);g.addColorStop(0,'rgba(120,118,150,.10)');g.addColorStop(1,'rgba(120,118,150,0)');x.fillStyle=g;x.fillRect(0,0,w,h)}
  const tent=(x0,y0,ang,L,w0,curl)=>{const n=90;const pts=[];let a=ang,px=x0,py=y0;for(let i=0;i<n;i++){const t=i/n;a+=curl*(.018+t*t*.09)+Math.sin(i*.21)*.012;px+=Math.cos(a)*L/n;py+=Math.sin(a)*L/n;pts.push([px,py,w0*(1-t*.92)])}
   x.beginPath();pts.forEach((p,i)=>{const q=pts[Math.min(i+1,n-1)],nx=-(q[1]-p[1]),ny=q[0]-p[0],l=Math.hypot(nx,ny)||1;const X=p[0]+nx/l*p[2],Y=p[1]+ny/l*p[2];i?x.lineTo(X,Y):x.moveTo(X,Y)});
   for(let i=n-1;i>=0;i--){const p=pts[i],q=pts[Math.min(i+1,n-1)],nx=-(q[1]-p[1]),ny=q[0]-p[0],l=Math.hypot(nx,ny)||1;x.lineTo(p[0]-nx/l*p[2],p[1]-ny/l*p[2])}
   x.closePath();x.fillStyle='rgba(54,52,72,.55)';x.fill();x.strokeStyle='rgba(150,140,175,.18)';x.lineWidth=1;x.stroke()};
  const k=Math.max(w,h)/1400;
  tent(-40*k,h*.18,-.25,w*.42,22*k,1.1);tent(w+40*k,h*.12,Math.PI+.35,w*.36,18*k,-1.2);tent(-30*k,h*.86,-.6,w*.32,20*k,1.3);tent(w+30*k,h*.92,Math.PI+.7,w*.4,24*k,-1.1);
  for(let i=0;i<140;i++){const sx=rnd()*w,sy=rnd()*h,r=rnd()*1.2*k+.3;x.fillStyle=`rgba(235,229,214,${.15+rnd()*.5})`;x.beginPath();x.arc(sx,sy,r,0,7);x.fill()}
  for(let i=0;i<9;i++){const sx=rnd()*w,sy=rnd()*h,r=(3+rnd()*4)*k;x.fillStyle='rgba(235,229,214,.55)';x.beginPath();x.moveTo(sx,sy-r);x.lineTo(sx+r*.22,sy-r*.22);x.lineTo(sx+r,sy);x.lineTo(sx+r*.22,sy+r*.22);x.lineTo(sx,sy+r);x.lineTo(sx-r*.22,sy+r*.22);x.lineTo(sx-r,sy);x.lineTo(sx-r*.22,sy-r*.22);x.closePath();x.fill()}}
 draw();let t;addEventListener('resize',()=>{clearTimeout(t);t=setTimeout(draw,150)})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
