// Item 681: fila de ações declaradas antes da rolagem, para combates grandes. Enquanto o Mestre mostra a ordem de iniciativa,
// cada jogador declara a ação da rodada (fica na própria entrada de members, que as regras já deixam cada um mexer);
// o Mestre vê a fila na ordem de iniciativa e limpa ao virar a rodada.
import {esc,L,toast} from './util.js';
const X=()=>L==='pt'?{h:'Ação declarada',ph:'ex.: atiro no cultista da esquerda',go:'Declarar',rm:'Retirar',mine:'Sua ação nesta rodada',gh:'Ações declaradas',none:'Ninguém declarou ainda.',clr:'Limpar as declarações',ok:'Ação declarada.',sub:'Declare antes de rolar; o Mestre resolve na ordem de iniciativa.'}
 :{h:'Declared action',ph:'e.g. I shoot the cultist on the left',go:'Declare',rm:'Withdraw',mine:'Your action this round',gh:'Declared actions',none:'Nobody has declared yet.',clr:'Clear declarations',ok:'Action declared.',sub:'Declare before rolling; the GM resolves in initiative order.'};
export function mount(el,{id,store,gm,addClean}){const anchor=el.querySelector(gm?'#thr':'#cnote');if(!anchor||el.querySelector('#actbox'))return;const x=X(),me=(store.user()||{}).uid;
 const box=document.createElement('div');box.id='actbox';box.className=gm?'':'panel';box.style.marginTop='12px';(gm?anchor:anchor).after(box);let C=null;
 const render=()=>{const od=C&&C.ord,mem=(C&&C.members)||{};if(!od||!Array.isArray(od.l)||!od.l.length){box.innerHTML='';box.hidden=true;return}box.hidden=false;
  if(gm){const L2=Object.entries(mem).filter(([,v])=>v&&v.act&&v.act.t).map(([u,v])=>({u,n:v.name||'—',t:v.act.t,at:+v.act.at||0}));
   const pos=n=>{const i=od.l.findIndex(o=>String(o.n||'').toLowerCase().includes(String(n).toLowerCase())||String(n).toLowerCase().includes(String(o.n||'').toLowerCase()));return i<0?999:i};L2.sort((a,b)=>pos(a.n)-pos(b.n)||a.at-b.at);
   box.innerHTML=`<h4 style="margin:8px 0 4px">${esc(x.gh)}</h4>${L2.length?`<ol class="sm" style="margin:0 0 6px;padding-left:1.4em">${L2.map(a=>`<li><b>${esc(a.n)}</b>: ${esc(a.t)}</li>`).join('')}</ol><button type="button" class="btn ghost sm" id="actclr">${esc(x.clr)}</button>`:`<p class="muted sm" style="margin:0">${esc(x.none)}</p>`}`;
   const b=box.querySelector('#actclr');if(b)b.onclick=async()=>{b.disabled=true;const p={};L2.forEach(a=>{p['members.'+a.u+'.act']=null});try{await store.updateCampaign(id,p)}catch(e){console.warn(e);b.disabled=false}};return}
  const my=mem[me]&&mem[me].act;
  box.innerHTML=`<h4 style="margin:0 0 4px">${esc(x.h)}</h4><p class="muted sm" style="margin:0 0 6px">${esc(x.sub)}</p>${my&&my.t?`<p class="sm" style="margin:0 0 6px"><b>${esc(x.mine)}:</b> ${esc(my.t)} <button type="button" class="link sm" id="actrm">${esc(x.rm)}</button></p>`:''}<form id="actf" class="row" style="gap:8px;flex-wrap:wrap"><label class="sr" for="actt">${esc(x.h)}</label><input type="text" id="actt" maxlength="140" placeholder="${esc(x.ph)}" style="flex:1;min-width:12em"><button class="btn sm" type="submit">${esc(x.go)}</button></form>`;
  const set=async v=>{try{await store.updateCampaign(id,{['members.'+me+'.act']:v});if(v)toast(x.ok)}catch(e){console.warn(e)}};
  box.querySelector('#actf').onsubmit=e=>{e.preventDefault();const t=box.querySelector('#actt').value.trim().slice(0,140);if(t)set({t,at:Date.now()})};
  const rm=box.querySelector('#actrm');if(rm)rm.onclick=()=>set(null)};
 const un=store.watchCampaign(id,v=>{C=v;const f=document.activeElement&&document.activeElement.id==='actt'?document.activeElement.value:null;render();if(f!=null){const i=box.querySelector('#actt');if(i){i.value=f;i.focus()}}});addClean&&addClean(un)}
