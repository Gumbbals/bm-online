// Item 215: duas fichas lado a lado, para o Mestre comparar. Só leitura: nada mexido aqui é salvo.
// Rota #/lado/<ficha1>/<ficha2>; abre pelas caixas “Comparar” nos cartões das fichas da campanha.
import {$,esc,L,t,mountSheet,pathName} from './util.js';
export async function view(el,[a,b],c){const pt=L==='pt';const ids=[a,b].filter(Boolean).map(decodeURIComponent);
 el.innerHTML=`<div class="head"><div><div class="kick">${esc(pt?'Comparar fichas':'Compare sheets')}</div><h1>${esc(pt?'Lado a lado':'Side by side')}</h1><p class="sub">${esc(pt?'Só leitura: o que você mexer aqui não é salvo.':'Read only: anything you change here is not saved.')}</p></div></div><div class="sbs">${ids.map((_,i)=>`<section class="sbsc" id="sb${i}"><p class="empty"><span class="spin"></span></p></section>`).join('')}</div>`;
 const hs=[];c.addClean(()=>hs.forEach(h=>h&&h.destroy&&h.destroy()));
 for(let i=0;i<ids.length;i++){const box=$('#sb'+i,el);let o=null;try{o=await c.store.getSheet(ids[i])}catch(e){console.warn(e)}
  if(!o){box.innerHTML=`<p class="notice bad">${esc(t().sheet.notFound)}</p>`;continue}
  box.innerHTML=`<h2 class="sbh">${esc(o.name||'—')} <span class="muted sm">· ${esc(pathName(o.path||(o.data&&o.data.path)||'Fool'))}</span></h2><div class="sbf"></div>`;
  hs.push(mountSheet($('.sbf',box),{data:o.data||{},tab:'play'}))}}
