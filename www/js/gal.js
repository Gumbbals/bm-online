// Itens 668 e 655: galeria da campanha, sempre com crédito. Cada imagem de cena que o Mestre usa entra sozinha na galeria;
// Item 537: logo abaixo, a lista de itens e Artefatos que o Mestre já entregou à mesa.
// o Mestre também acrescenta retratos de NPC e outras imagens, e o crédito é obrigatório (sem arte de terceiros sem nome).
import {esc,L,toast} from './util.js';
const ok=u=>{try{const x=new URL(u);return x.protocol==='https:'&&u.length<=400}catch(e){return false}};
const X=()=>L==='pt'?{h:'Galeria da campanha',sub:'Imagens de cena e retratos de NPC, sempre com o crédito.',none:'Nenhuma imagem ainda.',t:'Título (ex.: nome do NPC)',u:'Endereço da imagem (https)',c:'Crédito (artista e fonte)',add:'Acrescentar',need:'O crédito é obrigatório.',bad:'Use um endereço https de imagem.',rm:'Tirar',cr:'Crédito'}
 :{h:'Campaign gallery',sub:'Scene images and NPC portraits, always credited.',none:'No images yet.',t:'Title (e.g. NPC name)',u:'Image address (https)',c:'Credit (artist and source)',add:'Add',need:'Credit is required.',bad:'Use an https image address.',rm:'Remove',cr:'Credit'};
export function mount(el,{id,store,gm,addClean}){if(el.querySelector('#galbox'))return;const anchor=el.querySelector(gm?'#gxbox':'#cnote');if(!anchor)return;const x=X();
 const d=document.createElement('details');d.id='galbox';d.className=gm?'':'panel';d.style.marginTop='12px';anchor.after(d);let C=null;
 const put=G=>store.updateCampaign(id,{gal:G.slice(-40)});
 const draw=()=>{const G=(C&&Array.isArray(C.gal))?C.gal:[];const op=d.open;
  d.innerHTML=`<summary><b>${esc(x.h)}</b> <span class="muted sm">${G.length?G.length:''}</span></summary><p class="muted sm" style="margin:6px 0">${esc(x.sub)}</p>
   ${G.length?`<div class="galg" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:10px">${G.map((g,i)=>`<figure style="margin:0"><img src="${esc(g.u)}" alt="${esc(g.t||x.h)}" loading="lazy" referrerpolicy="no-referrer" style="width:100%;aspect-ratio:1;object-fit:cover;border-radius:6px;border:1px solid var(--line)"><figcaption class="sm">${g.t?`<b>${esc(g.t)}</b><br>`:''}<span class="muted">${esc(x.cr)}: ${esc(g.c||'—')}</span>${gm?` <button type="button" class="link sm" data-grm="${i}">${esc(x.rm)}</button>`:''}</figcaption></figure>`).join('')}</div>`:`<p class="muted sm">${esc(x.none)}</p>`}
   ${gm?`<form id="galf" class="row" style="flex-wrap:wrap;gap:6px;margin-top:10px"><label class="sr" for="galt">${esc(x.t)}</label><input id="galt" maxlength="80" placeholder="${esc(x.t)}"><label class="sr" for="galu">${esc(x.u)}</label><input id="galu" type="url" maxlength="400" placeholder="${esc(x.u)}" style="flex:1;min-width:14em"><label class="sr" for="galc">${esc(x.c)}</label><input id="galc" maxlength="120" placeholder="${esc(x.c)}"><button class="btn sm" type="submit">${esc(x.add)}</button></form>`:''}`;d.open=op;
  if(!gm)return;
  d.querySelector('#galf').onsubmit=async e=>{e.preventDefault();const u=d.querySelector('#galu').value.trim(),c=d.querySelector('#galc').value.trim(),t=d.querySelector('#galt').value.trim();
   if(!ok(u)){toast(x.bad);return}if(!c){toast(x.need);d.querySelector('#galc').focus();return}
   const G=(C.gal||[]).filter(g=>g.u!==u);G.push({u,c:c.slice(0,120),t:t.slice(0,80),at:Date.now()});try{await put(G)}catch(er){console.warn(er)}};
  d.querySelectorAll('[data-grm]').forEach(b=>b.onclick=async()=>{const G=(C.gal||[]).slice();G.splice(+b.dataset.grm,1);try{await put(G)}catch(er){console.warn(er)}})};
 const rv=document.createElement('details');rv.id='revbox';rv.className=gm?'':'panel';rv.style.marginTop='12px';d.after(rv);
 const drawRev=()=>{const R=(C&&Array.isArray(C.rev))?C.rev:[];rv.hidden=!R.length;if(!R.length)return;const op=rv.open;rv.innerHTML=`<summary><b>${L==='pt'?'Itens e Artefatos revelados':'Items and Artifacts revealed'}</b> <span class="muted sm">${R.length}</span></summary><ul class="sm" style="margin:8px 0 0;padding-left:1.2em">${R.slice().reverse().map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`;rv.open=op};
 const un=store.watchCampaign(id,v=>{C=v;drawRev();
  // a imagem de cena usada pelo Mestre entra na galeria com o crédito que veio com ela
  if(gm&&v&&v.sceneImg&&ok(v.sceneImg)&&v.sceneCr&&!(v.gal||[]).some(g=>g.u===v.sceneImg)){put([...(v.gal||[]),{u:v.sceneImg,c:String(v.sceneCr).slice(0,120),t:String(v.scene||'').slice(0,80),at:Date.now()}]).catch(()=>{})}
  if(document.activeElement&&d.contains(document.activeElement)&&/^gal[tuc]$/.test(document.activeElement.id))return;draw()});addClean&&addClean(un)}
