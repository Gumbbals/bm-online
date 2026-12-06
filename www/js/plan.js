// Planejamento do Mestre (só o Mestre vê): listas da campanha guardadas em campaigns/{c}/gm/plan, documento que a regra
// gm/{doc} já restringe ao Mestre. Cada lista cobre um item da triagem: cenas (624), pistas (660), fios soltos (661),
// artefatos (662), dívidas e favores (663), lugares (656), organizações (658), linha do tempo (657), NPCs (643, 644, 645)
// e Pontos de Transgressão por jogador (636).
import {esc,L,toast} from './util.js';
const PT=L==='pt';
const K=()=>PT?{
 h:'Planejamento do Mestre',sub:'Só você vê. Tudo salva sozinho.',q:'Buscar em todas as listas',add:'Adicionar',del:'Remover',err:'Não deu para salvar o planejamento.',none:'Nada ainda.',
 title:'Título',notes:'Notas',who:'Quem sabe',holder:'Com quem está',date:'Data no jogo',tags:'Tags (separadas por vírgula)',seen:'Aparições',seenAdd:'+1 aparição',pl:'Jogador ou personagem',pts:'Pontos',why:'Motivo',line:'Comportamento em uma linha',
 L:{scenes:'Cenas planejadas',clues:'Pistas e mistérios',hooks:'Fios soltos',arts:'Artefatos da campanha',debts:'Dívidas e favores',places:'Lugares',orgs:'Organizações',time:'Linha do tempo',npcs:'NPCs',trans:'Pontos de Transgressão'},
 S:{scenes:['Planejada','Pronta','Jogada','Pulada'],clues:['Em aberto','Resolvida'],hooks:['Plantado','Voltou'],debts:['Em aberto','Quitada'],orgs:['Aliada','Neutra','Hostil','Desconhecida']}
}:{
 h:'GM planning',sub:'Only you see this. Everything saves by itself.',q:'Search all lists',add:'Add',del:'Remove',err:'Could not save the planning.',none:'Nothing yet.',
 title:'Title',notes:'Notes',who:'Who knows',holder:'Who holds it',date:'In-game date',tags:'Tags (comma separated)',seen:'Appearances',seenAdd:'+1 appearance',pl:'Player or character',pts:'Points',why:'Reason',line:'Behaviour in one line',
 L:{scenes:'Planned scenes',clues:'Clues and mysteries',hooks:'Loose threads',arts:'Campaign artifacts',debts:'Debts and favors',places:'Places',orgs:'Organizations',time:'Timeline',npcs:'NPCs',trans:'Transgression Points'},
 S:{scenes:['Planned','Ready','Played','Skipped'],clues:['Open','Solved'],hooks:['Planted','Returned'],debts:['Open','Settled'],orgs:['Ally','Neutral','Hostile','Unknown']}};
// campos de cada lista: [chave, rótulo, tipo]
const F={scenes:[['t','title'],['s','state'],['n','notes','area']],clues:[['t','title'],['w','who'],['s','state']],hooks:[['t','title'],['s','state'],['n','notes']],
 arts:[['t','title'],['w','holder'],['n','notes']],debts:[['t','title'],['s','state'],['n','notes']],places:[['t','title'],['n','notes','area']],orgs:[['t','title'],['s','state'],['n','notes']],
 time:[['d','date'],['t','title'],['n','notes']],npcs:[['t','title'],['b','line'],['g','tags'],['c','seen','count'],['n','notes','area']],trans:[['w','pl'],['p','pts','num'],['y','why']]};
const ORDER=['scenes','clues','hooks','npcs','places','orgs','arts','debts','time','trans'];
const fold=v=>String(v||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
export function mount(box,{id,store}){if(!box)return;let P={},tm=null,q='';const open=new Set(['scenes']);
 const save=()=>{clearTimeout(tm);tm=setTimeout(()=>store.setGm(id,'plan',{lists:P}).catch(e=>{console.warn(e);toast(K().err)}),700)};
 const field=(k,i,x,[f,lab,ty])=>{const s=K(),v=x[f]??'';const a=`data-pk="${k}" data-pi="${i}" data-pf="${f}" aria-label="${esc(s[lab])}"`;
  if(f==='s')return `<select ${a}>${s.S[k].map((o,j)=>`<option value="${j}" ${+v===j?'selected':''}>${esc(o)}</option>`).join('')}</select>`;
  if(ty==='area')return `<textarea ${a} rows="2" maxlength="1500" placeholder="${esc(s[lab])}">${esc(v)}</textarea>`;
  if(ty==='count')return `<span class="pseen">${esc(s.seen)}: <b>${+v||0}</b> <button type="button" class="btn ghost sm" data-pc="${k}" data-pi="${i}">${esc(s.seenAdd)}</button></span>`;
  if(ty==='num')return `<input type="number" ${a} value="${esc(v)}" class="pnum">`;
  return `<input type="text" ${a} maxlength="200" value="${esc(v)}" placeholder="${esc(s[lab])}">`};
 // soma por jogador, atualizada sem redesenhar a lista (para não tirar o foco de quem digita)
 const totH=()=>Object.entries((P.trans||[]).reduce((m,x)=>{const w=String(x.w||'').trim();if(w)m[w]=(m[w]||0)+(+x.p||0);return m},{})).map(([w,n])=>`${esc(w)}: <b>${n}</b>`).join(' · ');
 const hit=x=>!q||fold(Object.values(x).join(' ')).includes(q);
 function draw(){const s=K();
  box.innerHTML=`<h3 style="margin:0">${esc(s.h)}</h3><p class="muted sm" style="margin:4px 0 8px">${esc(s.sub)}</p><input type="search" class="pq" placeholder="${esc(s.q)}" aria-label="${esc(s.q)}" value="${esc(q)}">`+
   ORDER.map(k=>{const A=P[k]||[];const vis=A.map((x,i)=>[x,i]).filter(([x])=>hit(x));let rows=vis;if(k==='time')rows=vis.slice().sort((a,b)=>String(a[0].d||'').localeCompare(String(b[0].d||'')));
    return `<details class="plist" data-pl="${k}" ${open.has(k)||q?'open':''}><summary><b>${esc(s.L[k])}</b> <span class="muted sm">${A.length}</span></summary>
    ${k==='trans'?`<p class="sm ptot" aria-live="polite">${totH()}</p>`:''}
    ${rows.length?rows.map(([x,i])=>`<div class="prow">${F[k].map(f=>field(k,i,x,f)).join('')}<button type="button" class="x" data-pd="${k}" data-pi="${i}" aria-label="${esc(s.del)}" title="${esc(s.del)}">×</button></div>`).join(''):`<p class="empty sm">${esc(s.none)}</p>`}
    <button type="button" class="btn ghost sm" data-pa="${k}">${esc(s.add)}</button></details>`}).join('')}
 box.addEventListener('toggle',e=>{const d=e.target.closest&&e.target.closest('[data-pl]');if(!d)return;if(d.open)open.add(d.dataset.pl);else open.delete(d.dataset.pl)},true);
 box.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.pa||b.dataset.pd||b.dataset.pc;if(!k)return;P[k]=P[k]||[];
  if(b.dataset.pa){P[k].push(k==='trans'?{w:'',p:1,y:''}:{t:'',s:0});open.add(k)}
  else if(b.dataset.pd){P[k].splice(+b.dataset.pi,1)}
  else{const x=P[k][+b.dataset.pi];if(x)x.c=(+x.c||0)+1}
  save();draw();if(b.dataset.pa){const r=box.querySelectorAll(`[data-pl="${k}"] .prow`);const l=r[r.length-1];if(l){const f=l.querySelector('input,textarea');if(f)f.focus()}}});
 box.addEventListener('input',e=>{const x=e.target;if(x.classList.contains('pq')){q=fold(x.value.trim());const pos=x.selectionStart;draw();const n=box.querySelector('.pq');n.focus();try{n.setSelectionRange(pos,pos)}catch(_){}return}
  const k=x.dataset.pk;if(!k)return;const it=(P[k]||[])[+x.dataset.pi];if(!it)return;it[x.dataset.pf]=x.type==='number'?(x.value===''?'':+x.value):x.tagName==='SELECT'?+x.value:x.value;if(k==='trans'){const t=box.querySelector('.ptot');if(t)t.innerHTML=totH()}save()});
 box.addEventListener('change',e=>{const x=e.target;if(x.tagName==='SELECT'&&x.dataset.pk){const it=(P[x.dataset.pk]||[])[+x.dataset.pi];if(it){it.s=+x.value;save()}}});
 draw();store.getGm(id,'plan').then(v=>{if(v&&v.lists)P=v.lists;if(box.isConnected)draw()}).catch(e=>console.warn(e));
 return {redraw:draw}}
