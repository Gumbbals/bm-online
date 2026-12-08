// Item 205: imprimir as fichas de vários personagens da campanha de uma vez, para o Mestre. Rota #/imprimir/<id>,<id>,…
// Cada ficha abre na aba Imprimir, com a altura inteira; o botão chama a impressão do navegador, uma ficha por página.
import {$,esc,L,t,mountSheet,SITE} from './util.js';
export async function view(el,[ids],c){const pt=L==='pt',L2=String(ids||'').split(',').filter(Boolean).map(decodeURIComponent).slice(0,12);
 el.innerHTML=`<div class="head noprint"><div><div class="kick">${esc(pt?'Fichas da campanha':'Campaign sheets')}</div><h1>${esc(pt?'Imprimir várias fichas':'Print several sheets')}</h1><p class="sub">${esc(pt?`${L2.length} ficha(s), uma por página. Espere todas aparecerem antes de imprimir.`:`${L2.length} sheet(s), one per page. Wait for all of them to appear before printing.`)}</p></div><button type="button" class="btn" id="prgo" disabled>${esc(pt?'Imprimir':'Print')}</button></div><div class="prl">${L2.map((_,i)=>`<section class="prs" id="pr${i}"><p class="empty"><span class="spin"></span></p></section>`).join('')}</div>`;
 const hs=[];c.addClean(()=>hs.forEach(h=>h&&h.destroy&&h.destroy()));let n=0;const done=()=>{if(++n>=L2.length){const b=$('#prgo',el);if(b)b.disabled=false}};
 $('#prgo',el).onclick=()=>window.print();
 for(let i=0;i<L2.length;i++){const box=$('#pr'+i,el);let o=null;try{o=await c.store.getSheet(L2[i])}catch(e){console.warn(e)}
  if(!o){box.innerHTML=`<p class="notice bad noprint">${esc(t().sheet.notFound)}</p>`;done();continue}
  box.innerHTML='<div class="prf"></div>';hs.push(mountSheet($('.prf',box),{data:o.data||{},tab:'print',autoH:true,onReady:done}));qr(box,o)}}
// Item 201: QR pequeno no canto de cada ficha impressa, apontando para a ficha online (o dono e o Mestre abrem com a conta;
// com link público, qualquer pessoa)
async function qr(box,o){try{const {default:Q}=await import('../vendor/qr.js');const u=SITE+'/#/ficha/'+encodeURIComponent(o.id);const q=Q(0,'M');q.addData(u);q.make();
 const d=document.createElement('div');d.className='prqr';d.innerHTML=q.createSvgTag({cellSize:2,margin:0,scalable:true})+`<span>${esc(L==='pt'?'Ficha online':'Online sheet')}</span>`;d.title=u;box.prepend(d)}catch(e){console.warn(e)}}
