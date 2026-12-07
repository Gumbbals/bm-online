// Compêndio: Artefatos Selados e itens místicos do Volume III (itens 521–540). Dados em data/art-{en,pt}.json,
// gerados do Volume III no Drive (work/vol/parse.py). Filtros por Grau, obra (LotM/CoI), tipo e Caminho; busca por efeito;
// Defeito em destaque; Protocolo de Selagem; selo de confiabilidade (canônico, [Adaptação], informação insuficiente);
// “Adicionar a uma ficha” leva o artefato ao inventário; “Imprimir cartão” imprime só ele.
import {$,esc,L,t,toast} from './util.js';
import * as store from './store.js';
const PT=()=>L==='pt';
const S=()=>PT()?{
 intro:'Artefatos Selados e itens místicos de Lord of the Mysteries e Circle of Inevitability, do Volume III. Cuidado com spoilers: cada ficha conta de onde o artefato veio e com quem terminou.',
 rel:'Confiabilidade',relC:'Cânone confirmado',relA:n=>`${n} trecho${n>1?'s':''} de [Adaptação]: mecânica criada para o jogo`,relI:n=>`${n} ponto${n>1?'s':''} com informação insuficiente nas fontes`,
 relH:'Como ler: texto sem marca é cânone ou regra do Livro de Regras; [Adaptação] é mecânica criada para o jogo; [Informação insuficiente] é o que as fontes não confirmam.',
 q:'Buscar por nome ou efeito (fogo, veneno, sono, adivinhação…)',grade:'Grau',all:'Todos',nog:'Sem Grau registrado',kind:'Tipo',art:'Artefatos Selados',item:'Itens místicos',work:'Obra',path:'Caminho',anyp:'Qualquer Caminho',
 n:(a,b)=>`${a} de ${b}`,more:'Mostrar mais',none:'Nada com esses filtros.',G:'Grau',origin:'Origem',mode:'Modo de origem',guard:'Guardião',tier:'Patamar de uso',
 main:'Efeito Principal',flaw:'Defeito',prot:'Protocolo de Selagem',rules:'Regras de uso',hooks:'Ganchos de aventura',src:'Fonte',notes:'Notas',
 add:'Adicionar a uma ficha',pick:'Escolha a ficha',added:n=>`Adicionado à ficha de ${n}.`,noSheets:'Você ainda não tem fichas.',print:'Imprimir cartão',err:'Não deu para carregar o catálogo.',vol:'Volume III',flawShort:'Defeito'}
:{intro:'Sealed Artifacts and mystical items from Lord of the Mysteries and Circle of Inevitability, from Volume III. Spoilers ahead: each sheet tells where the artifact came from and who ended up with it.',
 rel:'Reliability',relC:'Confirmed canon',relA:n=>`${n} [Adaptation] passage${n>1?'s':''}: mechanics made for the game`,relI:n=>`${n} point${n>1?'s':''} the sources do not confirm`,
 relH:'How to read it: unmarked text is canon or a Rulebook rule; [Adaptation] is mechanics made for the game; [Insufficient information] is what the sources do not confirm.',
 q:'Search by name or effect (fire, poison, sleep, divination…)',grade:'Grade',all:'All',nog:'No Grade recorded',kind:'Type',art:'Sealed Artifacts',item:'Mystical items',work:'Work',path:'Pathway',anyp:'Any Pathway',
 n:(a,b)=>`${a} of ${b}`,more:'Show more',none:'Nothing with these filters.',G:'Grade',origin:'Origin',mode:'Origin mode',guard:'Guardian',tier:'Usage tier',
 main:'Main Effect',flaw:'Flaw',prot:'Sealing Protocol',rules:'Rules of use',hooks:'Adventure hooks',src:'Source',notes:'Notes',
 add:'Add to a sheet',pick:'Choose the sheet',added:n=>`Added to ${n}’s sheet.`,noSheets:'You have no sheets yet.',print:'Print card',err:'Could not load the catalog.',vol:'Volume III',flawShort:'Flaw'};
let D=null,DL='';
const fold=v=>String(v||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
function relH(a,s){return `<span class="artrel ${a.ri?'i':a.ra?'a':'c'}" title="${esc(s.relH)}">${esc(s.rel)}: ${esc(!a.ra&&!a.ri?s.relC:[a.ra?s.relA(a.ra):'',a.ri?s.relI(a.ri):''].filter(Boolean).join(' · '))}</span>`}
function card(a,s,open){const P=x=>x?`<p>${esc(x)}</p>`:'';const box=[[s.origin,a.or],[s.mode,a.md],[s.guard,a.gd],[s.tier,a.ti]].filter(x=>x[1]&&x[1]!=='—');
 return `<details class="panel artc" data-k="${a.k}" id="art-${a.k}" ${open?'open':''}><summary><b>${a.id?`<span class="artid">${esc(a.id)}</span> `:''}${esc(a.n)}</b> <span class="sm muted">${a.o?esc(a.o)+' · ':''}${esc(a.w)}${a.g!=null?' · '+esc(s.G)+' '+a.g:''}</span></summary>
  <div class="artb">${relH(a,s)}
  ${box.length?`<dl class="artbox">${box.map(([k,v])=>`<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl>`:''}
  ${P(a.d)}<h4>${esc(s.main)}</h4>${P(a.m)}
  ${a.f?`<div class="artflaw"><h4>${esc(s.flaw)}</h4>${P(a.f)}</div>`:''}
  ${a.pr?`<h4>${esc(s.prot)}</h4>${P(a.pr)}`:''}
  ${a.ru.length?`<h4>${esc(s.rules)}</h4><ul>${a.ru.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`:''}
  ${a.h.length?`<h4>${esc(s.hooks)}</h4><ul>${a.h.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`:''}
  ${a.no?`<p class="sm"><b>${esc(s.notes)}:</b> ${esc(a.no)}</p>`:''}${a.s?`<p class="sm muted">${esc(s.src)}: ${esc(a.s)} · ${esc(s.vol)}</p>`:''}
  <div class="row noprint" style="flex-wrap:wrap;gap:6px"><button type="button" class="btn ghost sm" data-aadd="${a.k}">${esc(s.add)}</button><button type="button" class="btn ghost sm" data-apr="${a.k}">${esc(s.print)}</button><span class="aadd" data-aw="${a.k}"></span></div></div></details>`}
// Item 535: risco de usar um Artefato (Volume III, Cap. 3; Livro de Regras, Caps. 7 e 9): no próprio patamar ou acima, sem teste;
// abaixo, os três custos a cada uso; Protocolo quebrado faz o Defeito agir e cobra Estabilidade e Transgressão em qualquer patamar.
const RK=()=>PT()?{h:'Risco de usar um Artefato',who:'Sequência de quem usa',tier:'Patamar dos efeitos',prot:'O Protocolo de Selagem foi cumprido',T:['Sequências 9 a 7','Sequências 6 e 5','Sequências 4 a 2','Sequências 1 e 0'],ok:'No seu patamar ou acima: sem teste e sem custo além do Protocolo.',
 c:['Teste de contaminação: Determinação máxima, dificuldade 8; na falha, 2 de Determinação temporária e um distúrbio novo.','Teste de contaminação: Determinação máxima, dificuldade 10; na falha, Determinação temporária zerada e uma mutação física.','Teste de contaminação: Determinação máxima, dificuldade 10; na falha, Perda de Controle imediata.'],stab:'Gatilho de Estabilidade, dificuldade 8; na falha, 2 de Penalidade de Sanidade.',tr:'2 Pontos de Transgressão.',broke:'Protocolo quebrado: o Defeito se manifesta na mesma cena, sem teste, com o gatilho de Estabilidade e a Transgressão.',src:'Volume III, Cap. 3; Livro de Regras, Caps. 7 e 9.',each:'A cada uso acima do patamar:'}
:{h:'Risk of using an Artifact',who:'User’s Sequence',tier:'Tier of the effects',prot:'The Sealing Protocol was kept',T:['Sequences 9 to 7','Sequences 6 and 5','Sequences 4 to 2','Sequences 1 and 0'],ok:'At your tier or above: no roll and no cost beyond the Protocol.',
 c:['Contamination roll: maximum Determination, difficulty 8; on a failure, 2 temporary Determination and a new derangement.','Contamination roll: maximum Determination, difficulty 10; on a failure, temporary Determination drops to zero and a physical mutation.','Contamination roll: maximum Determination, difficulty 10; on a failure, immediate Loss of Control.'],stab:'Stability trigger, difficulty 8; on a failure, 2 Sanity Penalty.',tr:'2 Transgression Points.',broke:'Broken Protocol: the Flaw manifests in the same scene, with no roll, plus the Stability trigger and the Transgression.',src:'Volume III, Ch. 3; Rulebook, Ch. 7 and 9.',each:'Each use above your tier:'};
const tierOf=q=>q===null?-1:q>=7?0:q>=5?1:q>=2?2:3;
function riskH(){const r=RK();return `<details class="panel rkc"><summary>${esc(r.h)}</summary><div class="row" style="flex-wrap:wrap;gap:10px"><label>${esc(r.who)} <select id="rkw"><option value="m">${PT()?'Mundano':'Mundane'}</option>${[9,8,7,6,5,4,3,2,1,0].map(n=>`<option ${n===9?'selected':''}>${n}</option>`).join('')}</select></label>
 <label>${esc(r.tier)} <select id="rkt">${r.T.map((x,i)=>`<option value="${i}" ${i===1?'selected':''}>${esc(x)}</option>`).join('')}</select></label><label><input type="checkbox" id="rkp" checked> ${esc(r.prot)}</label></div><div id="rko" aria-live="polite"></div><p class="sm muted">${esc(r.src)}</p></details>`}
function riskGo(box){const o=box.querySelector('#rko');if(!o)return;const r=RK(),w=box.querySelector('#rkw').value,bt=w==='m'?-1:tierOf(+w),at=+box.querySelector('#rkt').value,kept=box.querySelector('#rkp').checked;const L=[];
 if(bt>=at)L.push(r.ok);else{L.push(r.each);if(at>0)L.push(r.c[Math.min(2,at-1)]);L.push(r.stab);L.push(r.tr)}if(!kept)L.push(r.broke);
 o.innerHTML=`<ul>${L.map((x,i)=>i===0&&bt<at?`<li><b>${esc(x)}</b></li>`:`<li>${esc(x)}</li>`).join('')}</ul>`}
export async function view(box,arg){const s=S();
 try{if(!D||DL!==L){D=await fetch(`data/art-${PT()?'pt':'en'}.json`).then(r=>{if(!r.ok)throw new Error(r.status);return r.json()});DL=L}}catch(e){console.warn(e);box.innerHTML=`<p class="notice bad">${esc(s.err)}</p>`;return}
 const paths=[...new Set(D.flatMap(a=>a.p))].sort();const P=new Map();
 let f={q:'',g:'',t:'',w:'',p:''},shown=40;const want=arg!==undefined&&arg!==''?+arg:null;
 box.innerHTML=`<p class="sub">${esc(s.intro)}</p><p class="sm muted">${esc(s.relH)}</p>${riskH()}
  <div class="artf row"><input type="search" id="aq" placeholder="${esc(s.q)}" aria-label="${esc(s.q)}">
  <select id="ag" aria-label="${esc(s.grade)}"><option value="">${esc(s.grade)}: ${esc(s.all)}</option>${[0,1,2,3].map(g=>`<option value="${g}">${esc(s.G)} ${g}</option>`).join('')}<option value="n">${esc(s.nog)}</option></select>
  <select id="at" aria-label="${esc(s.kind)}"><option value="">${esc(s.kind)}: ${esc(s.all)}</option><option value="art">${esc(s.art)}</option><option value="item">${esc(s.item)}</option></select>
  <select id="aw" aria-label="${esc(s.work)}"><option value="">${esc(s.work)}: ${esc(s.all)}</option><option>LotM</option><option>CoI</option></select>
  <select id="ap" aria-label="${esc(s.path)}"><option value="">${esc(s.anyp)}</option>${paths.map(p=>`<option value="${esc(p)}">${esc(p)}</option>`).join('')}</select></div>
  <p class="sm muted" id="an" aria-live="polite"></p><div id="al"></div>`;
 const hit=a=>(!f.g||(f.g==='n'?a.g==null:a.g===+f.g))&&(!f.t||a.t===f.t)&&(!f.w||a.w===f.w)&&(!f.p||a.p.includes(f.p))&&(!f.q||(()=>{const T=fold([a.id,a.n,a.o,a.m,a.f,a.d].join(' '));return f.q.split(/\s+/).every(w=>T.includes(w.length>5?w.replace(/(oes|aes|es|s|ar|er|ir|ao|e|a|o)$/,''):w))})());
 function draw(){const L2=D.filter(hit);$('#an',box).textContent=s.n(Math.min(shown,L2.length),L2.length);
  $('#al',box).innerHTML=L2.length?L2.slice(0,shown).map(a=>card(a,s,want===a.k)).join('')+(L2.length>shown?`<button type="button" class="btn ghost" id="amore">${esc(s.more)}</button>`:''):`<p class="empty">${esc(s.none)}</p>`}
 box.addEventListener('change',e=>{if(e.target.closest('.rkc'))riskGo(box)});riskGo(box);
 box.addEventListener('input',e=>{const x=e.target;if(x.id==='aq'){f.q=fold(x.value.trim());shown=40;draw()}});
 box.addEventListener('change',e=>{const x=e.target;const k={ag:'g',at:'t',aw:'w',ap:'p'}[x.id];if(k){f[k]=x.value;shown=40;draw()}
  if(x.dataset.apick!==undefined)addTo(+x.dataset.apick,x.value,x)});
 box.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;
  if(b.id==='amore'){shown+=40;draw();return}
  if(b.dataset.apr){const c=b.closest('.artc');c.open=true;c.setAttribute('data-pr','');document.body.classList.add('prart');const done=()=>{document.body.classList.remove('prart');c.removeAttribute('data-pr');removeEventListener('afterprint',done)};addEventListener('afterprint',done);window.print();setTimeout(done,1500);return}
  if(b.dataset.aadd){const w=box.querySelector(`[data-aw="${b.dataset.aadd}"]`);let ls=[];try{ls=(await store.listSheets()).filter(x=>!x.trashed)}catch(x){}
   w.innerHTML=ls.length?`<select data-apick="${b.dataset.aadd}" aria-label="${esc(s.pick)}"><option value="">${esc(s.pick)}…</option>${ls.map(x=>`<option value="${esc(x.id)}">${esc(x.name||t().sheets.unnamed)}</option>`).join('')}</select>`:`<span class="sm muted">${esc(s.noSheets)}</span>`}});
 async function addTo(k,id,sel){if(!id)return;const a=D.find(x=>x.k===k);if(!a)return;
  try{const rec=await store.getSheet(id);if(!rec)throw new Error('no sheet');const d=rec.data||{};d.inv=Array.isArray(d.inv)?d.inv:[];
   const fl=String(a.f||'').split(/(?<=\.)\s/)[0].slice(0,160);
   // Artefato Selado vai para o cartão de Artefatos da ficha (Grau, Sequência dos efeitos, Efeito, Defeito, Protocolo); item místico vai ao inventário sem ocupar espaço (item 174).
   if(a.t==='art'){d.art=Array.isArray(d.art)?d.art:[];const m=String(a.ti||'').match(/(\d)\s*(?:to|a|e|and)\s*\d/)||String(a.ti||'').match(/(?:Sequences?|Sequências?)\s*(\d)/);
    d.art.push({n:(a.id?a.id+' ':'')+a.n,g:a.g!=null?a.g:3,q:m?+m[1]:9,e:String(a.m||'').slice(0,1200),f:String(a.f||'').slice(0,800),p:String(a.pr||'').slice(0,800)})}
   else d.inv.push({n:(a.id?a.id+' ':'')+a.n,q:1,s:0,o:`${s.vol}${a.g!=null?' · '+s.G+' '+a.g:''}${fl?' · '+s.flawShort+': '+fl:''}`});
   await store.saveSheet(id,{name:rec.name,path:rec.path,seq:rec.seq,seqName:rec.seqName,tier:rec.tier},d,{rev:rec.rev});toast(s.added(rec.name||t().sheets.unnamed));sel.closest('.aadd').innerHTML=''}catch(x){console.warn(x);toast(t().sheet.err)}}
 if(want!=null){const i=D.findIndex(a=>a.k===want);if(i>=shown)shown=i+1}
 draw();if(want!=null){const c=document.getElementById('art-'+want);if(c)c.scrollIntoView({block:'start'})}}
