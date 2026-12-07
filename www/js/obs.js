// Item 690: ordem de iniciativa para o OBS, com fundo transparente. Rota #/obs/<campanha>.
// Mostra só o que os jogadores já veem (nomes, iniciativa, rodada e vez, quando o Mestre publica a ordem); atualiza ao vivo.
// No OBS: Fonte → Navegador, cole o endereço e entre na conta uma vez pelo botão “Interagir”.
import {esc,L} from './util.js';
const CSS=`html.obs,html.obs body{background:transparent!important}html.obs body>*:not(#app),html.obs #fog{display:none!important}html.obs #app{max-width:none;padding:12px}
.obsw{font:600 22px/1.3 var(--bm-font-body,Georgia,serif);color:#fff;text-shadow:0 1px 3px #000,0 0 8px #000;display:inline-block;min-width:14em}
.obsw h1{font-size:16px;margin:0 0 6px;letter-spacing:.04em;opacity:.85}.obsw ol{margin:0;padding:0;list-style:none}.obsw li{padding:3px 10px;border-left:4px solid transparent}
.obsw li.cur{border-left-color:#e2b65b;background:rgba(0,0,0,.45)}.obsw .i{opacity:.8;margin-left:.6em;font-variant-numeric:tabular-nums}.obsw .p{font-size:15px;opacity:.85;margin-top:6px}`;
export async function view(el,[id],c){const pt=L==='pt';id=decodeURIComponent(id||'');const de=document.documentElement;de.classList.add('obs');
 let st=document.getElementById('obscss');if(!st){st=document.createElement('style');st.id='obscss';st.textContent=CSS;document.head.append(st)}
 let un=null;c.addClean(()=>{de.classList.remove('obs');un&&un()});
 const msg=m=>{el.innerHTML=`<div class="obsw"><p>${esc(m)}</p></div>`};
 if(!c.store.user()){msg(pt?'Entre na conta (no OBS, use “Interagir”) para ver a ordem.':'Sign in (in OBS, use “Interact”) to see the order.');return}
 const draw=C=>{if(!C){msg(pt?'Campanha não encontrada.':'Campaign not found.');return}const o=C.ord;
  if(!o||!Array.isArray(o.l)||!o.l.length){el.innerHTML=`<div class="obsw"><h1>${esc(C.name||'')}</h1><p class="p">${esc(pt?'O Mestre ainda não mostrou a ordem de iniciativa.':'The GM hasn’t shown the initiative order yet.')}</p></div>`;return}
  el.innerHTML=`<div class="obsw" aria-live="polite"><h1>${esc(pt?'Rodada':'Round')} ${esc(String(o.r||1))}</h1><ol>${o.l.map((x,i)=>`<li class="${i===o.t?'cur':''}">${esc(x.n)}${x.i==null?'':`<span class="i">${esc(String(x.i))}</span>`}</li>`).join('')}</ol>${o.p?`<p class="p">${esc(pt?'Pausado':'Paused')}</p>`:''}</div>`};
 try{un=c.store.watchCampaign(id,draw,()=>msg(pt?'Sem acesso a esta campanha.':'No access to this campaign.'))}catch(e){msg(pt?'Sem acesso a esta campanha.':'No access to this campaign.')}}
