// Item 666: Diário da mesa. Qualquer membro escreve; todos da mesa leem; cada um apaga o que escreveu e o Mestre apaga qualquer entrada.
// Fica em campaigns/{id}/journal (regras do Firestore com testes em build/rules_test). Sem edição depois de publicar, como um livro de bordo.
import {$,esc,L,t,toast,fmtDate} from './util.js';
const J=()=>L==='pt'?{h:'Diário da mesa',sub:'Qualquer pessoa da mesa escreve aqui: o que aconteceu, pistas, teorias. Todos leem.',ph:'O que aconteceu na sessão?',post:'Publicar no diário',none:'Ninguém escreveu ainda.',del:'Apagar',delQ:'Apagar esta entrada?',yes:'Apagar',no:'Cancelar',ok:'Publicado no diário.',left:n=>`${n} caracteres restantes`}
 :{h:'Table journal',sub:'Anyone at the table writes here: what happened, clues, theories. Everyone reads.',ph:'What happened this session?',post:'Post to the journal',none:'Nobody has written yet.',del:'Delete',delQ:'Delete this entry?',yes:'Delete',no:'Cancel',ok:'Posted to the journal.',left:n=>`${n} characters left`};
const para=x=>esc(x||'').split(/\n{2,}/).map(p=>`<p>${p.replace(/\n/g,'<br>')}</p>`).join('');
export function mount(box,{id,c,gm}){if(!box)return;let list=[];const me=()=>(c.store.user()||{}).uid;
 // o formulário é montado uma vez; só a lista se refaz quando chega entrada nova (não atrapalha quem está digitando)
 const j0=J();box.innerHTML=`<h3>${esc(j0.h)}</h3><p class="sub sm">${esc(j0.sub)}</p><form id="tjf"><label class="sr" for="tjx">${esc(j0.ph)}</label><textarea id="tjx" maxlength="2000" rows="3" placeholder="${esc(j0.ph)}"></textarea><div class="row" style="justify-content:space-between;margin-top:6px"><span class="sm muted" id="tjl" aria-live="polite"></span><button class="btn sm" type="submit">${esc(j0.post)}</button></div></form><div class="tjl"></div>`;
 const draw=()=>{const j=J();$('.tjl',box).innerHTML=list.length?list.map(e=>`<article class="tje"><small class="muted">${esc(e.name||'')}${e.char?' · '+esc(e.char):''} · ${esc(fmtDate(e.at))}</small>${para(e.text)}${e.uid===me()||gm()?`<p class="tjd"><button type="button" class="link sm" data-tjd="${esc(e.id)}">${esc(j.del)}</button></p>`:''}</article>`).join(''):`<p class="empty">${esc(j.none)}</p>`};
 box.addEventListener('input',e=>{if(e.target.id==='tjx'){const n=2000-e.target.value.length;$('#tjl',box).textContent=n<200?J().left(n):''}});
 box.addEventListener('submit',async e=>{if(e.target.id!=='tjf')return;e.preventDefault();const x=$('#tjx',box),v=x.value.trim();if(!v){x.focus();return}
  const b=e.target.querySelector('button[type=submit]');b.disabled=true;try{await c.store.addJournal(id,v,'');x.value='';toast(J().ok)}catch(er){console.warn(er);toast(t().err)}b.disabled=false});
 box.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;const j=J();
  if(b.dataset.tjd){b.parentElement.innerHTML=`<span class="sm" style="color:var(--bad)">${esc(j.delQ)}</span> <button class="btn bad sm" type="button" data-tjy="${esc(b.dataset.tjd)}">${esc(j.yes)}</button> <button class="btn ghost sm" type="button" data-tjn="1">${esc(j.no)}</button>`;return}
  if(b.dataset.tjn){draw();return}
  if(b.dataset.tjy){b.disabled=true;try{await c.store.delJournal(id,b.dataset.tjy)}catch(er){console.warn(er);toast(t().err);draw()}}});
 draw();return c.store.watchJournal(id,x=>{list=x;draw()})}
