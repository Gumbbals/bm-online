// Entregas do Mestre ao jogador (itens 382, 383, 391, 392, 625, 634, 635, 637, 344): ficam em give[uid] na campanha
// até o jogador aceitar ou recusar na ficha (sheet: giveH/applyGive; build/bridge.js: bmGive). Só o Mestre carrega este módulo.
import {esc,L,t,toast,fmtDate} from './util.js';
import {loadTr} from './tr.js';
const GV=()=>L==='pt'?{h:'Mandar para um jogador',sub:'O jogador aceita ou recusa na própria ficha; o que ele aceitar aparece no registro.',to:'Para quem',all:'Todos os jogadores',k:'O quê',v:'Quanto, ou o texto',w:'Motivo (opcional)',go:'Mandar',ok:'Enviado.',none:'Nenhuma ficha na campanha ainda.',bad:'Escreva o valor ou o texto.',
 K:{xp:'Experiência',dig:'Digestão (Atuação aprovada)',item:'Item no inventário',clue:'Pista no Diário',B:'Dano Contundente',L:'Dano Fatal',A:'Dano Agravado',rung:'Descer um degrau na Escada'}}
 :{h:'Send to a player',sub:'The player accepts or declines on their own sheet; what they accept shows up in the log.',to:'To whom',all:'All players',k:'What',v:'How much, or the text',w:'Reason (optional)',go:'Send',ok:'Sent.',none:'No sheets in the campaign yet.',bad:'Write the value or the text.',
 K:{xp:'Experience',dig:'Digestion (approved Acting)',item:'Item to the inventory',clue:'Clue to the Journal',B:'Bashing damage',L:'Lethal damage',A:'Aggravated damage',rung:'One rung down the Ladder'}};

// Respostas ao pedido de rolagem (item 432): a última rolagem de cada jogador depois do pedido, com o atributo (e a habilidade) pedidos
function rq(bx,C,rolls){const r0=C&&C.req;if(!r0||!r0.a){bx.innerHTML='';return}
 const want=[r0.a,r0.ab].filter(Boolean),seen=new Set(),L2=[];
 (rolls||[]).forEach(r=>{if(seen.has(r.uid)||(r0.to&&r.uid!==r0.to)||r.kind||(+r.at||0)<(+r0.at||0)-5e3)return;const tx=String(r.text||'');if(!want.every(w=>tx.includes(w)))return;seen.add(r.uid);L2.push(r)});
 bx.innerHTML=L2.length?`<p class="sm muted" style="margin:8px 0 4px">${esc(L==='pt'?'Respostas':'Answers')} (${L2.length})</p><div class="rqgrid">${L2.map(r=>`<div class="pc" style="--pc:var(--gold)"><b>${esc(r.char||r.name||'')}</b><span class="trw sm">${esc(r.text)}</span></div>`).join('')}</div>`:`<p class="sm muted" style="margin-top:8px">${esc(L==='pt'?'Ninguém rolou ainda.':'Nobody has rolled yet.')}</p>`;
 if(L==='pt')loadTr().then(tr=>bx.querySelectorAll('.trw').forEach(x=>{x.textContent=tr(x.textContent)})).catch(()=>{})}

export function mount(box,{id,store,C,sheets}){if(!box)return null;const $=q=>box.querySelector(q);
 box.innerHTML=`<h3 style="margin-top:14px">${esc(GV().h)}</h3><p class="sm muted" style="margin:0 0 6px">${esc(GV().sub)}</p><div class="row gvf"><select id="gvto" aria-label="${esc(GV().to)}"></select><select id="gvk" aria-label="${esc(GV().k)}">${Object.entries(GV().K).map(([k,v])=>`<option value="${k}">${esc(v)}</option>`).join('')}</select><input type="text" id="gvv" maxlength="300" aria-label="${esc(GV().v)}" placeholder="${esc(GV().v)}"></div><input type="text" id="gvw" maxlength="80" placeholder="${esc(GV().w)}" aria-label="${esc(GV().w)}"><div class="row" style="margin-top:6px"><button class="btn sm" type="button" id="gvgo">${esc(GV().go)}</button></div>`;
 // Item 707: fila de avanços. Fichas com a poção digerida (100) aparecem aqui; “Aprovar” manda ao jogador, pelo mesmo canal das
 // entregas, o aviso de que pode beber a próxima poção, e a ficha sai da fila até mudar de Sequência.
 box.insertAdjacentHTML('beforeend','<div id="advq"></div>');
 function advq(){const q=$('#advq');if(!q)return;const pt=L==='pt',ok=C().advOk||{},L2=sheets().filter(h=>h.owner&&h.data&&(+h.data.dig||0)>=100&&h.seq!==null&&h.seq!==undefined&&+h.seq>0&&ok[h.id]!==+h.seq);
  q.innerHTML=`<h4 style="margin:14px 0 6px">${pt?'Avanços pendentes':'Pending advancements'}</h4>${L2.length?`<ul class="ivr">${L2.map(h=>`<li><span>${esc(h.name||'—')} <small class="muted">· ${pt?'pronto para a Sequência':'ready for Sequence'} ${+h.seq-1}</small></span><button type="button" class="btn sm" data-adv="${esc(h.id)}">${pt?'Aprovar':'Approve'}</button></li>`).join('')}</ul>`:`<p class="sm muted">${pt?'Ninguém com a poção digerida agora.':'Nobody has a digested potion right now.'}</p>`}`}
 box.addEventListener('click',async e=>{const b=e.target.closest('[data-adv]');if(!b)return;const h=sheets().find(x=>x.id===b.dataset.adv);if(!h)return;b.disabled=true;const pt=L==='pt',n=+h.seq-1,at=Date.now();
  const G=Object.assign({},C().give||{});G[h.owner]=[...(G[h.owner]||[]),{id:'adv'+at.toString(36),k:'clue',v:pt?`Avanço aprovado pelo Mestre: ${h.name||''} pode beber a poção da Sequência ${n}.`:`Advancement approved by the GM: ${h.name||''} may drink the Sequence ${n} potion.`,w:'',at}].slice(-20);
  try{await store.updateCampaign(id,{give:G,['advOk.'+h.id]:+h.seq});toast(pt?'Avanço aprovado e avisado ao jogador.':'Advancement approved and sent to the player.')}catch(x){console.warn(x);toast(t().sheet.err);b.disabled=false}});
 function to(){advq();const x=$('#gvto');if(!x)return;const cur=x.value,seen=new Set();const ow=sheets().filter(h=>h.owner&&!seen.has(h.owner)&&seen.add(h.owner));
  x.innerHTML=ow.length?`<option value="*">${esc(GV().all)}</option>`+ow.map(h=>`<option value="${esc(h.owner)}">${esc(h.name||'')}${h.ownerName?' · '+esc(h.ownerName):''}</option>`).join(''):`<option value="">${esc(GV().none)}</option>`;if(cur&&[...x.options].some(o=>o.value===cur))x.value=cur}
 $('#gvk').onchange=()=>{const k=$('#gvk').value,v=$('#gvv');v.type=['item','clue'].includes(k)?'text':'number';v.hidden=k==='rung';if(v.type==='number'&&!v.value)v.value='1'};$('#gvk').onchange();
 $('#gvgo').onclick=async()=>{const to_=$('#gvto').value,k=$('#gvk').value,v=$('#gvv').value.trim(),w=$('#gvw').value.trim().slice(0,80);if(!to_)return;
  if(k!=='rung'&&!v){toast(GV().bad);return}
  const sh=sheets(),us=to_==='*'?[...new Set(sh.map(h=>h.owner).filter(Boolean))]:[to_];const G=Object.assign({},C().give||{});const at=Date.now();
  us.forEach((u,i)=>{G[u]=[...(G[u]||[]),{id:at.toString(36)+i+Math.random().toString(36).slice(2,6),k,v:k==='rung'?'':(['item','clue'].includes(k)?v.slice(0,300):String(Math.max(0,Math.min(99,Math.floor(+v||0))))),w,at}].slice(-20)});
  try{await store.updateCampaign(id,{give:G,...(k==='item'?{rev:[...new Set([...(C().rev||[]),v.slice(0,120)])].slice(-100)}:{})});toast(GV().ok);$('#gvv').value=['item','clue'].includes(k)?'':'1';$('#gvw').value=''}catch(x){console.warn(x);toast(t().sheet.err)}};
 to();return {to:()=>{to();advq()},rq}}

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

// ---------- Rolagens secretas, Cartão X e perguntas ao Mestre (itens 390, 431, 453, 622, 692, 703, 704) ----------
// Usam as subcoleções secret, xcard e asks da campanha; se as regras do Firestore ainda não tiverem sido atualizadas, avisa em vez de falhar calado.
const SX=()=>L==='pt'?{sec:'Rolagens secretas',secN:'Nenhuma rolagem secreta.',x:'Cartão X',xN:'Ninguém tocou no Cartão X.',xMsg:'Alguém da mesa tocou no Cartão X. Pare, mude de rumo ou pule a cena, sem perguntar quem.',xOk:'Visto',
 ask:'Perguntas e ações de interlúdio',askN:'Nenhuma pergunta.',reply:'Responder',ok:'Aprovar',no:'Recusar',rules:'Isto precisa das regras novas do Firestore. O dono do site cola o arquivo firestore.rules no console do Firebase.',
 pX:'Tocar no Cartão X',pXh:'Avisa o Mestre sem dizer quem foi.',pXok:'O Mestre foi avisado, sem o seu nome.',pXn:'O que incomodou (opcional, também anônimo)',
 pA:'Falar com o Mestre',pAq:'Pergunta',pAi:'Ação de interlúdio (comprar, pesquisar, treinar)',pAt:'Escreva aqui',pAs:'Enviar',pAok:'Enviado ao Mestre.',mine:'Suas mensagens',wait:'Esperando o Mestre',okd:'Aprovado',nod:'Recusado',ans:'Resposta'}
 :{sec:'Secret rolls',secN:'No secret rolls.',x:'X-card',xN:'Nobody has tapped the X-card.',xMsg:'Someone at the table tapped the X-card. Stop, change course or skip the scene, without asking who.',xOk:'Seen',
 ask:'Questions and interlude actions',askN:'No questions.',reply:'Reply',ok:'Approve',no:'Decline',rules:'This needs the new Firestore rules. The site owner pastes the firestore.rules file in the Firebase console.',
 pX:'Tap the X-card',pXh:'Tells the GM without saying who.',pXok:'The GM was told, without your name.',pXn:'What bothered you (optional, also anonymous)',
 pA:'Talk to the GM',pAq:'Question',pAi:'Interlude action (buy, research, train)',pAt:'Write here',pAs:'Send',pAok:'Sent to the GM.',mine:'Your messages',wait:'Waiting for the GM',okd:'Approved',nod:'Declined',ans:'Reply'};
const denied=e=>/permission|insufficient/i.test(String(e&&(e.code||e.message)||''));
export function gmExtras(box,{id,store,addClean}){if(!box)return;const s=SX();import('./clog.js').then(m=>m.mount(box,{id,store,addClean})).catch(()=>{});import('./xcamp.js').then(m=>m.exportBtn(box,{id,store})).catch(()=>{});
 box.innerHTML=`<h3 style="margin-top:14px">${esc(s.x)}</h3><div id="gxx" aria-live="assertive"></div><h3 style="margin-top:14px">${esc(s.sec)}</h3><div id="gxs" class="sm"></div><h3 style="margin-top:14px">${esc(s.ask)}</h3><div id="gxa"></div>`;
 const $=q=>box.querySelector(q),err=k=>e=>{if(denied(e))$(k).innerHTML=`<p class="sm muted">${esc(s.rules)}</p>`};
 addClean(store.watchX(id,L2=>{$('#gxx').innerHTML=L2.length?L2.map(x=>`<div class="notice bad" style="margin:6px 0"><b>${esc(s.xMsg)}</b>${x.note?`<p style="margin:4px 0 0">${esc(x.note)}</p>`:''}<div class="row" style="margin-top:6px"><span class="sm muted">${esc(fmtDate(x.at))}</span><button type="button" class="btn ghost sm" data-gxd="${esc(x.id)}">${esc(s.xOk)}</button></div></div>`).join(''):`<p class="sm muted">${esc(s.xN)}</p>`},err('#gxx')));
 addClean(store.watchSecret(id,true,L2=>{L2=L2.filter(r=>!r.kind);$('#gxs').innerHTML=L2.length?L2.map(r=>`<div class="pc">🔒 <b>${esc(r.char||r.name||'')}</b> · <span class="trw">${esc(r.text)}</span> <span class="muted">${esc(fmtDate(r.at))}</span></div>`).join(''):`<p class="muted">${esc(s.secN)}</p>`;if(L==='pt')loadTr().then(tr=>$('#gxs').querySelectorAll('.trw').forEach(x=>{x.textContent=tr(x.textContent)})).catch(()=>{})},err('#gxs')));
 addClean(store.watchAsks(id,true,L2=>{$('#gxa').innerHTML=L2.length?L2.map(a=>`<div class="panel" style="padding:10px;margin:6px 0"><div class="sm muted">${esc(fmtDate(a.at))} · ${esc(a.char||a.name||'')} · ${esc(a.kind==='i'?s.pAi:s.pAq)}</div><p style="margin:4px 0">${esc(a.text)}</p>
  ${a.st?`<p class="sm"><b>${esc(a.st==='no'?s.nod:s.okd)}</b>${a.reply?': '+esc(a.reply):''}</p>`:`<textarea data-gxr="${esc(a.id)}" rows="2" maxlength="1000" aria-label="${esc(s.reply)}" placeholder="${esc(s.reply)}"></textarea><div class="row" style="margin-top:6px"><button type="button" class="btn sm" data-gxok="${esc(a.id)}">${esc(a.kind==='i'?s.ok:s.reply)}</button>${a.kind==='i'?`<button type="button" class="btn ghost sm" data-gxno="${esc(a.id)}">${esc(s.no)}</button>`:''}</div>`}</div>`).join(''):`<p class="sm muted">${esc(s.askN)}</p>`},err('#gxa')));
 box.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;
  try{if(b.dataset.gxd)await store.delSub(id,'xcard',b.dataset.gxd);
   else if(b.dataset.gxok||b.dataset.gxno){const k=b.dataset.gxok||b.dataset.gxno,t2=box.querySelector(`[data-gxr="${k}"]`);await store.replyAsk(id,k,t2?t2.value.trim():'',b.dataset.gxno?'no':'ok')}}catch(x){console.warn(x);toast(denied(x)?s.rules:t().sheet.err)}})}
export function player(box,{id,store,char}){if(!box)return null;const s=SX();
 box.innerHTML=`<details class="pbx"><summary>${esc(s.pA)}</summary><div class="row gvf" style="margin-top:8px"><select id="pak" aria-label="${esc(s.pAq)}"><option value="q">${esc(s.pAq)}</option><option value="i">${esc(s.pAi)}</option></select></div><textarea id="pat" rows="2" maxlength="1000" placeholder="${esc(s.pAt)}" aria-label="${esc(s.pAt)}"></textarea><button type="button" class="btn sm" id="pas" style="margin-top:6px">${esc(s.pAs)}</button><div id="pam" class="sm" style="margin-top:8px"></div></details>
  <details class="pbx"><summary>${esc(s.pX)}</summary><p class="sm muted">${esc(s.pXh)}</p><input type="text" id="pxn" maxlength="200" placeholder="${esc(s.pXn)}" aria-label="${esc(s.pXn)}"><button type="button" class="btn bad sm" id="pxs" style="margin-top:6px">${esc(s.pX)}</button></details>`;
 const $=q=>box.querySelector(q);
 $('#pas').onclick=async()=>{const tx=$('#pat').value.trim();if(!tx)return;try{await store.addAsk(id,tx,$('#pak').value,char());$('#pat').value='';toast(s.pAok)}catch(x){console.warn(x);toast(denied(x)?s.rules:t().sheet.err)}};
 $('#pxs').onclick=async()=>{try{await store.sendX(id,$('#pxn').value.trim());$('#pxn').value='';toast(s.pXok)}catch(x){console.warn(x);toast(denied(x)?s.rules:t().sheet.err)}};
 return store.watchAsks(id,false,L2=>{$('#pam').innerHTML=L2.length?`<b>${esc(s.mine)}</b>`+L2.map(a=>`<div style="margin:6px 0"><span class="muted">${esc(fmtDate(a.at))}</span> ${esc(a.text)}<br><i>${a.st?esc(a.st==='no'?s.nod:s.okd)+(a.reply?': '+esc(a.reply):''):esc(s.wait)}</i></div>`).join(''):''},e=>{if(denied(e))$('#pam').innerHTML=`<p class="muted">${esc(s.rules)}</p>`})}

// Item 607: copia a campanha como modelo, sem jogadores, sessões, rolagens nem estado de cena: só a preparação do Mestre
// (descrição, wiki, Linhas e Véus, regras da casa, link do Discord, música e os documentos do Mestre).
export async function copyCamp(C,id,store,btn){const pt=L==='pt';if(!C)return;btn.disabled=true;
 try{const nid=await store.createCampaign(((C.name||'')+(pt?' (modelo)':' (template)')).slice(0,80),C.desc||'');
  const P={};['wiki','lines','veils','house','link','music'].forEach(k=>{if(C[k]!==undefined)P[k]=C[k]});if(Object.keys(P).length)await store.updateCampaign(nid,P);
  for(const d of ['notes','threats','plan']){try{const v=await store.getGm(id,d);if(v)await store.setGm(nid,d,v)}catch(e){}}
  toast(pt?'Modelo criado, sem jogadores.':'Template created, without players.');location.hash='#/campanha/'+nid}
 catch(e){console.error(e);toast(pt?'Não deu para copiar.':'Could not copy.');btn.disabled=false}}
// Item 167: dar um item da própria ficha a outro personagem da campanha. A entrega fica na própria entrada do jogador em members (tx,
// últimas 10), que as regras deixam cada um mexer; quem recebe aceita ou recusa na ficha, como as entregas do Mestre, e os dois lados ficam no registro.
export async function giveItem(it,camp,store,sh){const C=window._bmC,me=store.user();if(!C||!me||!camp||!it)return;const pt=L==='pt';
 const ms=Object.entries(C.members||{}).filter(([k])=>k!==me.uid).map(([k,v])=>[k,(v&&v.name)||'—']);
 const d=document.createElement('dialog');d.className='gvdlg';d.setAttribute('aria-labelledby','gvdh');
 d.innerHTML=`<h2 id="gvdh">${esc(pt?'Dar a quem?':'Give to whom?')}</h2><p class="sm">${esc((pt?'Item: ':'Item: ')+it.n)}</p>${ms.length?`<div class="gvls">${ms.map(([k,n])=>`<button type="button" class="btn ghost" data-gto="${esc(k)}">${esc(n)}</button>`).join('')}</div>`:`<p class="sm">${esc(pt?'Ainda não há outros jogadores nesta campanha.':'There are no other players in this campaign yet.')}</p>`}<div class="row" style="margin-top:12px"><button type="button" class="btn ghost sm" data-gx="1">${esc(pt?'Cancelar':'Cancel')}</button></div>`;
 document.body.appendChild(d);d.showModal();const end=()=>{d.close();d.remove()};d.addEventListener('cancel',end);
 d.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b){if(e.target===d)end();return}if(b.dataset.gx){end();return}const to=b.dataset.gto;if(!to)return;b.disabled=true;
  const cur=((C.members||{})[me.uid]||{}).tx||[],id=Date.now().toString(36)+Math.random().toString(36).slice(2,6),who=(ms.find(x=>x[0]===to)||[])[1]||'';
  try{await store.updateCampaign(camp,{['members.'+me.uid+'.tx']:[...cur,{id,to,n:String(it.n).slice(0,120),fr:String(it.fr||me.name||'').slice(0,80),at:Date.now()}].slice(-10)});sh.send({bmGaveItem:{i:it.i,n:it.n,to:who}});toast(pt?`Enviado para ${who}.`:`Sent to ${who}.`);end()}catch(er){console.warn(er);toast(t().err);b.disabled=false}})}
