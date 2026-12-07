// Itens 64 e 601: “Mestre definiu”. O jogador cola o código da campanha no primeiro passo da criação guiada e a criação
// passa a seguir as regras que o Mestre gravou no convite (codes/{código}.cfg): o Nível de partida e os Caminhos permitidos.
// Só restringe a escolha; a ficha continua a mesma e pode entrar na campanha depois com o mesmo código.
import {$,$$,esc,L,N,pathName} from './util.js';
const X=()=>L==='pt'?{h:'Tem um código de campanha?',sub:'Se o Mestre já definiu as regras da mesa, cole o código e a criação segue essas regras.',ph:'Código',go:'Usar regras da mesa',rm:'Criar sem as regras da mesa',login:'Entre na conta para usar um código de campanha.',bad:'Código não encontrado.',none:'Este convite não traz regras para fichas novas.',on:(n,t,k)=>`Regras da mesa${n?' '+n:''}: começa em ${t}${k?`, ${k} Caminhos permitidos`:''}.`,paths:'O Mestre desta mesa liberou só estes Caminhos.',tier:'Nível de partida definido pelo Mestre.'}
 :{h:'Have a campaign code?',sub:'If the GM already set the table’s rules, paste the code and creation follows them.',ph:'Code',go:'Use the table’s rules',rm:'Create without the table’s rules',login:'Sign in to use a campaign code.',bad:'Code not found.',none:'This invite has no rules for new sheets.',on:(n,t,k)=>`Table rules${n?' for '+n:''}: starts at ${t}${k?`, ${k} Pathways allowed`:''}.`,paths:'This table’s GM allowed only these Pathways.',tier:'Starting tier set by the GM.'};
export async function hook({el,W,st,patch,draw,save}){const x=X(),cfg=W.cfg,body=$('#body',el);if(!body)return;
 import('./gls.js').then(m=>m.wrap(body)).catch(()=>{});
 if(st===0){if($('.wcfg',body))return;const box=document.createElement('div');box.className='panel wcfg';box.style.marginBottom='16px';
  box.innerHTML=cfg?`<p class="notice" style="margin:0">${esc(x.on(cfg.cn||'',N(cfg.tier||''),(cfg.paths||[]).length))}</p><button type="button" class="link sm" id="wcrm" style="margin-top:6px">${esc(x.rm)}</button>`
   :`<details><summary><b>${esc(x.h)}</b></summary><p class="sub sm">${esc(x.sub)}</p><form id="wcf" class="row" style="flex-wrap:wrap;gap:8px"><label class="sr" for="wcc">${esc(x.ph)}</label><input type="text" id="wcc" maxlength="12" autocomplete="off" autocapitalize="characters" placeholder="${esc(x.ph)}" style="max-width:12em;letter-spacing:.2em;text-transform:uppercase"><button class="btn ghost sm" type="submit">${esc(x.go)}</button></form><p class="err" id="wce" aria-live="polite"></p></details>`;
  body.prepend(box);
  if(cfg&&cfg.tier){$$('.opt[data-k="tier"]',body).forEach(b=>{if(b.dataset.v!==cfg.tier){b.disabled=true;b.title=x.tier}})}
  const f=$('#wcf',box);if(f)f.onsubmit=async e=>{e.preventDefault();const er=$('#wce',box);er.textContent='';const code=$('#wcc',box).value.toUpperCase().replace(/[^A-Z0-9]/g,'');if(!code)return;
   let store;try{store=await import('./store.js');if(!store.user()){er.textContent=x.login;return}}catch(_){er.textContent=x.login;return}
   let inv=null;try{inv=await store.getInvite(code)}catch(_){}if(!inv){er.textContent=x.bad;return}
   const c=inv.cfg||{};if(!c.tier&&!(c.paths||[]).length){er.textContent=x.none;return}
   W.cfg={code,cn:inv.cn||'',tier:c.tier||'',paths:Array.isArray(c.paths)?c.paths:[]};save();const p={};if(c.tier)p.tier=c.tier;
   if(W.cfg.paths.length&&!W.cfg.paths.includes(W.d.path))p.path=W.cfg.paths[0];if(Object.keys(p).length)patch(p);draw()};
  const rm=$('#wcrm',box);if(rm)rm.onclick=()=>{delete W.cfg;save();draw()};return}
 if(st===1&&cfg&&(cfg.paths||[]).length){const ok=new Set(cfg.paths);if(!ok.has(W.d.path)){patch({path:cfg.paths[0]});draw();return}
  $$('.pcard[data-path]',body).forEach(b=>{b.hidden=!ok.has(b.dataset.path)});
  // cabeçalho de grupo sem nenhum Caminho liberado some junto
  $$('.pgrp',body).forEach(g=>{let n=g.nextElementSibling,any=false;while(n&&!n.classList.contains('pgrp')){if(n.classList.contains('pcard')&&!n.hidden)any=true;n=n.nextElementSibling}g.hidden=!any});
  const pc=$('.pcards',body);if(pc&&!$('.wcfgn',body))pc.insertAdjacentHTML('beforebegin',`<p class="notice wcfgn">${esc(x.paths)} ${esc(cfg.paths.map(k=>pathName(k)).join(', '))}.</p>`)}}
