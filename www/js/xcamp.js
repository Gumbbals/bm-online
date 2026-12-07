// Itens 669 e 670: exportar a campanha inteira num arquivo (wiki, notas e ameaças do Mestre, plano, diário) e importar
// uma campanha exportada por outro Mestre. O arquivo não leva jogadores, código de convite nem contas; ao importar,
// nasce uma campanha nova, sem jogadores, e o diário vira uma página da wiki (as entradas são de outras pessoas).
import {esc,L,toast} from './util.js';
const KEYS=['desc','wiki','lines','veils','house','link','music','notice','recap','tier','paths','oneshot'];
const X=()=>L==='pt'?{ex:'Exportar a campanha (arquivo)',exs:'Wiki, notas e ameaças do Mestre, plano e diário, num arquivo JSON. Sem jogadores nem convite.',im:'Importar campanha de um arquivo',ims:'Cria uma campanha nova, sem jogadores, a partir de um arquivo exportado por um Mestre.',bad:'Este arquivo não é uma campanha exportada do B&M Online.',done:'Campanha importada.',sfx:' (importada)',jr:'Diário importado',err:'Não deu para importar.'}
 :{ex:'Export the campaign (file)',exs:'Wiki, GM notes and threats, plan and journal, in a JSON file. No players or invite.',im:'Import a campaign from a file',ims:'Creates a new campaign, without players, from a file a GM exported.',bad:'This file is not a campaign exported from B&M Online.',done:'Campaign imported.',sfx:' (imported)',jr:'Imported journal',err:'Could not import.'};
const dl=(o,name)=>{const b=new Blob([JSON.stringify(o,null,1)],{type:'application/json'});const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.append(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},500)};
const slug=s=>String(s||'campanha').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,40)||'campanha';
export async function exportCamp(C,id,store){const camp={name:C.name||''};KEYS.forEach(k=>{if(C[k]!==undefined&&C[k]!==null)camp[k]=C[k]});const gm={};
 for(const d of ['notes','threats','plan']){try{const v=await store.getGm(id,d);if(v)gm[d]=v}catch(e){}}
 let journal=[];try{journal=(await store.listJournal(id)).map(v=>({name:v.name||'',char:v.char||'',text:v.text||'',at:+v.at||0}))}catch(e){console.warn(e)}
 if(gm.threats&&Array.isArray(gm.threats.list))gm.threats={...gm.threats,list:gm.threats.list.map(({_ok,...t})=>t)};
 dl({bm:'campanha',v:1,at:new Date().toISOString(),camp,gm,journal},'bm-campanha-'+slug(C.name)+'-'+new Date().toISOString().slice(0,10)+'.json')}
export async function importCamp(file,store){const x=X();let o;try{o=JSON.parse(await file.text())}catch(e){throw new Error(x.bad)}
 if(!o||o.bm!=='campanha'||!o.camp||typeof o.camp!=='object')throw new Error(x.bad);const c=o.camp;
 const nid=await store.createCampaign((String(c.name||'').slice(0,60)+x.sfx).slice(0,80),String(c.desc||'').slice(0,2000));const P={};
 KEYS.filter(k=>k!=='desc').forEach(k=>{if(c[k]!==undefined)P[k]=c[k]});
 if(Array.isArray(o.journal)&&o.journal.length){const txt=o.journal.map(j=>`**${String(j.name||'—').slice(0,80)}${j.char?' ('+String(j.char).slice(0,80)+')':''}** · ${j.at?new Date(j.at).toLocaleDateString(L==='pt'?'pt-BR':'en'):''}\n${String(j.text||'').slice(0,2000)}`).join('\n\n');
  P.wiki=[...(Array.isArray(P.wiki)?P.wiki:[]),{id:'imp'+Date.now(),t:x.jr,x:txt.slice(0,200000),at:Date.now()}]}
 if(Object.keys(P).length)await store.updateCampaign(nid,P);
 for(const d of ['notes','threats','plan']){if(o.gm&&o.gm[d]&&typeof o.gm[d]==='object'){try{await store.setGm(nid,d,o.gm[d])}catch(e){console.warn(e)}}}
 return nid}
export function exportBtn(box,{id,store}){if(!box||box.querySelector('#xcex'))return;const x=X();const d=document.createElement('div');d.style.marginTop='12px';
 d.innerHTML=`<button type="button" class="btn ghost sm" id="xcex">${esc(x.ex)}</button><p class="muted sm" style="margin:4px 0 0">${esc(x.exs)}</p>`;box.append(d);
 d.querySelector('#xcex').onclick=async e=>{e.target.disabled=true;try{const C=await store.getCampaign(id);if(C)await exportCamp(C,id,store)}catch(er){console.warn(er);toast(x.err)}e.target.disabled=false}}
export function importBtn(el,store){if(el.querySelector('#xcim'))return;const x=X();const hd=el.querySelector('.head');if(!hd)return;const d=document.createElement('div');d.className='xcim';d.style.margin='0 0 18px';
 d.innerHTML=`<label class="btn ghost sm" style="cursor:pointer">${esc(x.im)}<input type="file" id="xcim" accept="application/json,.json" style="position:absolute;opacity:0;width:1px;height:1px"></label> <span class="muted sm">${esc(x.ims)}</span>`;hd.after(d);
 d.querySelector('#xcim').onchange=async e=>{const f=e.target.files&&e.target.files[0];if(!f)return;try{const nid=await importCamp(f,store);toast(x.done);location.hash='#/campanha/'+nid}catch(er){toast(er.message||x.err)}e.target.value=''}}
