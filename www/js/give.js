// Entregas do Mestre ao jogador (itens 382, 383, 391, 392, 625, 634, 635, 637, 344): ficam em give[uid] na campanha
// até o jogador aceitar ou recusar na ficha (sheet: giveH/applyGive; build/bridge.js: bmGive). Só o Mestre carrega este módulo.
import {esc,L,t,toast} from './util.js';
import {loadTr} from './tr.js';
const GV=()=>L==='pt'?{h:'Mandar para um jogador',sub:'O jogador aceita ou recusa na própria ficha; o que ele aceitar aparece no registro.',to:'Para quem',all:'Todos os jogadores',k:'O quê',v:'Quanto, ou o texto',w:'Motivo (opcional)',go:'Mandar',ok:'Enviado.',none:'Nenhuma ficha na campanha ainda.',bad:'Escreva o valor ou o texto.',
 K:{xp:'Experiência',dig:'Digestão (Atuação aprovada)',item:'Item no inventário',clue:'Pista no Diário',B:'Dano Contundente',L:'Dano Fatal',A:'Dano Agravado',rung:'Descer um degrau na Escada'}}
 :{h:'Send to a player',sub:'The player accepts or declines on their own sheet; what they accept shows up in the log.',to:'To whom',all:'All players',k:'What',v:'How much, or the text',w:'Reason (optional)',go:'Send',ok:'Sent.',none:'No sheets in the campaign yet.',bad:'Write the value or the text.',
 K:{xp:'Experience',dig:'Digestion (approved Acting)',item:'Item to the inventory',clue:'Clue to the Journal',B:'Bashing damage',L:'Lethal damage',A:'Aggravated damage',rung:'One rung down the Ladder'}};

export function mount(box,{id,store,C,sheets}){if(!box)return null;const $=q=>box.querySelector(q);
 box.innerHTML=`<h3 style="margin-top:14px">${esc(GV().h)}</h3><p class="sm muted" style="margin:0 0 6px">${esc(GV().sub)}</p><div class="row gvf"><select id="gvto" aria-label="${esc(GV().to)}"></select><select id="gvk" aria-label="${esc(GV().k)}">${Object.entries(GV().K).map(([k,v])=>`<option value="${k}">${esc(v)}</option>`).join('')}</select><input type="text" id="gvv" maxlength="300" aria-label="${esc(GV().v)}" placeholder="${esc(GV().v)}"></div><input type="text" id="gvw" maxlength="80" placeholder="${esc(GV().w)}" aria-label="${esc(GV().w)}"><div class="row" style="margin-top:6px"><button class="btn sm" type="button" id="gvgo">${esc(GV().go)}</button></div>`;
 function to(){const x=$('#gvto');if(!x)return;const cur=x.value,seen=new Set();const ow=sheets().filter(h=>h.owner&&!seen.has(h.owner)&&seen.add(h.owner));
  x.innerHTML=ow.length?`<option value="*">${esc(GV().all)}</option>`+ow.map(h=>`<option value="${esc(h.owner)}">${esc(h.name||'')}${h.ownerName?' · '+esc(h.ownerName):''}</option>`).join(''):`<option value="">${esc(GV().none)}</option>`;if(cur&&[...x.options].some(o=>o.value===cur))x.value=cur}
 $('#gvk').onchange=()=>{const k=$('#gvk').value,v=$('#gvv');v.type=['item','clue'].includes(k)?'text':'number';v.hidden=k==='rung';if(v.type==='number'&&!v.value)v.value='1'};$('#gvk').onchange();
 $('#gvgo').onclick=async()=>{const to_=$('#gvto').value,k=$('#gvk').value,v=$('#gvv').value.trim(),w=$('#gvw').value.trim().slice(0,80);if(!to_)return;
  if(k!=='rung'&&!v){toast(GV().bad);return}
  const sh=sheets(),us=to_==='*'?[...new Set(sh.map(h=>h.owner).filter(Boolean))]:[to_];const G=Object.assign({},C().give||{});const at=Date.now();
  us.forEach((u,i)=>{G[u]=[...(G[u]||[]),{id:at.toString(36)+i+Math.random().toString(36).slice(2,6),k,v:k==='rung'?'':(['item','clue'].includes(k)?v.slice(0,300):String(Math.max(0,Math.min(99,Math.floor(+v||0))))),w,at}].slice(-20)});
  try{await store.updateCampaign(id,{give:G});toast(GV().ok);$('#gvv').value=['item','clue'].includes(k)?'':'1';$('#gvw').value=''}catch(x){console.warn(x);toast(t().sheet.err)}};
 to();return {to}}

// Resumo da sessão (itens 632 e 633): rolagens das últimas 12 horas que o Mestre marcou com 🔥, Sucessos Perfeitos, Falhas Catastróficas,
// o que o Mestre mandou e foi aceito, e o resultado das enquetes. O Mestre edita o texto antes de salvar.
export async function recap(rolls,C,gm,prev=''){const since=Date.now()-12*36e5,pt=L==='pt',out=[];let tr=x=>x;if(pt){try{tr=await loadTr()}catch(e){}}
 const R=[...(rolls||[])].filter(r=>(+r.at||0)>=since).reverse();
 R.forEach(r=>{const who=r.char||r.name||'',tx=String(r.text||'');
  if(r.kind==='poll'&&Array.isArray(r.opts)){const v=Object.values(r.rx||{});const n=r.opts.map((_,i)=>v.filter(x=>x===['clap','gasp','dice','skull','fire'][i]).length);const best=n.indexOf(Math.max(...n));if(Math.max(...n)>0)out.push(`• ${tx}: ${r.opts[best]}`);return}
  const star=(r.rx||{})[gm]==='fire';
  if(star||/Perfect Success|Catastrophic Failure|Sucesso Perfeito|Falha Catastrófica/.test(tx)||/^(From the GM|Do Mestre):/.test(tx))out.push(`${star?'★':'•'} ${who}: ${tr(tx)}`)});
 const head=(pt?'Sessão ':'Session ')+(C&&C.sessN?C.sessN:'')+' · '+new Date().toLocaleDateString(pt?'pt-BR':'en-GB');
 const body=out.length?out.join('\n'):(pt?'(Nada marcado no registro. Marque os momentos com 🔥 durante a sessão.)':'(Nothing marked in the log. Mark moments with 🔥 during the session.)');
 return (prev?prev.trim()+'\n\n':'')+head+'\n'+body}
