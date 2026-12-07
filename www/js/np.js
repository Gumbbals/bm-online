// Compêndio: Volume IV, Caminhos não padrão (itens 94, 541–555, 512). Dados em data/np-{en,pt}.json (build/vol4_to_np.py).
// Fica atrás de “Conteúdo avançado” (aviso uma vez por aparelho). Cada capítulo é uma lista de blocos de texto puro:
// o site escapa tudo e só aplica negrito e itálico; [Adaptação] ganha destaque; tabelas de d6 têm botão de rolar.
import {$,esc,L,toast} from './util.js';
const PT=()=>L==='pt';
const S=()=>PT()?{gateH:'Conteúdo avançado: Caminhos não padrão',gate:'O Volume IV trata dos dez Caminhos de fora dos 22, ligados às Divindades Exteriores. Traz horror cósmico, sacrifício humano em rituais e temas de corpo e desejo, sempre fora de cena. É para mesas que já conhecem os Caminhos padrão.',
 open:'Mostrar o Volume IV',hide:'Esconder de novo',toc:'Capítulos',err:'Não deu para carregar o Volume IV.',roll:'Rolar 1d6',rolled:n=>`Saiu ${n}.`,adapt:'Mecânica criada para o jogo',src:'Volume IV · Caminhos não padrão'}
:{gateH:'Advanced content: Non-standard Pathways',gate:'Volume IV covers the ten Pathways outside the 22, tied to the Outer Deities. It has cosmic horror, human sacrifice in rituals and themes of body and desire, always off-screen. It is meant for tables that already know the standard Pathways.',
 open:'Show Volume IV',hide:'Hide it again',toc:'Chapters',err:'Could not load Volume IV.',roll:'Roll 1d6',rolled:n=>`Rolled ${n}.`,adapt:'Mechanics made for the game',src:'Volume IV · Non-standard Pathways'};
let D=null,DL='';
const inl=x=>esc(x).replace(/\*\*\*([^*]+)\*\*\*/g,'<b><i>$1</i></b>').replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>').replace(/(^|[^*])\*([^*\n]+)\*/g,'$1<i>$2</i>')
 .replace(/\[(Adaptation|Adaptação)\]/g,`<span class="npad" title="${esc(S().adapt)}">[$1]</span>`).replace(/\n/g,'<br>');
function block(b,i){
 if(b.k==='h2')return `<h3 class="nph2">${inl(b.x)}</h3>`;if(b.k==='h3')return `<h4>${inl(b.x)}</h4>`;if(b.k==='h4')return `<h5>${inl(b.x)}</h5>`;
 if(b.k==='p')return `<p>${inl(b.x)}</p>`;if(b.k==='ul')return `<ul>${b.x.map(x=>`<li>${inl(x)}</li>`).join('')}</ul>`;
 if(b.k==='box')return `<aside class="npbox">${inl(b.x)}</aside>`;
 if(b.k==='table'){const d6=/^\**d6\**$/i.test(String(b.r[0][0]).replace(/\*/g,'').trim());
  return `<div class="tw" tabindex="0" role="region"><table class="t lt"><thead><tr>${b.r[0].map(h=>`<th scope="col">${inl(h.replace(/\*\*/g,''))}</th>`).join('')}</tr></thead><tbody>${b.r.slice(1).map(r=>`<tr>${r.map((c,j)=>j===0?`<th scope="row">${inl(c)}</th>`:`<td>${inl(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>${d6?`<p><button type="button" class="btn ghost sm" data-d6="${i}">${esc(S().roll)}</button> <span class="sm" aria-live="polite" data-d6o="${i}"></span></p>`:''}`}
 return ''}
export async function view(box,arg){const s=S();let on=false;try{on=localStorage.getItem('bm-adv')==='1'}catch(e){}
 if(!on){box.innerHTML=`<div class="panel npgate"><h3>${esc(s.gateH)}</h3><p>${esc(s.gate)}</p><button type="button" class="btn" id="npon">${esc(s.open)}</button></div>`;
  $('#npon',box).onclick=()=>{try{localStorage.setItem('bm-adv','1')}catch(e){}view(box,arg)};return}
 try{if(!D||DL!==L){D=await fetch(`data/np-${PT()?'pt':'en'}.json`).then(r=>{if(!r.ok)throw new Error(r.status);return r.json()});DL=L}}catch(e){console.warn(e);box.innerHTML=`<p class="notice bad">${esc(s.err)}</p>`;return}
 const ix=Math.max(0,Math.min(D.length-1,arg!==undefined&&arg!==''?+arg||0:1)),c=D[ix];let part='';
 box.innerHTML=`<div class="npw"><nav class="nptoc" aria-label="${esc(s.toc)}"><h3>${esc(s.toc)}</h3><ol>${D.map((x,i)=>{const h=x.part&&x.part!==part?`<li class="nppart">${esc(part=x.part)}</li>`:'';return h+`<li><a href="#/compendio/naopadrao/${i}" ${i===ix?'aria-current="page"':''}>${esc(x.t)}</a></li>`}).join('')}</ol>
  <button type="button" class="btn ghost sm" id="npoff">${esc(s.hide)}</button></nav>
  <article class="prose npc"><p class="kick">${esc(s.src)}</p><h2>${esc(c.t)}</h2>${c.b.map(block).join('')}
  <p class="row" style="justify-content:space-between;margin-top:24px">${ix>0?`<a href="#/compendio/naopadrao/${ix-1}">← ${esc(D[ix-1].t)}</a>`:'<span></span>'}${ix<D.length-1?`<a href="#/compendio/naopadrao/${ix+1}">${esc(D[ix+1].t)} →</a>`:''}</p></article></div>`;
 if(box.dataset.npl)return;box.dataset.npl='1';
 box.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
  if(b.id==='npoff'){try{localStorage.removeItem('bm-adv')}catch(x){}view(box,arg);return}
  if(b.dataset.d6!==undefined){const a=new Uint32Array(1);crypto.getRandomValues(a);const n=1+a[0]%6;const o=box.querySelector(`[data-d6o="${b.dataset.d6}"]`);if(o)o.textContent=s.rolled(n);
   const tb=b.closest('p').previousElementSibling;if(tb){tb.querySelectorAll('tbody tr').forEach((r,i)=>r.classList.toggle('hitr',i===n-1))}}})}
