// Mudança de endereço: bm-online-cbd97.web.app -> beyonders-mysteries.web.app.
// O endereço antigo continua servindo o site. Ele mostra um aviso discreto e, com um clique,
// copia o que só existe neste navegador (fichas locais, progresso, preferências) para o endereço novo.
// Nada sai do navegador da pessoa: a cópia vai de uma aba para a outra por postMessage, com a origem conferida.
import {esc,L,toast,SITE,OLD_SITES} from './util.js';

const T=()=>L==='pt'?{
  bar:'O B&M Online mudou para',go:'Ir para o endereço novo',take:'Levar meus dados e ir',later:'Agora não',
  wait:'Copiando seus dados para o endereço novo…',done:n=>`Pronto: ${n} ${n===1?'item copiado':'itens copiados'}. Use o endereço novo a partir de agora.`,
  blocked:'O navegador bloqueou a nova aba. Permita pop-ups para este site e tente de novo.',got:n=>`${n} ${n===1?'item trazido':'itens trazidos'} do endereço antigo.`,
  why:'Fichas salvas só neste aparelho ficam presas a cada endereço. Este botão copia tudo para o endereço novo sem apagar nada daqui.'
}:{
  bar:'B&M Online has moved to',go:'Go to the new address',take:'Bring my data and go',later:'Not now',
  wait:'Copying your data to the new address…',done:n=>`Done: ${n} ${n===1?'item':'items'} copied. Use the new address from now on.`,
  blocked:'The browser blocked the new tab. Allow pop-ups for this site and try again.',got:n=>`${n} ${n===1?'item':'items'} brought over from the old address.`,
  why:'Sheets saved only on this device are tied to each address. This button copies everything to the new address without deleting anything here.'
};

const keys=()=>{const out={};try{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k&&k.startsWith('bm-'))out[k]=localStorage.getItem(k)}}catch(e){}return out};
const hasLocal=()=>{try{const s=JSON.parse(localStorage.getItem('bm-site-sheets')||'{}');if(Object.keys(s).length)return true;return !!localStorage.getItem('bm-prof')}catch(e){return false}};

function oldSide(){
  try{if(sessionStorage.getItem('bm-move-later'))return}catch(e){}
  const s=T(),host=SITE.replace('https://','');
  const b=document.createElement('div');b.className='movebar';b.setAttribute('role','region');b.setAttribute('aria-label',s.bar+' '+host);
  const local=hasLocal();
  b.innerHTML=`<p><span>${esc(s.bar)}</span> <a href="${SITE}/" class="mvhost">${esc(host)}</a></p>
   <div class="mvact">${local?`<button class="btn sm" type="button" data-take title="${esc(s.why)}">${esc(s.take)}</button>`:`<a class="btn sm" href="${SITE}/${location.hash}">${esc(s.go)}</a>`}
   <button class="btn ghost sm" type="button" data-later>${esc(s.later)}</button></div>`;
  document.body.appendChild(b);document.body.classList.add('has-movebar');
  const close=()=>{b.remove();document.body.classList.remove('has-movebar')};
  b.addEventListener('click',e=>{
    if(e.target.closest('[data-later]')){try{sessionStorage.setItem('bm-move-later','1')}catch(x){}close();return}
    if(!e.target.closest('[data-take]'))return;
    const w=window.open(SITE+'/'+(location.hash||'#/'),'_blank');
    if(!w){toast(s.blocked);return}
    toast(s.wait);
    const data=keys();let sent=false;
    const on=ev=>{if(ev.origin!==SITE||ev.source!==w)return;const m=ev.data||{};
      if(m.t==='bm-move-ready'&&!sent){sent=true;w.postMessage({t:'bm-move',d:data},SITE)}
      else if(m.t==='bm-move-done'){removeEventListener('message',on);b.querySelector('p').textContent=s.done(m.n|0);b.querySelector('.mvact').innerHTML=`<a class="btn sm" href="${SITE}/">${esc(s.go)}</a>`}};
    addEventListener('message',on);
    setTimeout(()=>removeEventListener('message',on),120000);
  });
}

// Lado novo: aceita a cópia só de uma aba aberta pelo endereço antigo. Nunca sobrescreve o que já existe aqui.
function newSide(){
  if(!window.opener)return;
  const on=async ev=>{if(!OLD_SITES.includes(ev.origin))return;const m=ev.data||{};if(m.t!=='bm-move'||!m.d||typeof m.d!=='object')return;
    removeEventListener('message',on);let n=0;
    try{for(const [k,v] of Object.entries(m.d)){if(!k.startsWith('bm-')||typeof v!=='string'||v.length>4e6)continue;
      const cur=localStorage.getItem(k);
      if(k==='bm-site-sheets'){let a={},b={};try{a=JSON.parse(cur||'{}')}catch(e){}try{b=JSON.parse(v)}catch(e){continue}
        let add=0;for(const [id,sh] of Object.entries(b)){if(!a[id]){a[id]=sh;add++}}if(add){localStorage.setItem(k,JSON.stringify(a));n+=add}}
      else if(k==='bm-prof'){try{const eng=await import('./eng.js');eng.adopt(JSON.parse(v));n++}catch(e){}}
      else if(cur===null){localStorage.setItem(k,v);n++}}}catch(e){}
    try{ev.source.postMessage({t:'bm-move-done',n},ev.origin)}catch(e){}
    if(n){toast(T().got(n));setTimeout(()=>location.reload(),1600)}};
  addEventListener('message',on);
  OLD_SITES.forEach(o=>{try{window.opener.postMessage({t:'bm-move-ready'},o)}catch(e){}});
  setTimeout(()=>removeEventListener('message',on),60000);
}

export function init(){
  if(OLD_SITES.includes(location.origin))oldSide();
  else if(location.origin===SITE)newSide();
}
