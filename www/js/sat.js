// Item 997: pergunta curta de satisfação, opcional e uma vez só, depois de 5 dias diferentes com sessão de campanha.
// Aparece dentro da lista de campanhas (nunca como janela); a resposta vai anônima (sem conta) para diag, kind 'sat'.
import {esc,L,toast} from './util.js';
const K='bm-sat',D='bm-sat-days';
const get=k=>{try{return localStorage.getItem(k)}catch(e){return null}},set=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}};
export function tick(){if(get(K))return;const d=new Date().toISOString().slice(0,10);let a=[];try{a=JSON.parse(get(D)||'[]')}catch(e){}if(!a.includes(d)){a.push(d);set(D,JSON.stringify(a.slice(-10)))}}
export function mount(el,store){if(get(K)||el.querySelector('#satb'))return;let a=[];try{a=JSON.parse(get(D)||'[]')}catch(e){}if(a.length<5)return;const pt=L==='pt';const hd=el.querySelector('.head');if(!hd)return;
 const d=document.createElement('form');d.id='satb';d.className='panel';d.style.margin='0 0 18px';
 d.innerHTML=`<p style="margin:0 0 6px"><b>${pt?'Como está sendo jogar pelo B&M Online?':'How is playing on B&M Online going?'}</b> <span class="muted sm">${pt?'Opcional, anônimo e só esta vez.':'Optional, anonymous and only this once.'}</span></p>
  <div class="row" role="radiogroup" aria-label="${pt?'Nota de 1 a 5':'Score from 1 to 5'}" style="gap:6px">${[1,2,3,4,5].map(n=>`<label class="btn ghost sm"><input type="radio" name="satn" value="${n}" style="margin-right:4px">${n}</label>`).join('')}</div>
  <label class="sr" for="satc">${pt?'Comentário':'Comment'}</label><input id="satc" maxlength="200" placeholder="${pt?'O que melhoraria? (opcional)':'What would make it better? (optional)'}" style="width:100%;margin-top:8px">
  <div class="row" style="gap:8px;margin-top:8px"><button class="btn sm" type="submit">${pt?'Enviar':'Send'}</button><button class="btn ghost sm" type="button" id="satx">${pt?'Agora não':'Not now'}</button></div>`;
 hd.after(d);d.querySelector('#satx').onclick=()=>{set(K,'no');d.remove()};
 d.onsubmit=async e=>{e.preventDefault();const n=+((d.querySelector('input[name=satn]:checked')||{}).value||0);if(!n){toast(pt?'Escolha uma nota de 1 a 5.':'Pick a score from 1 to 5.');return}
  try{await store.addDiag({k:'sat',n,m:d.querySelector('#satc').value.trim().slice(0,200)})}catch(er){console.warn(er)}set(K,'sent');d.remove();toast(pt?'Obrigado!':'Thank you!')}}
