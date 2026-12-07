// Wiki da mesa (separada de camp.js). Páginas públicas ficam no documento da campanha (C.wiki, todos leem, só o Mestre escreve).
// Item 665: páginas só do Mestre ficam em campaigns/{id}/gm/wiki, que só o Mestre lê pelas regras do Firestore,
// até ele revelar; revelar move a página para a lista pública. Nada novo nas regras.
import {$,esc,L,t,toast} from './util.js';
const WK=()=>L==='pt'?{h:'Wiki da mesa',sub:'Lugares, pessoas e fatos da campanha. Todos da mesa leem; só o Mestre escreve. Use [[Título]] para ligar páginas.',none:'Nenhuma página ainda.',add:'Nova página',edit:'Editar',del:'Apagar página',delQ:'Apagar esta página?',yes:'Apagar',no:'Cancelar',save:'Salvar',cancel:'Cancelar',t:'Título',x:'Texto',back:'Todas as páginas',miss:'(página ainda não escrita)',full:'Limite de 40 páginas.',saved:'Página salva.',
  hid:'Só o Mestre vê por enquanto (revelar depois)',hb:'Só o Mestre',rev:'Revelar à mesa',revd:'Página revelada à mesa.',hidN:'Os jogadores não veem esta página nem os links para ela.'}
 :{h:'Table wiki',sub:'Places, people and facts of the campaign. Everyone at the table reads; only the GM writes. Use [[Title]] to link pages.',none:'No pages yet.',add:'New page',edit:'Edit',del:'Delete page',delQ:'Delete this page?',yes:'Delete',no:'Cancel',save:'Save',cancel:'Cancel',t:'Title',x:'Text',back:'All pages',miss:'(page not written yet)',full:'Limit of 40 pages.',saved:'Page saved.',
  hid:'Only the GM sees it for now (reveal later)',hb:'GM only',rev:'Reveal to the table',revd:'Page revealed to the table.',hidN:'Players do not see this page or links to it.'};
export function mount({el,c,id,gm,C,setC,hook}){
 let wsel=null,wedit=null,hid=null,ld=false;
 const pub=()=>{const x=C();return Array.isArray(x&&x.wiki)?x.wiki:[]};
 const all=()=>gm()?pub().concat((hid||[]).map(p=>({...p,h:1}))):pub();
 const load=()=>{if(ld||!gm())return;ld=true;c.store.getGm(id,'wiki').then(d=>{hid=Array.isArray(d&&d.pages)?d.pages:[];render(true)}).catch(e=>{console.warn(e);hid=[]})};
 const wtext=x=>esc(x||'').split(/\n{2,}/).map(par=>`<p>${par.replace(/\n/g,'<br>').replace(/\[\[([^\]\n]{1,80})\]\]/g,(m,ti)=>{const pg=all().find(q=>q.t.toLowerCase()===ti.toLowerCase());return pg?`<button type="button" class="link" data-wp="${esc(pg.id)}">${ti}</button>`:`<span class="muted">${ti} ${esc(WK().miss)}</span>`})}</p>`).join('');
 const badge=q=>q.h?` <span class="badge whb">${esc(WK().hb)}</span>`:'';
 function render(force){const box=$('#wiki',el);if(!box)return;load();const f=box.querySelector('#wf');if(!force&&f&&f.contains(document.activeElement))return;const w=WK(),P=all();
  if(wedit){box.innerHTML=`<h3>${esc(w.h)}</h3><form id="wf"><label class="f">${esc(w.t)}<input type="text" id="wt" maxlength="80" required value="${esc(wedit.t||'')}"></label><label class="f">${esc(w.x)}<textarea id="wx" maxlength="4000" rows="10">${esc(wedit.x||'')}</textarea></label><label class="sm"><input type="checkbox" id="wh" ${wedit.h?'checked':''}> ${esc(w.hid)}</label><div class="row" style="margin-top:8px"><button class="btn sm" type="submit">${esc(w.save)}</button><button class="btn ghost sm" type="button" id="wc">${esc(w.cancel)}</button></div></form>`;return}
  const cur=P.find(q=>q.id===wsel);
  if(cur){box.innerHTML=`<div class="row" style="justify-content:space-between"><button type="button" class="link" id="wb">← ${esc(w.back)}</button>${gm()?`<span class="row">${cur.h?`<button class="btn sm" type="button" id="wr">${esc(w.rev)}</button>`:''}<button class="btn ghost sm" type="button" id="we">${esc(w.edit)}</button><button class="btn bad sm" type="button" id="wd">${esc(w.del)}</button></span>`:''}</div><h3>${esc(cur.t)}${badge(cur)}</h3>${cur.h?`<p class="sm muted">${esc(w.hidN)}</p>`:''}<div class="wtx">${wtext(cur.x)}</div>`;return}
  box.innerHTML=`<div class="row" style="justify-content:space-between"><h3 style="margin:0">${esc(w.h)}</h3>${gm()?`<button class="btn ghost sm" type="button" id="wn">${esc(w.add)}</button>`:''}</div><p class="sub sm">${esc(w.sub)}</p>${P.length?`<ul class="wlist">${[...P].sort((a,b)=>a.t.localeCompare(b.t,L==='pt'?'pt-BR':'en')).map(q=>`<li><button type="button" class="link" data-wp="${esc(q.id)}">${esc(q.t)}</button>${badge(q)}</li>`).join('')}</ul>`:`<p class="empty">${esc(w.none)}</p>`}`;hook()}
 const strip=p=>({id:p.id,t:p.t,x:p.x,at:p.at});
 // grava as duas listas; a pública vai no documento da campanha, a oculta no documento do Mestre
 async function put(pl,hl){try{if(pl)await c.store.updateCampaign(id,{wiki:pl.map(strip)});if(hl)await c.store.setGm(id,'wiki',{pages:hl.map(strip)});if(pl)setC({...C(),wiki:pl.map(strip)});if(hl)hid=hl.map(strip);return true}catch(e){console.warn(e);toast(t().sheet.err);return false}}
 el.addEventListener('click',async e=>{const b=e.target.closest('#wiki button');if(!b)return;const w=WK();
  if(b.dataset.wp){wsel=b.dataset.wp;wedit=null;render(true);return}
  if(b.id==='wb'){wsel=null;render(true);return}
  if(b.id==='wn'){if(pub().length>=40&&(hid||[]).length>=40){toast(w.full);return}wedit={id:'',t:'',x:''};render(true);$('#wt',el).focus();return}
  if(b.id==='we'){const cur=all().find(q=>q.id===wsel);if(cur){wedit={...cur};render(true);$('#wx',el).focus()}return}
  if(b.id==='wc'){wedit=null;render(true);return}
  if(b.id==='wr'){const pg=(hid||[]).find(q=>q.id===wsel);if(!pg)return;if(pub().length>=40){toast(w.full);return}b.disabled=true;
   if(await put([...pub(),{...pg,at:Date.now()}],(hid||[]).filter(q=>q.id!==wsel))){toast(w.revd);render(true)}else b.disabled=false;return}
  if(b.id==='wd'){const box=b.parentElement;box.innerHTML=`<span class="sm" style="color:var(--bad)">${esc(w.delQ)}</span><button class="btn bad sm" type="button" id="wdy">${esc(w.yes)}</button><button class="btn ghost sm" type="button" id="wdn">${esc(w.no)}</button>`;return}
  if(b.id==='wdn'){render(true);return}
  if(b.id==='wdy'){const isH=(hid||[]).some(q=>q.id===wsel);const ok=isH?await put(null,hid.filter(q=>q.id!==wsel)):await put(pub().filter(q=>q.id!==wsel),null);if(ok){wsel=null;render()}return}});
 el.addEventListener('submit',async e=>{if(e.target.id!=='wf')return;e.preventDefault();const tt=$('#wt',el).value.trim().slice(0,80),xx=$('#wx',el).value.slice(0,4000),hh=!!($('#wh',el)&&$('#wh',el).checked);if(!tt)return;
  const pid=wedit.id||Math.random().toString(36).slice(2,10),pg={id:pid,t:tt,x:xx,at:Date.now()};
  const P=pub().filter(q=>q.id!==pid),H=(hid||[]).filter(q=>q.id!==pid),wasH=(hid||[]).some(q=>q.id===pid),wasP=pub().some(q=>q.id===pid);
  if((hh?H:P).length>=40){toast(WK().full);return}
  const tgt=hh?[...H,pg]:[...P,pg];
  // grava só o que mudou: a lista de destino e, se a página trocou de lado, a de origem
  const ok=hh?await put(wasP?P:null,tgt):await put(tgt,wasH?H:null);
  if(ok){wedit=null;wsel=pid;render(true);toast(WK().saved)}});
 return {render,pages:all};
}
