// Itens 572 e 573: notas pessoais e destaques em qualquer página do compêndio, das regras e dos guias. Com conta, ficam em
// users/{uid}/meta/notes e acompanham a pessoa em qualquer aparelho; sem conta, ficam neste navegador. #/notas lista tudo.
import {$,esc,L,toast} from './util.js';
const X=()=>L==='pt'?{h:'Minhas notas desta página',ph:'Escreva o que quiser lembrar daqui. Só você vê.',sv:'Notas guardadas.',hl:'Destacar',hls:'Destaques',rm:'Tirar',all:'Ver todas as minhas notas',ph2:'Minhas notas e destaques',sub:'O que você anotou e destacou no compêndio, nas regras e nos guias.',none:'Nada ainda. Em qualquer página do compêndio, selecione um trecho para destacar ou escreva no fim da página.',loc:'Sem conta, as notas ficam só neste navegador.'}
 :{h:'My notes on this page',ph:'Write anything you want to remember from here. Only you see it.',sv:'Notes saved.',hl:'Highlight',hls:'Highlights',rm:'Remove',all:'See all my notes',ph2:'My notes and highlights',sub:'What you noted and highlighted in the compendium, rules and guides.',none:'Nothing yet. On any compendium page, select a passage to highlight or write at the end of the page.',loc:'Without an account, notes stay in this browser only.'};
const LK='bm-notes';let D=null,ST=null;
// quando a conta chega depois (o site carrega o Firebase só quando precisa), junta o que está no navegador com o da conta
let hooked=false;function hook(store){if(hooked||!store||!store.onUser)return;hooked=true;store.onUser(async u=>{if(!u||!store.cloud()||!D||D._c)return;D._c=1;let o=null;try{o=await store.getMetaDoc('notes')}catch(e){}
 if(o&&o.p){for(const [k,v] of Object.entries(o.p)){const m=D.p[k];if(!m){D.p[k]=v;continue}m.h=[...new Set([...(v.h||[]),...(m.h||[])])];if(!m.n)m.n=v.n}}save()})}
async function load(store){ST=store;hook(store);if(D)return D;let o=null;if(store&&store.user()&&store.cloud()){try{o=await store.getMetaDoc('notes')}catch(e){}if(o)o._c=1}
 if(!o){try{o=JSON.parse(localStorage.getItem(LK)||'null')}catch(e){}}D=(o&&o.p&&typeof o.p==='object')?o:{p:{}};return D}
let tm=null;function save(){try{localStorage.setItem(LK,JSON.stringify(D))}catch(e){}clearTimeout(tm);tm=setTimeout(()=>{if(ST&&ST.user()&&ST.cloud())ST.setMetaDoc('notes',D).catch(e=>console.warn(e))},700)}
function mark(root,txt){if(!txt||txt.length<3)return false;const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:n=>n.parentElement.closest('.mynotes,script,style,mark.hl,input,textarea')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT});
 let n;while((n=w.nextNode())){const i=n.nodeValue.indexOf(txt);if(i<0)continue;const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+txt.length);const m=document.createElement('mark');m.className='hl';try{r.surroundContents(m);return true}catch(e){return false}}return false}
export async function attach(view,key,c){if(!view||$('.mynotes',view))return;const x=X();await load(c&&c.store);const pg=D.p[key]||{};const h1=$('h1',view);
 (pg.h||[]).forEach(t=>mark(view,t));
 const box=document.createElement('details');box.className='mynotes panel';box.style.marginTop='24px';if(pg.n||(pg.h||[]).length)box.open=true;
 const draw=()=>{const p=D.p[key]||{};box.innerHTML=`<summary><b>${esc(x.h)}</b></summary><label class="sr" for="mynt">${esc(x.h)}</label><textarea id="mynt" rows="3" maxlength="4000" placeholder="${esc(x.ph)}" style="width:100%;margin-top:8px">${esc(p.n||'')}</textarea>
  ${(p.h||[]).length?`<p class="sm" style="margin:8px 0 4px"><b>${esc(x.hls)}</b></p><ul class="sm" style="margin:0;padding-left:1.2em">${p.h.map((t,i)=>`<li>“${esc(t)}” <button type="button" class="link sm" data-hrm="${i}">${esc(x.rm)}</button></li>`).join('')}</ul>`:''}
  <p class="muted sm" style="margin:8px 0 0">${c&&c.store&&c.store.user()?'':esc(x.loc)+' '}<a href="#/notas">${esc(x.all)}</a></p>`;
  $('#mynt',box).oninput=e=>{const p2=D.p[key]=D.p[key]||{};p2.n=e.target.value.slice(0,4000);p2.t=h1?h1.textContent.trim().slice(0,120):key;p2.at=Date.now();if(!p2.n&&!(p2.h||[]).length)delete D.p[key];save()}};
 draw();view.append(box);
 box.addEventListener('click',e=>{const b=e.target.closest('[data-hrm]');if(!b)return;const p=D.p[key];if(!p)return;const t=p.h.splice(+b.dataset.hrm,1)[0];view.querySelectorAll('mark.hl').forEach(m=>{if(m.textContent===t)m.replaceWith(...m.childNodes)});if(!p.n&&!p.h.length)delete D.p[key];save();draw()});
 // botão “Destacar” aparece junto do trecho selecionado, só enquanto há seleção dentro da página
 const fb=document.createElement('button');fb.type='button';fb.className='btn sm hlbtn';fb.textContent=x.hl;fb.hidden=true;fb.style.cssText='position:absolute;z-index:30';document.body.append(fb);
 const onSel=()=>{const s=getSelection();const t=s&&String(s).trim();if(!t||t.length<3||t.length>300||!s.rangeCount||!view.contains(s.anchorNode)||box.contains(s.anchorNode)){fb.hidden=true;return}const r=s.getRangeAt(0).getBoundingClientRect();fb.style.left=(scrollX+r.left)+'px';fb.style.top=(scrollY+r.bottom+6)+'px';fb.hidden=false};
 document.addEventListener('selectionchange',onSel);
 fb.onmousedown=e=>e.preventDefault();fb.onclick=()=>{const t=String(getSelection()).trim().replace(/\s+/g,' ');if(!t)return;const p=D.p[key]=D.p[key]||{};p.h=(p.h||[]).concat(t).slice(-50);p.t=h1?h1.textContent.trim().slice(0,120):key;p.at=Date.now();mark(view,t);getSelection().removeAllRanges();fb.hidden=true;save();draw();box.open=true};
 if(c&&c.addClean)c.addClean(()=>{document.removeEventListener('selectionchange',onSel);fb.remove()})}
export async function page(el,c){const x=X();await load(c&&c.store);const E=Object.entries(D.p).sort((a,b)=>(b[1].at||0)-(a[1].at||0));
 el.innerHTML=`<div class="head"><div><h1>${esc(x.ph2)}</h1><p class="sub">${esc(x.sub)}</p></div></div>${E.length?E.map(([k,p])=>`<section class="panel" style="margin-bottom:12px"><h2 class="h3"><a href="#/${esc(k)}">${esc(p.t||k)}</a></h2>${p.n?`<p style="white-space:pre-wrap">${esc(p.n)}</p>`:''}${(p.h||[]).length?`<ul class="sm">${p.h.map(t=>`<li><mark class="hl">${esc(t)}</mark></li>`).join('')}</ul>`:''}</section>`).join(''):`<p class="empty">${esc(x.none)}</p>`}`}
