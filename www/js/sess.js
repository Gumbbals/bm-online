// Modo sessão: a mesa em tela cheia durante o jogo. Cronômetro, tela acesa, som de dados opcional e resumo ao encerrar.
import {$,esc,L,toast,copy} from './util.js';

const S=()=>L==='pt'?{start:'Modo sessão',on:'Sessão em andamento',end:'Encerrar sessão',rolls:n=>n===1?'1 rolagem':n+' rolagens',snd:'Som de dados',sndOn:'Som de dados ligado',sndOff:'Som de dados desligado',full:'Tela cheia',
  sum:'Resumo da sessão',dur:'Duração',tot:'Rolagens',by:'Por pessoa',none:'Ninguém rolou dados nesta sessão.',cp:'Copiar resumo para o Discord',cpd:'Resumo copiado',close:'Fechar',min:'min',h:'h',
  tip:'Esconde o menu, amplia os números da mesa e mantém a tela acesa.',pz:'Lembrete de pausa',pzOff:'desligado',pzN:m=>`a cada ${m} min`,pzT:d=>`Hora de uma pausa: ${d} de sessão.`}
 :{start:'Session mode',on:'Session in progress',end:'End session',rolls:n=>n===1?'1 roll':n+' rolls',snd:'Dice sound',sndOn:'Dice sound on',sndOff:'Dice sound off',full:'Full screen',
  sum:'Session summary',dur:'Duration',tot:'Rolls',by:'By person',none:'No one rolled dice this session.',cp:'Copy summary for Discord',cpd:'Summary copied',close:'Close',min:'min',h:'h',
  tip:'Hides the menu, enlarges the table numbers and keeps the screen awake.',pz:'Break reminder',pzOff:'off',pzN:m=>`every ${m} min`,pzT:d=>`Time for a break: ${d} into the session.`};

const KEY='bm-sess';
const load=()=>{try{return JSON.parse(sessionStorage.getItem(KEY)||'null')}catch(e){return null}};
const save=v=>{try{v?sessionStorage.setItem(KEY,JSON.stringify(v)):sessionStorage.removeItem(KEY)}catch(e){}};
export const sndOn=()=>{try{return localStorage.getItem('bm-snd')==='1'}catch(e){return false}};
const setSnd=v=>{try{localStorage.setItem('bm-snd',v?'1':'0')}catch(e){}};
const pzMin=()=>{try{return +(localStorage.getItem('bm-pause')||0)||0}catch(e){return 0}};

let ac=null;
export function dice(force){if(!force&&!sndOn())return;
 try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();if(ac.state==='suspended')ac.resume();const n=6;
  for(let i=0;i<n;i++){const at=ac.currentTime+i*0.05+Math.random()*0.025,len=0.04;
   const buf=ac.createBuffer(1,Math.ceil(ac.sampleRate*len),ac.sampleRate),d=buf.getChannelData(0);
   for(let j=0;j<d.length;j++)d[j]=(Math.random()*2-1)*Math.pow(1-j/d.length,3);
   const src=ac.createBufferSource();src.buffer=buf;const f=ac.createBiquadFilter();f.type='bandpass';f.frequency.value=1600+Math.random()*2400;f.Q.value=2.2;
   const g=ac.createGain();g.gain.value=0.22*(1-i/(n+3));src.connect(f);f.connect(g);g.connect(ac.destination);src.start(at)}}catch(e){}}

const fmt=ms=>{const s=Math.max(0,Math.floor(ms/1000)),h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60;const p=n=>String(n).padStart(2,'0');return (h?h+':':'')+p(m)+':'+p(x)};
const human=ms=>{const m=Math.max(1,Math.round(ms/60000)),s=S();return m>=60?Math.floor(m/60)+' '+s.h+' '+(m%60)+' '+s.min:m+' '+s.min};

export const button=()=>`<button class="btn ghost sm" id="sessb" type="button" title="${esc(S().tip)}">${esc(S().start)}</button>`;

// el: raiz da página da campanha. c: contexto da rota (addClean). o: {id, name:()=>nome da campanha}
export function mount(el,c,o){let st=load();if(st&&st.id!==o.id){st=null}
 let rolls=[],seen=null,tick=null,wl=null;
 const mine=()=>rolls.filter(r=>st&&r.at>=st.t0);
 const wake=async()=>{try{if(st&&'wakeLock' in navigator&&document.visibilityState==='visible')wl=await navigator.wakeLock.request('screen')}catch(e){}};
 const vis=()=>{if(st)wake()};
 function bar(){let b=$('#sessbar',el);if(!st){if(b)b.remove();return}
  if(!b){b=document.createElement('div');b.id='sessbar';b.className='sessbar';el.prepend(b);
   b.addEventListener('click',e=>{const x=e.target.closest('button');if(!x)return;
    if(x.id==='sesnd'){const v=!sndOn();setSnd(v);if(v)dice(true);toast(v?S().sndOn:S().sndOff);bar()}
    else if(x.id==='sefull'){const d=document.documentElement;try{if(document.fullscreenElement)document.exitFullscreen();else if(d.requestFullscreen)d.requestFullscreen().catch(()=>{})}catch(e){}}
    else if(x.id==='seend')stop()});
   b.addEventListener('change',e=>{if(e.target.id==='sepz'){try{localStorage.setItem('bm-pause',e.target.value)}catch(_){}if(st){st.lp=Date.now();save(st)}}})}
  const s=S();b.innerHTML=`<span class="sdot" aria-hidden="true"></span><b>${esc(s.on)}</b><span class="stime" id="sesst" role="timer">${fmt(Date.now()-st.t0)}</span><span class="muted" id="sessn">${esc(s.rolls(mine().length))}</span>
  <span class="sgap"></span><label class="sm spz">${esc(s.pz)} <select id="sepz">${[0,60,90,120].map(m=>`<option value="${m}" ${pzMin()===m?'selected':''}>${esc(m?s.pzN(m):s.pzOff)}</option>`).join('')}</select></label><button class="btn ghost sm" id="sesnd" type="button" aria-pressed="${sndOn()}">${esc(s.snd)}</button>${document.documentElement.requestFullscreen?`<button class="btn ghost sm" id="sefull" type="button">${esc(s.full)}</button>`:''}<button class="btn sm" id="seend" type="button">${esc(s.end)}</button>`}
 function on(){document.body.classList.add('sess');const b=$('#sessb',el);if(b)b.hidden=true;bar();clearInterval(tick);
  tick=setInterval(()=>{const x=$('#sesst',el);if(x&&st)x.textContent=fmt(Date.now()-st.t0);
   const p=pzMin();if(st&&p>0&&Date.now()-(st.lp||st.t0)>=p*60000){st.lp=Date.now();save(st);toast(S().pzT(human(Date.now()-st.t0)))}},1000);wake()}
 function off(){document.body.classList.remove('sess');clearInterval(tick);tick=null;try{if(wl)wl.release()}catch(e){}wl=null;const b=$('#sessb',el);if(b)b.hidden=false;const x=$('#sessbar',el);if(x)x.remove()}
 function stop(){if(!st)return;const dur=Date.now()-st.t0,list=mine().slice().reverse(),s=S();const by={};list.forEach(r=>{const k=r.name||'?';by[k]=(by[k]||0)+1});
  const ppl=Object.entries(by).sort((a,b)=>b[1]-a[1]);
  const txt=`**${o.name()}** · ${s.sum}\n${s.dur}: ${human(dur)}\n${s.tot}: ${list.length}`+(ppl.length?`\n${ppl.map(([k,v])=>`• ${k}: ${v}`).join('\n')}`:'');
  st=null;save(null);off();
  const d=document.createElement('dialog');d.className='gald sessum';
  d.innerHTML=`<h2>${esc(s.sum)}</h2><dl class="stats" style="grid-template-columns:repeat(2,minmax(0,1fr))"><div><dt>${esc(s.dur)}</dt><dd>${esc(human(dur))}</dd></div><div><dt>${esc(s.tot)}</dt><dd>${list.length}</dd></div></dl>
  ${ppl.length?`<h3 style="margin:16px 0 6px">${esc(s.by)}</h3>${ppl.map(([k,v])=>`<div class="mem"><span>${esc(k)}</span><b>${v}</b></div>`).join('')}`:`<p class="empty">${esc(s.none)}</p>`}
  <div class="row" style="margin-top:16px"><button class="btn sm" type="button" data-cp>${esc(s.cp)}</button><button class="btn ghost sm" type="button" data-x>${esc(s.close)}</button></div>`;
  document.body.appendChild(d);d.addEventListener('close',()=>d.remove());
  d.addEventListener('click',async e=>{if(e.target.closest('[data-x]'))d.close();else if(e.target.closest('[data-cp]')){if(await copy(txt))toast(s.cpd)}});
  d.showModal();dispatchEvent(new CustomEvent('bm-ev',{detail:{k:'sess',n:list.length}}))}
 const b=$('#sessb',el);if(b)b.onclick=()=>{st={id:o.id,t0:Date.now()};save(st);on()};
 document.addEventListener('visibilitychange',vis);
 c.addClean(()=>{document.removeEventListener('visibilitychange',vis);off()});
 if(st)on();
 return {rolls(list){const ids=new Set(list.map(r=>r.id));const fresh=seen?list.filter(r=>!seen.has(r.id)):[];seen=ids;rolls=list;
   if(st){const n=$('#sessn',el);if(n)n.textContent=S().rolls(mine().length);if(fresh.length)dice()}
   return new Set(fresh.map(r=>r.id))}}}
