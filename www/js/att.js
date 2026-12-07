// Presença por sessão (só o Mestre): lista das últimas sessões com quem esteve. Documento campaigns/{c}/gm/att,
// já restrito ao Mestre pela regra gm/{doc}. Nada aqui é visto pelos jogadores.
import {esc,L,toast} from './util.js';
const T=()=>L==='pt'?{h:'Presença',sub:'Marque quem jogou em cada sessão. Só você vê.',add:'Nova sessão (hoje)',none:'Nenhuma sessão registrada.',err:'Não deu para salvar a presença.',tot:(a,b)=>`${a} de ${b}`,rm:'Remover esta sessão',more:n=>n===1?'Mais 1 sessão antiga guardada':`Mais ${n} sessões antigas guardadas`}
 :{h:'Attendance',sub:'Tick who played in each session. Only you see this.',add:'New session (today)',none:'No sessions recorded.',err:'Could not save attendance.',tot:(a,b)=>`${a} of ${b}`,rm:'Remove this session',more:n=>n===1?'1 older session saved':`${n} older sessions saved`};
export function mount(box,{id,store,members,hn}){if(!box)return;let A={list:[]},tm=null;
 // Contador de sessões (item 398): o total vai para o documento da campanha, onde os jogadores leem “Sessão nº”.
 // item 708: documento agendado pelo Mestre aparece quando ele marca a nova sessão
 const pub=(nw)=>{if(store.updateCampaign)store.updateCampaign(id,Object.assign({sessN:A.n??A.list.length},nw&&hn&&hn()?{handOn:true,handNext:false}:{})).catch(e=>console.warn(e))};
 const save=()=>{clearTimeout(tm);tm=setTimeout(()=>store.setAtt(id,A).catch(e=>{console.warn(e);toast(T().err)}),700)};
 const day=ms=>{try{return new Date(ms).toLocaleDateString(L==='pt'?'pt-BR':'en-GB',{day:'numeric',month:'short',year:'numeric'})}catch(e){return ''}};
 function draw(){const s=T(),M=Object.entries(members()||{}),L5=A.list.slice(0,6);
  box.innerHTML=`<div class="row" style="justify-content:space-between"><h3 style="margin:0">${esc(s.h)}</h3><button class="btn ghost sm" type="button" data-att-add>${esc(s.add)}</button></div><p class="muted sm" style="margin:4px 0 8px">${esc(s.sub)}</p>`+
   (L5.length?L5.map((x,i)=>{const n=M.filter(([k])=>x.p&&x.p[k]).length;return `<fieldset class="attf"><legend>${esc(day(x.d))} · ${esc(s.tot(n,M.length))}</legend>${M.map(([k,v])=>`<label class="sm"><input type="checkbox" data-att="${i}" data-u="${esc(k)}" ${x.p&&x.p[k]?'checked':''}> ${esc(v.name||'?')}</label>`).join('')}<button class="btn ghost sm" type="button" data-att-rm="${i}" aria-label="${esc(s.rm)}">×</button></fieldset>`}).join(''):`<p class="empty">${esc(s.none)}</p>`)+
   (A.list.length>6?`<p class="muted sm">${esc(s.more(A.list.length-6))}</p>`:'')}
 box.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
  if(b.hasAttribute('data-att-add')){const p={};Object.keys(members()||{}).forEach(k=>p[k]=true);A.n=(A.n??A.list.length)+1;A.list.unshift({d:Date.now(),p});A.list=A.list.slice(0,60);save();pub(1);draw();return}
  if(b.dataset.attRm!==undefined){A.list.splice(+b.dataset.attRm,1);A.n=Math.max(A.list.length,(A.n??A.list.length+1)-1);save();pub();draw()}});
 box.addEventListener('change',e=>{const c=e.target;if(c.dataset.att===undefined)return;const x=A.list[+c.dataset.att];if(!x)return;x.p=x.p||{};if(c.checked)x.p[c.dataset.u]=true;else delete x.p[c.dataset.u];save();draw()});
 draw();store.getAtt(id).then(v=>{if(v&&Array.isArray(v.list))A=v;if(box.isConnected)draw()}).catch(e=>console.warn(e));
 return {redraw:draw}}
