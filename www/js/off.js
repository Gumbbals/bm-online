// Itens 884 e 885: uso offline neste aparelho. Mostra quanto o site ocupa guardado para uso sem internet, deixa escolher
// quais Caminhos ficam guardados e limpar essa cópia. Só mexe no cache do site (Cache Storage); fichas, backups e
// preferências ficam em outros lugares e nunca são apagados daqui.
import {$,esc,L,toast} from './util.js';
const X=()=>L==='pt'?{h:'Uso offline neste aparelho',sz:s=>`Cópia do site guardada para uso sem internet: ${s}.`,no:'Este navegador não informa o tamanho.',cl:'Limpar a cópia offline',cld:'Cópia offline apagada. O site baixa de novo o essencial na próxima visita.',note:'Limpar não apaga fichas, backups nem preferências: só a cópia do site.',ph:'Caminhos para ler sem internet',phs:'Os Caminhos que você já abriu ficam guardados. Marque outros para baixar agora.',dl:'Baixar os marcados',got:n=>n===1?'1 Caminho guardado.':`${n} Caminhos guardados.`,ok:'guardado',all:'Marcar todos'}
 :{h:'Offline use on this device',sz:s=>`Copy of the site kept for use without internet: ${s}.`,no:'This browser doesn’t report the size.',cl:'Clear the offline copy',cld:'Offline copy cleared. The site downloads the essentials again on your next visit.',note:'Clearing doesn’t delete sheets, backups or preferences: only the site’s copy.',ph:'Pathways to read without internet',phs:'Pathways you have opened are already kept. Tick others to download now.',dl:'Download the ticked ones',got:n=>n===1?'1 Pathway kept.':`${n} Pathways kept.`,ok:'kept',all:'Tick all'};
const mb=b=>b<1048576?Math.max(1,Math.round(b/1024))+' KB':(b/1048576).toFixed(1)+' MB';
async function size(){try{if(!('caches' in self))return null;const e=navigator.storage&&navigator.storage.estimate?await navigator.storage.estimate():null;
 if(e&&e.usageDetails&&typeof e.usageDetails.caches==='number')return e.usageDetails.caches;return e?e.usage:null}catch(_){return null}}
const has=async u=>{try{return !!(await caches.match(u))}catch(_){return false}};
export async function mount(box){if(!box)return;const x=X();if(!('caches' in self)){box.innerHTML='';return}
 let idx=[];try{idx=await fetch('data/cam/idx.json').then(r=>r.json())}catch(_){}
 const draw=async()=>{const s=await size(),got=await Promise.all(idx.map((_,i)=>has('data/cam/'+i+'.json')));
  box.innerHTML=`<h3 style="margin:0 0 6px">${esc(x.h)}</h3><p class="sm" style="margin:0 0 6px">${esc(s==null?x.no:x.sz(mb(s)))}</p>
   <div class="row" style="flex-wrap:wrap;gap:8px"><button type="button" class="btn ghost sm" id="offcl">${esc(x.cl)}</button></div><p class="sub sm">${esc(x.note)}</p>
   ${idx.length?`<details class="offp"><summary>${esc(x.ph)}</summary><p class="sub sm">${esc(x.phs)}</p><button type="button" class="link sm" id="offall">${esc(x.all)}</button>
    <ul class="offl" style="list-style:none;padding:0;columns:2 14em;margin:6px 0">${idx.map((c,i)=>`<li><label><input type="checkbox" value="${i}" ${got[i]?'checked disabled':''}> ${esc(L==='pt'?c.pt:c.en)}${got[i]?` <span class="muted sm">· ${esc(x.ok)}</span>`:''}</label></li>`).join('')}</ul>
    <button type="button" class="btn ghost sm" id="offdl">${esc(x.dl)}</button></details>`:''}`;
  $('#offcl',box).onclick=async e=>{e.target.disabled=true;try{for(const k of await caches.keys())if(/^bm-/.test(k))await caches.delete(k)}catch(_){}toast(x.cld);await draw()};
  const all=$('#offall',box);if(all)all.onclick=()=>box.querySelectorAll('.offl input:not(:disabled)').forEach(c=>c.checked=true);
  const dl=$('#offdl',box);if(dl)dl.onclick=async()=>{const sel=[...box.querySelectorAll('.offl input:checked:not(:disabled)')].map(c=>c.value);if(!sel.length)return;dl.disabled=true;
   let n=0;const c=await caches.open((await caches.keys()).find(k=>/^bm-v\d+$/.test(k))||'bm-extra');
   for(const i of sel){try{const u='data/cam/'+i+'.json',r=await fetch(u);if(r.ok){await c.put(u,r.clone());n++}}catch(_){}}
   toast(x.got(n));const op=$('details.offp',box);await draw();const o2=$('details.offp',box);if(o2&&op)o2.open=true}};
 await draw()}
