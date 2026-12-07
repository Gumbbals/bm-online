// Item 608: campanha one-shot com personagens prontos. O Mestre escolhe quais prontos valem (campo oneshot da campanha);
// cada jogador pega um ao entrar: a ficha é criada na conta dele, já ligada à campanha, e o pronto fica marcado como “escolhido”
// na própria entrada do jogador em members (pg), que as regras deixam cada um mexer.
import {$,esc,L,t,toast,pathName} from './util.js';
import {PREGENS} from './pregen.js';
const O=()=>L==='pt'?{h:'Personagens prontos desta mesa',sub:'One-shot: escolha um personagem pronto. A ficha é criada na sua conta, já ligada a esta campanha.',take:'Jogar com este',taken:'Escolhido',mine:'Seu personagem',open:'Abrir a ficha'}
 :{h:'This table’s ready-made characters',sub:'One-shot: pick a ready-made character. The sheet is created in your account, already linked to this campaign.',take:'Play this one',taken:'Taken',mine:'Your character',open:'Open the sheet'};
export function mount(box,{id,c,C}){if(!box)return null;const me=()=>(c.store.user()||{}).uid;
 const render=()=>{const x=C()||{},L2=Array.isArray(x.oneshot)?x.oneshot.filter(i=>PREGENS[i]):[];if(!L2.length){box.innerHTML='';return}
  const o=O(),mem=x.members||{},by={};Object.entries(mem).forEach(([u,v])=>{if(v&&v.pg!==undefined)by[v.pg]=u});const my=Object.entries(by).find(([,u])=>u===me());
  box.innerHTML=`<h4 style="margin:18px 0 4px">${esc(o.h)}</h4><p class="sm muted" style="margin:0 0 8px">${esc(o.sub)}</p><ul class="osl">${L2.map(i=>{const g=PREGENS[i],tx=L==='pt'?g[4]:g[5],u=by[i];
   return `<li><div><b>${esc(g[2])}</b> <span class="muted sm">· ${esc(pathName(g[0]))}</span><p class="sm" style="margin:2px 0 0">${esc(tx[0])}</p></div>${u===me()?`<span class="badge">${esc(o.mine)}</span>${mem[me()]&&mem[me()].ps?` <a class="btn ghost sm" href="#/ficha/${encodeURIComponent(mem[me()].ps)}">${esc(o.open)}</a>`:''}`:u?`<span class="badge muted">${esc(o.taken)}</span>`:my?'':`<button type="button" class="btn sm" data-osp="${i}">${esc(o.take)}</button>`}</li>`}).join('')}</ul>`};
 box.addEventListener('click',async e=>{const b=e.target.closest('[data-osp]');if(!b)return;const i=+b.dataset.osp,g=PREGENS[i];if(!g)return;b.disabled=true;
  const x=C()||{};if(Object.values(x.members||{}).some(v=>v&&v.pg===i)){render();return}
  try{const tx=L==='pt'?g[4]:g[5],d={name:g[2],path:g[0],tier:'Low Sequence',arch1:g[3],who:tx[0],want:tx[1],stops:tx[2],pregen:1};
   const sid=await c.store.createSheet({name:g[2],path:g[0],seq:9,seqName:g[1],tier:'Low Sequence',sum:{}},d);
   await c.store.attachSheet(sid,{id,gm:x.gm});await c.store.updateCampaign(id,{['members.'+me()+'.pg']:i,['members.'+me()+'.ps']:sid});
   location.hash='#/ficha/'+encodeURIComponent(sid)}catch(er){console.warn(er);toast(t().err);b.disabled=false}});
 render();return {render}}
