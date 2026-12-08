// Itens 762 e 763: cópias na nuvem de uma ficha (#/copias/<id>). Mostra as versões guardadas com uma prévia
// e restaura qualquer uma como ficha nova, sem apagar a atual.
import {$,esc,L,toast,pathName} from './util.js';
const X=()=>L==='pt'?{h:'Cópias na nuvem',sub:'O site guarda sozinho até 10 versões desta ficha, no máximo uma a cada 30 minutos de edição. Só você vê.',none:'Ainda não há cópias desta ficha. Elas aparecem depois que você edita a ficha com a conta ligada.',restore:'Restaurar como ficha nova',done:'Versão restaurada como ficha nova.',back:'Voltar à ficha',need:'Entre na conta para ver as cópias na nuvem.',sfx:' (cópia de ',seq:'Sequência',fields:'campos preenchidos',prev:'Prévia'}
 :{h:'Cloud copies',sub:'The site keeps up to 10 versions of this sheet on its own, at most one every 30 minutes of editing. Only you see them.',none:'No copies of this sheet yet. They appear after you edit the sheet while signed in.',restore:'Restore as a new sheet',done:'Version restored as a new sheet.',back:'Back to the sheet',need:'Sign in to see cloud copies.',sfx:' (copy from ',seq:'Sequence',fields:'filled fields',prev:'Preview'};
const fd=t=>new Date(t).toLocaleString(L==='pt'?'pt-BR':'en',{dateStyle:'medium',timeStyle:'short'});
const filled=d=>{let n=0;const w=v=>{if(v==null||v==='')return;if(typeof v==='object'){for(const k in v)w(v[k])}else n++};w(d);return n};
export async function view(el,[id],c){const x=X();id=decodeURIComponent(id||'');
 if(!c.store.user()){el.innerHTML=`<h1>${esc(x.h)}</h1><p class="notice">${esc(x.need)}</p>`;return}
 let H=[];try{H=(await c.store.listBackups(id)).slice().reverse()}catch(e){console.warn(e)}
 el.innerHTML=`<div class="head"><div><h1>${esc(x.h)}</h1><p class="sub">${esc(x.sub)}</p></div><a class="btn ghost sm" href="#/ficha/${encodeURIComponent(id)}">${esc(x.back)}</a></div>
  ${H.length?H.map((h,i)=>{const m=h.m||{},d=h.d||{};return `<section class="panel" style="margin-bottom:10px"><h2 class="h3" style="margin:0">${esc(fd(h.at))}</h2>
   <p class="sm" style="margin:4px 0">${esc(m.name||d.name||'—')} · ${esc(pathName(m.path||d.path||''))}${m.seq!=null?` · ${esc(x.seq)} ${esc(String(m.seq))}${m.seqName?' ('+esc(m.seqName)+')':''}`:''} · ${filled(d)} ${esc(x.fields)}</p>
   <details><summary class="sm">${esc(x.prev)}</summary><pre class="sm" style="white-space:pre-wrap;max-height:240px;overflow:auto">${esc(JSON.stringify(d,null,1).slice(0,4000))}</pre></details>
   <button type="button" class="btn ghost sm" data-bkr="${i}">${esc(x.restore)}</button></section>`}).join(''):`<p class="empty">${esc(x.none)}</p>`}`;
 el.addEventListener('click',async e=>{const b=e.target.closest('[data-bkr]');if(!b)return;b.disabled=true;const h=H[+b.dataset.bkr];if(!h)return;const m=h.m||{};
  try{const nm=(m.name||h.d.name||'Beyonder')+x.sfx+new Date(h.at).toLocaleDateString(L==='pt'?'pt-BR':'en')+')';
   const nid=await c.store.createSheet({name:nm.slice(0,80),path:m.path||h.d.path||'Fool',seq:m.seq??9,seqName:m.seqName||'',tier:m.tier||'Low Sequence',sum:{}},{...h.d,name:nm.slice(0,80)});
   toast(x.done);location.hash='#/ficha/'+encodeURIComponent(nid)}catch(er){console.warn(er);b.disabled=false}})}
