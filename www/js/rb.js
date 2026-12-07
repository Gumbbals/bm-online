// Compêndio: Livro de Regras inteiro, capítulo por capítulo (itens 534, 505, 506, 32, 910). Dados em data/rb/{en,pt}-{i}.json,
// gerados por build/rb_to_site.py a partir dos Google Docs do Livro de Regras. Texto puro: o site escapa tudo e só aplica negrito
// e itálico. Caixas “Na mesa · exemplo” ficam recolhidas; cada seção tem link próprio e selo do capítulo.
import {$,esc,L,copy,toast} from './util.js';
const PT=()=>L==='pt';
const S=()=>PT()?{src:'Livro de Regras',toc:'Capítulos',inch:'Neste capítulo',err:'Não deu para carregar o Livro de Regras.',roll:'Rolar 1d6',rolled:n=>`Saiu ${n}.`,link:'Copiar o link desta seção',copied:'Link copiado.',ex:'Exemplo de mesa',q:'Buscar neste capítulo',none:'Nada neste capítulo.',hits:n=>`${n} trecho${n===1?'':'s'}`}
 :{src:'Rulebook',toc:'Chapters',inch:'In this chapter',err:'Could not load the Rulebook.',roll:'Roll 1d6',rolled:n=>`Rolled ${n}.`,link:'Copy the link to this section',copied:'Link copied.',ex:'Table example',q:'Search this chapter',none:'Nothing in this chapter.',hits:n=>`${n} passage${n===1?'':'s'}`};
const IDX={},CH={};
const get=async(k,u)=>{if(!(k in CH))CH[k]=fetch(u).then(r=>{if(!r.ok)throw new Error(r.status);return r.json()});return CH[k]};
const slug=v=>String(v||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,60);
const inl=x=>esc(x).replace(/\*\*\*([^*]+)\*\*\*/g,'<b><i>$1</i></b>').replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>').replace(/(^|[^*])\*([^*\n]+)\*/g,'$1<i>$2</i>').replace(/&amp;#10;/g,'<br>').replace(/\n/g,'<br>');
function box(x){const m=String(x).match(/^\*\*([^*]+)\*\*\s*([\s\S]*)$/);const ti=m?m[1].trim():'',body=m?m[2]:x;
 const parts=body.split(/\s{2,}- /).map(s=>s.replace(/&#10;$/,'').trim()).filter(Boolean);
 const inner=parts.length>1&&/^\s*$/.test(body.split(/\s{2,}- /)[0])?`<ul>${parts.map(p=>`<li>${inl(p)}</li>`).join('')}</ul>`:parts.length>1?`<p>${inl(parts[0])}</p><ul>${parts.slice(1).map(p=>`<li>${inl(p)}</li>`).join('')}</ul>`:`<p>${inl(body)}</p>`;
 const ex=/^(AT THE TABLE|NA MESA)\s*·/.test(ti);
 return ex?`<details class="rbex"><summary><b>${esc(ti)}</b></summary>${inner}</details>`:`<aside class="npbox">${ti?`<p class="rbbt"><b>${esc(ti)}</b></p>`:''}${inner}</aside>`}
function block(b,i,chn){
 if(b.k==='h2'){const id='s-'+slug(b.x);return `<h3 class="nph2" id="${id}">${inl(b.x)} <button type="button" class="lnk rbl" data-rbl="${id}" title="${esc(S().link)}" aria-label="${esc(S().link)}">#</button> <span class="rbch">${esc(chn)}</span></h3>`}
 if(b.k==='h3')return `<h4 id="s-${slug(b.x)}">${inl(b.x)}</h4>`;if(b.k==='h4')return `<h5>${inl(b.x)}</h5>`;
 if(b.k==='p')return `<p>${inl(b.x)}</p>`;if(b.k==='ul')return `<ul>${b.x.map(x=>`<li>${inl(x)}</li>`).join('')}</ul>`;
 if(b.k==='box')return box(b.x);
 if(b.k==='table'){const d6=/^d6$/i.test(String(b.r[0][0]).replace(/\*/g,'').trim());
  return `<div class="tw" tabindex="0" role="region"><table class="t lt"><thead><tr>${b.r[0].map(h=>`<th scope="col">${inl(h.replace(/\*\*/g,''))}</th>`).join('')}</tr></thead><tbody>${b.r.slice(1).map(r=>`<tr>${r.map((c,j)=>j===0?`<th scope="row">${inl(c)}</th>`:`<td>${inl(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>${d6?`<p><button type="button" class="btn ghost sm" data-d6="${i}">${esc(S().roll)}</button> <span class="sm" aria-live="polite" data-d6o="${i}"></span></p>`:''}`}
 return ''}
export async function view(box,arg,c,arg2,book='rb'){const s=S(),lg=PT()?'pt':'en',R=book==='v3'?'vol3':'regras',src=book==='v3'?'Volume III':s.src;
 let idx;try{idx=IDX[book+lg]||(IDX[book+lg]=await get(book+'i'+lg,`data/${book}/${lg}-idx.json`))}catch(e){console.warn(e);box.innerHTML=`<p class="notice bad">${esc(s.err)}</p>`;return}
 const ix=Math.max(0,Math.min(idx.length-1,arg!==undefined&&arg!==''?+arg||0:1));let C;
 try{C=await get(book+lg+ix,`data/${book}/${lg}-${ix}.json`)}catch(e){console.warn(e);box.innerHTML=`<p class="notice bad">${esc(s.err)}</p>`;return}
 const chn=(C.t.match(/^((CHAPTER|CAPÍTULO|APPENDIX|APÊNDICE)\s+[0-9A-Z]+)/i)||[])[1]||C.t;const kick=`${src} · ${chn.replace(/^CHAPTER/i,PT()?'Cap.':'Ch.').replace(/^CAPÍTULO/i,'Cap.')}`;
 box.innerHTML=`<div class="npw"><nav class="nptoc" aria-label="${esc(s.toc)}"><h3>${esc(s.toc)}</h3><ol>${idx.map((x,i)=>`<li><a href="#/compendio/${R}/${i}" ${i===ix?'aria-current="page"':''}>${esc(x.t)}</a></li>`).join('')}</ol></nav>
  <article class="prose npc rbc"><p class="kick">${esc(kick)}</p><h2>${esc(C.t)}</h2>
  ${idx[ix].h.length?`<details class="rbin" open><summary>${esc(s.inch)}</summary><ol>${idx[ix].h.map(h=>`<li><a href="#/compendio/${R}/${ix}/s-${slug(h)}">${esc(h.replace(/\*/g,''))}</a></li>`).join('')}</ol></details>`:''}
  <input type="search" class="rbq" placeholder="${esc(s.q)}" aria-label="${esc(s.q)}"><p class="sm muted rbn" aria-live="polite"></p>
  <div class="rbb">${C.b.map((b,i)=>block(b,i,kick)).join('')}</div>
  <p class="row" style="justify-content:space-between;margin-top:24px">${ix>0?`<a href="#/compendio/${R}/${ix-1}">← ${esc(idx[ix-1].t)}</a>`:'<span></span>'}${ix<idx.length-1?`<a href="#/compendio/${R}/${ix+1}">${esc(idx[ix+1].t)} →</a>`:''}</p></article></div>`;
 if(arg2){const t=box.querySelector('#'+CSS.escape(arg2));if(t){t.scrollIntoView({block:'start'});t.setAttribute('tabindex','-1');t.focus({preventScroll:true})}}
 const q=box.querySelector('.rbq'),nn=box.querySelector('.rbn');let tm;
 q.addEventListener('input',()=>{clearTimeout(tm);tm=setTimeout(()=>{const w=q.value.trim().toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');let n=0;
  box.querySelectorAll('.rbb > *').forEach(el=>{const hit=!w||el.textContent.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').includes(w);el.hidden=!hit&&!/^H[345]$/.test(el.tagName);if(w&&hit&&!/^H[345]$/.test(el.tagName)){n++;if(el.tagName==='DETAILS')el.open=true}});
  nn.textContent=w?(n?s.hits(n):s.none):''},180)});
 if(box.dataset.rbl)return;box.dataset.rbl='1';
 box.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;
  if(b.dataset.rbl){const m=location.hash.match(/^#\/compendio\/(?:regras|vol3)\/(\d+)/);const u=location.href.split('#')[0]+`#/compendio/${R}/${m?m[1]:ix}/${b.dataset.rbl}`;if(await copy(u))toast(S().copied);return}
  if(b.dataset.d6!==undefined){const a=new Uint32Array(1);crypto.getRandomValues(a);const n=1+a[0]%6;const o=box.querySelector(`[data-d6o="${b.dataset.d6}"]`);if(o)o.textContent=S().rolled(n);
   const tb=b.closest('p').previousElementSibling;if(tb)tb.querySelectorAll('tbody tr').forEach((r,i)=>r.classList.toggle('hitr',i===n-1))}})}
