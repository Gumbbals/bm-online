// Páginas leves carregadas só quando abertas: rolador avulso, referência rápida, glossário PT↔EN, erratas e versão do site.
// Também guarda as fichas abertas recentemente (para "Continuar de onde parei" no início), sem carregar o Firebase.
import {$,esc,L,t,toast,copy,pathName,sym} from './util.js';

const LS={get(k,d){try{const v=JSON.parse(localStorage.getItem(k)||'null');return v??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const T=()=>L==='pt'?PT:EN;

// ---------- fichas recentes ----------
const RKEY='bm-recent';
export function touchRecent(o){if(!o||!o.id)return;const r=LS.get(RKEY,[]).filter(x=>x&&x.id!==o.id);
 r.unshift({id:o.id,name:o.name||'',path:o.path||'',seq:o.seq??null,seqName:o.seqName||'',at:Date.now()});LS.set(RKEY,r.slice(0,6))}
export function dropRecent(id){LS.set(RKEY,LS.get(RKEY,[]).filter(x=>x&&x.id!==id))}
const ago=ms=>{const m=Math.round((Date.now()-ms)/6e4),s=T();if(m<1)return s.now;if(m<60)return s.min(m);const h=Math.round(m/60);if(h<24)return s.hour(h);return s.day(Math.round(h/24))};
// Bloco do início: continuar a última ficha, até três recentes e o rascunho da criação guiada.
export async function homeContinue(el){if(!el)return;const s=T();const rec=LS.get(RKEY,[]).filter(x=>x&&x.id).slice(0,3);
 let wiz=null;try{wiz=JSON.parse(localStorage.getItem('bm-wiz')||'null')}catch(e){}
 const wizOn=wiz&&wiz.d&&(wiz.step||0)>0&&(wiz.step||0)<8;
 const lr=LS.get('bm-lastread',null),lrOn=!!(lr&&lr.p&&lr.s!=null);
 const lrH=lrOn?`<p class="sm" style="margin-top:12px">${esc(s.readK)} <a href="#/compendio/caminhos/${encodeURIComponent(lr.p)}/${+lr.s}">${esc(pathName(lr.p))} · ${esc(s.seq(+lr.s))}</a></p>`:'';
 let nwH='';try{const E=await import('./eng.js'),ns=E.newsSince();if(ns.length){const tt=ns[0][1][L==='pt'?0:1];nwH=`<p class="sm nws" style="margin-top:12px"><b>${esc(L==='pt'?'Desde sua última visita:':'Since your last visit:')}</b> <a href="#/novidades">${esc(L==='pt'?(ns.length===1?'1 novidade':ns.length+' novidades'):(ns.length===1?'1 update':ns.length+' updates'))}</a>, ${esc(L==='pt'?'a mais recente':'the latest')}: ${esc(tt)}.</p>`}}catch(e){}
 let nx=null;try{const m=JSON.parse(localStorage.getItem('bm-next')||'{}')||{};nx=Object.entries(m).map(([id,v])=>({id,...v})).filter(v=>+v.t>Date.now()-3*36e5).sort((a,b)=>a.t-b.t)[0]||null}catch(e){}
 let nxH='';if(nx){let f='';try{f=new Date(nx.t).toLocaleString(L==='pt'?'pt-BR':'en-GB',{weekday:'long',day:'numeric',month:'long',hour:'2-digit',minute:'2-digit'})}catch(e){}
  if(f)nxH=`<p class="notice sm nxs" style="margin-top:12px"><b>${esc(s.nxK)}</b> <a href="#/campanha/${encodeURIComponent(nx.id)}">${esc(nx.n||s.nxC)}</a>: <time datetime="${new Date(nx.t).toISOString()}">${esc(f)}</time> <span class="muted">(${esc(s.nxZ)})</span></p>`}
 if(!rec.length&&!wizOn&&!lrOn&&!nxH&&!nwH){el.remove();return}
 if(!rec.length&&!wizOn){el.innerHTML=`<div class="contin"><div><div class="kick">${esc(s.contK)}</div>${nwH}${nxH}${lrH}</div></div>`;return}
 const card=x=>`<a class="rcard" href="#/ficha/${encodeURIComponent(x.id)}"><span class="sy" aria-hidden="true">${x.path?sym(x.path):''}</span><span><b>${esc(x.name||s.unnamed)}</b><span class="meta">${esc(x.path?pathName(x.path):'')}${x.seq!=null?` · ${esc(s.seq(x.seq))}`:''}</span><span class="muted sm">${esc(ago(x.at))}</span></span></a>`;
 el.innerHTML=`<div class="contin"><div><div class="kick">${esc(s.contK)}</div><h2 id="cont-h">${esc(rec.length?s.contT:s.wizT)}</h2>
  ${rec.length?`<a class="btn" href="#/ficha/${encodeURIComponent(rec[0].id)}">${esc(s.contB(rec[0].name||s.unnamed))}</a>`:''}
  ${wizOn?`<p class="notice sm" style="margin-top:12px">${esc(s.wizN(wiz.step+1,8))} <a href="#/criar">${esc(s.wizB)}</a></p>`:''}${nwH}${nxH}${lrH}</div>
  ${rec.length?`<div class="rgrid">${rec.map(card).join('')}</div>`:''}</div>`}

// ---------- atalhos: #/rolar e #/referencia levam às páginas que já existem no compêndio ----------
const goto=h=>async()=>{location.replace(h)};

// ---------- glossário PT↔EN (#/glossario) ----------
// Vem do dicionário oficial da ficha (sheet/i18n, chave N), o mesmo que traduz a ficha. Nada traduzido à mão aqui.
const SYS=[['Flaw','Defeito'],['Sealing','Selagem'],['Determination','Determinação'],['Sequence','Sequência'],['Pathway','Caminho'],['Beyonder Characteristic','Característica Beyonder'],['Acting','Atuação'],['Digestion','Digestão'],
 ['Loss of Control','Perda de Controle'],['Transgression Points','Pontos de Transgressão'],['Mythical Creature Form','Forma de Criatura Mítica'],['Authority','Autoridade'],['Sealed Artifact','Artefato Selado'],['Anchor','Âncora'],['Narrator','Narrador'],
 ['Spirituality','Espiritualidade'],['Integrity','Integridade'],['Catastrophic Failure','Falha Catastrófica'],['Suppress Pain','Suprimir Dor'],['Outer Deity','Divindade Exterior'],['Great Old One','Grande Antigo'],['Boon','Dádiva'],['Resemblance','Semelhança'],['Chimera','Quimera']];
const fold=x=>String(x).normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
async function glossary(el){const s=T();el.innerHTML=`<p class="empty"><span class="spin"></span> ${esc(t().load)}</p>`;
 let N={};try{N=(await fetch('data/i18n-ui.json').then(r=>r.json())).N||{}}catch(e){}
 const seen=new Set();const all=[];const add=(en,pt,grp)=>{const k=en+'|'+pt;if(seen.has(k)||!en||!pt)return;seen.add(k);all.push({en,pt,grp})};
 SYS.forEach(([en,pt])=>add(en,pt,'sys'));Object.entries(N).forEach(([en,pt])=>add(en,pt,/Pathway$/.test(en)?'path':'term'));
 el.innerHTML=`<div class="head"><div><div class="kick">${esc(s.refK)}</div><h1>${esc(s.gT)}</h1><p class="sub">${esc(s.gSub)}</p></div></div>
  <label class="fl" style="max-width:420px">${esc(s.gQ)} <input id="gq" type="search" placeholder="${esc(s.gPh)}" autocomplete="off"></label>
  <p class="muted sm" id="gn" aria-live="polite"></p><div class="tblw" tabindex="0" role="region" aria-label="${L==='pt'?'Tabela (role para os lados)':'Table (scroll sideways)'}"><table class="t lt gl"><thead><tr><th scope="col">${esc(L==='pt'?'Português':'Portuguese')}</th><th scope="col">${esc(L==='pt'?'Inglês':'English')}</th></tr></thead><tbody id="gb"></tbody></table></div>`;
 const draw=()=>{const q=fold($('#gq',el).value.trim());const r=q?all.filter(x=>fold(x.pt).includes(q)||fold(x.en).includes(q)):all;
  $('#gb',el).innerHTML=r.map(x=>`<tr${x.grp==='sys'?' class="sysr"':''}><td lang="pt-BR">${esc(x.pt)}</td><td lang="en">${esc(x.en)}</td></tr>`).join('')||`<tr><td colspan="2" class="muted">${esc(s.gNone)}</td></tr>`;
  $('#gn',el).textContent=s.gN(r.length)};
 $('#gq',el).oninput=draw;draw();
}

// ---------- perguntas frequentes (#/faq) ----------
// Respostas tiradas do que o autor respondeu nos fóruns do Discord e do funcionamento do site; no máximo 12.
async function faq(el,a){const s=T();el.innerHTML=`<p class="empty"><span class="spin"></span> ${esc(t().load)}</p>`;
 let Q=[];try{Q=await fetch('data/faq.json').then(r=>r.json())}catch(e){}const k=L==='pt'?'pt':'en';
 const open=(a&&a[0])||'';
 el.innerHTML=`<div class="head"><div><div class="kick">${esc(s.refK)}</div><h1>${esc(s.fT)}</h1><p class="sub">${esc(s.fSub)}</p></div><div class="row"><a class="btn ghost" href="discord/" data-discord>${esc(s.eDisc)}</a></div></div>
  <div class="faq">${Q.slice(0,12).map(x=>`<details class="panel" id="q-${esc(x.k)}"${open===x.k?' open':''}><summary><b>${esc(x[k][0])}</b></summary><p>${esc(x[k][1])}</p></details>`).join('')}</div>
  <p class="muted sm" style="margin-top:18px">${esc(s.fMore)} <a href="${L==='pt'?'https://drive.google.com/drive/folders/14tvmvbdsSpePdxOSkJDu_wP4640NIhvR':'https://drive.google.com/drive/folders/12HALw0CubtImksXOBylmzyX4vfVkLT8Q'}" target="_blank" rel="noopener">${esc(s.fBooks)}</a> (<a href="${L==='pt'?'https://drive.google.com/drive/folders/12HALw0CubtImksXOBylmzyX4vfVkLT8Q':'https://drive.google.com/drive/folders/14tvmvbdsSpePdxOSkJDu_wP4640NIhvR'}" target="_blank" rel="noopener">${L==='pt'?'English':'português'}</a>) · <a href="#/glossario">${esc(s.gT)}</a> · <a href="#/erratas">${esc(s.eT)}</a></p>`}

// ---------- erratas (#/erratas) ----------
async function errata(el){const s=T();el.innerHTML=`<p class="empty"><span class="spin"></span> ${esc(t().load)}</p>`;
 let E=[];try{E=await fetch('data/erratas.json',{cache:'no-cache'}).then(r=>r.json())}catch(e){}
 const k=L==='pt'?'pt':'en';
 el.innerHTML=`<div class="head"><div><div class="kick">${esc(s.refK)}</div><h1>${esc(s.eT)}</h1><p class="sub">${esc(s.eSub)}</p></div><div class="row"><a class="btn ghost" href="discord/" data-discord>${esc(s.eDisc)}</a><a class="btn ghost" href="#/novidades">${esc(s.eNews)}</a></div></div>
  ${E.map(x=>`<section class="panel err-e"><div class="kick">${esc(fmt(x.d))} · ${esc(x.st==='plan'?s.ePlan:s.eDone)}</div><h2>${esc(x[k].t)}</h2><ul>${x[k].i.map(i=>`<li>${esc(i)}</li>`).join('')}</ul></section>`).join('')||`<p class="muted">${esc(s.none)}</p>`}`}
const fmt=d=>{try{return new Date(d+'T12:00:00').toLocaleDateString(L==='pt'?'pt-BR':'en',{day:'numeric',month:'long',year:'numeric'})}catch(e){return d}};

// ---------- versão (#/versao) ----------
async function version(el){const s=T();let v='?',sz='?';
 try{const tx=await fetch('sw.js',{cache:'no-store'}).then(r=>r.text());v=(tx.match(/bm-v\d+/)||['?'])[0]}catch(e){}
 try{if(navigator.storage&&navigator.storage.estimate){const q=await navigator.storage.estimate();sz=(q.usage/1048576).toFixed(1)+' MB'}}catch(e){}
 const loc=(()=>{try{return Object.keys(localStorage).filter(k=>k.startsWith('bm')).reduce((t,k)=>t+(localStorage.getItem(k)||'').length,0)}catch(e){return 0}})();
 el.innerHTML=`<article class="prose"><div class="kick">B&amp;M Online</div><h1>${esc(s.vT)}</h1>
  <table class="t lt"><tbody><tr><th scope="row">${esc(s.vV)}</th><td><code>${esc(v)}</code></td></tr><tr><th scope="row">${esc(s.vC)}</th><td>${esc(sz)}</td></tr><tr><th scope="row">${esc(s.vL)}</th><td>${esc((loc/1024).toFixed(0))} KB</td></tr><tr><th scope="row">${esc(s.vN)}</th><td>${navigator.onLine?esc(s.on):esc(s.off)}</td></tr></tbody></table>
  <p><a class="btn ghost" href="#/novidades">${esc(s.eNews)}</a> <a class="btn ghost" href="#/erratas">${esc(s.eT)}</a></p></article>`
 import('./off.js').then(m=>{const d=document.createElement('section');d.className='panel';d.style.marginTop='16px';const ar=el.querySelector('article');if(ar){ar.append(d);m.mount(d)}}).catch(()=>{})}

// ---------- cópia de segurança diária das fichas deste aparelho (IndexedDB, guarda 7 dias) ----------
// Só as fichas locais (as da conta já ficam na nuvem). Guarda o estado da primeira visita do dia, para desfazer um erro feito hoje. Restaurar sempre cria fichas novas; nunca substitui nenhuma.
const BK_DB='bm-backup',BK_ST='days',BK_KEEP=7,SKEY='bm-site-sheets';
function bkdb(){return new Promise((res,rej)=>{if(!('indexedDB' in self))return rej(new Error('sem IndexedDB'));const r=indexedDB.open(BK_DB,1);r.onupgradeneeded=()=>{r.result.createObjectStore(BK_ST,{keyPath:'day'})};r.onsuccess=()=>res(r.result);r.onerror=()=>rej(r.error)})}
const tx=(db,mode,fn)=>new Promise((res,rej)=>{const t=db.transaction(BK_ST,mode),st=t.objectStore(BK_ST);let out;Promise.resolve(fn(st)).then(v=>out=v);t.oncomplete=()=>res(out);t.onerror=()=>rej(t.error)});
const req=r=>new Promise((res,rej)=>{r.onsuccess=()=>res(r.result);r.onerror=()=>rej(r.error)});
const today=()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
export async function autoBackup(){try{if(LS.get('bm-bk-day','')===today())return false;const raw=localStorage.getItem(SKEY);if(!raw)return false;const all=JSON.parse(raw);const live=Object.fromEntries(Object.entries(all).filter(([,o])=>o&&!o.trashed));if(!Object.keys(live).length)return false;
  const db=await bkdb();const day=today();
  await tx(db,'readwrite',async st=>{if(await req(st.get(day)))return;st.put({day,at:Date.now(),n:Object.keys(live).length,sheets:live});const keys=(await req(st.getAllKeys())).sort();for(const k of keys.slice(0,Math.max(0,keys.length-BK_KEEP)))st.delete(k)});
  db.close();LS.set('bm-bk-day',today());return true}catch(e){console.warn('backup',e);return false}}
export async function listBackups(){try{const db=await bkdb();const all=await tx(db,'readonly',st=>req(st.getAll()));db.close();return all.map(b=>({day:b.day,at:b.at,n:b.n})).sort((a,b)=>b.day.localeCompare(a.day))}catch(e){return []}}
export async function getBackup(day){const db=await bkdb();const b=await tx(db,'readonly',st=>req(st.get(day)));db.close();return b}
// tamanho usado pelas fichas no armazenamento do navegador (localStorage costuma ter ~5 MB)
export function storageUse(){try{const raw=localStorage.getItem(SKEY)||'';return {bytes:raw.length*2,limit:5*1024*1024}}catch(e){return {bytes:0,limit:5*1024*1024}}}
export async function backupPanel(el,createSheet,done){if(!el)return;const s=T();const B=await listBackups();
 const u=storageUse(),pct=Math.round(u.bytes/u.limit*100);
 const warn=pct>=80?`<div class="notice bad" role="status">${esc(s.bkFull(pct))}</div>`:'';
 if(!B.length&&!warn){el.innerHTML='';return}
 const fd=d=>{try{return new Date(d+'T12:00:00').toLocaleDateString(L==='pt'?'pt-BR':'en-GB',{day:'numeric',month:'short'})}catch(e){return d}};
 el.innerHTML=warn+(B.length?`<details class="panel bk"><summary><b>${esc(s.bkT)}</b> <span class="muted sm">· ${B.length}</span></summary><p class="sub sm">${esc(s.bkSub)}</p>
  ${B.map(b=>`<div class="row bkrow"><span class="sp">${esc(fd(b.day))} · ${esc(s.bkN(b.n))}</span><button class="btn ghost sm" type="button" data-bk="${esc(b.day)}">${esc(s.bkGo)}</button></div>`).join('')}</details>`:'');
 el.onclick=async e=>{const b=e.target.closest('[data-bk]');if(!b)return;b.disabled=true;try{const bk=await getBackup(b.dataset.bk);let n=0;
   for(const o of Object.values((bk&&bk.sheets)||{})){const d=Object.assign({},o.data||{});delete d._id;const nm=(o.name||d.name||s.unnamed)+s.bkSuf(fd(bk.day));d.name=nm;await createSheet({name:nm,path:o.path||d.path||'Fool',seq:o.seq??null,seqName:o.seqName||'',tier:o.tier||d.tier||'',sum:o.sum||{}},d);n++}
   toast(s.bkDone(n));done&&done()}catch(x){console.error(x);toast(t().sheet.err);b.disabled=false}}}

// ---------- guias (#/guia/<tema>): texto curto + as tabelas do Livro de Regras, achadas por capítulo e título em inglês ----------
const GUIDES={
 pocao:{t:['Como funciona uma poção','How a potion works'],d:['Digestão, ingestão e ritual: o caminho de uma Sequência à próxima, e o que acontece quando se pula uma etapa.','Digestion, ingestion and ritual: the road from one Sequence to the next, and what happens when a step is skipped.'],
  tabs:[[4,'Advancement and acting'],[4,'Spirituality and Integrity per Sequence'],[3,'Impure Potion'],[9,'Transgression Points and digestion']]},
 perda:{t:['Como funciona a Perda de Controle','How Loss of Control works'],d:['Quando se testa, como se calcula a dificuldade, os quatro degraus da Escada e o que segura o personagem: Âncoras e recuperação.','When to roll, how the difficulty is worked out, the four rungs of the Ladder and what holds the character together: Anchors and recovery.'],
  tabs:[[9,'When the roll is made'],[9,'The difficulty'],[9,'The four rungs'],[9,'Anchors',0],[9,'Anchors',1],[9,'Recovery']]},
 mestre:{t:['Para o Mestre','For the GM'],d:['Como conduzir a sessão com as tabelas do capítulo 10. No site, a campanha reúne as fichas da mesa ao vivo, o registro de rolagens, as fichas de ameaça, as notas, o aviso para os jogadores e a data da próxima sessão.','How to run the session with the tables from chapter 10. On the site, the campaign brings together the table\'s live sheets, the roll log, threat sheets, notes, the notice for players and the date of the next session.'],
  tabs:[[10,'The session cycle'],[10,'Tying the sheets to the plot'],[10,'Running interludes'],[10,'Rewards and consequences'],[10,'Closing arcs and the question of ascension']]},
 altas:{t:['Sequências altas na mesa','High Sequences at the table'],d:['O que muda quando os personagens chegam aos Semideuses e além: alcance dos poderes, Forma de Criatura Mítica, Autoridades e o ritmo de uma campanha de ascensão.','What changes when characters reach the Demigods and beyond: the reach of powers, Mythical Creature Form, Authorities and the pace of an ascension campaign.'],
  tabs:[[4,'Range scales'],[5,'Activation, duration and reversion'],[5,'Authorities'],[5,'Authority scope by Sequence'],[10,'Long ascension campaigns']]},
 ritual:{t:['Como se faz um ritual','How to perform a ritual'],d:['Os seis passos da magia ritualística, a quem se dirige o pedido, nomes honoríficos, sacrifício e como suspender um ritual longo.','The six steps of ritual magic, whom the request is addressed to, honorific names, sacrifice and how to suspend a long ritual.'],
  tabs:[[6,'The six steps'],[6,'The target of the ritual'],[6,'Honorific names'],[6,'Sacrifice'],[6,'Suspending a ritual']]},
 artefatos:{t:['Características e Artefatos Selados','Characteristics and Sealed Artifacts'],d:['O que sobra de um Beyonder quando ele morre, como isso vira um Artefato Selado, os graus de perigo e a anatomia de cada artefato: Efeito, Defeito e Protocolo.','What remains of a Beyonder after death, how it becomes a Sealed Artifact, the grades of danger and the anatomy of each artifact: Effect, Flaw and Protocol.'],
  tabs:[[6,'Law of Indestructibility'],[7,'Mystical items and Sealed Artifacts'],[7,'Sealed Artifacts: origin'],[7,'Grades of danger'],[7,'Anatomy: Effect, Flaw, and Protocol',0],[7,'Anatomy: Effect, Flaw, and Protocol',1]]},
 mundo:{t:['Mundo e facções','The world and its factions'],d:['A premissa do gênero, os palcos do mundo, as facções como aliadas e como ameaça, e como escolher o patamar de poder da campanha.','The premise of the genre, the stages of the world, factions as allies and as threats, and how to choose the campaign\'s power tier.'],
  tabs:[[10,'The premise of the genre'],[10,'The stages of the world'],[10,'Factions as allies and as threats'],[10,'Choosing the power tier']]},
 ameacas:{t:['Montando ameaças','Building threats'],d:['O método de blocos, arquétipos prontos, Beyonders descontrolados, criaturas grandes, como calibrar a dificuldade e ameaças que não são combate.','The block method, ready-made archetypes, out-of-control Beyonders, large creatures, calibrating difficulty and threats that are not combat.'],
  tabs:[[10,'The block method',0],[10,'The block method',1],[10,'Ready-made archetypes'],[10,'Generating out-of-control Beyonders'],[10,'Large, huge, and colossal creatures'],[10,'Calibrating difficulty'],[10,'Non-combat threats'],[10,'Weaknesses and protocols']]},
 seguranca:{t:['Segurança de mesa','Table safety'],d:['Horror cósmico pede combinados claros. A tabela do livro resume as ferramentas; para aprofundar, o TTRPG Safety Toolkit reúne as mais usadas (cartão X, linhas e véus, sessão zero), de graça e em inglês.','Cosmic horror needs clear agreements. The book table sums up the tools; to go further, the TTRPG Safety Toolkit gathers the most used ones (X-card, lines and veils, session zero), free and in English.'],
  tabs:[[10,'Table safety']],ext:['https://ttrpgsafetytoolkit.com/','TTRPG Safety Toolkit']},
 primeiro:{t:['Seu primeiro Mestre','Your first time as GM'],d:['Uma sessão pronta para começar: o ciclo da sessão e o Cenário 1 do Livro de Regras, “O Expediente de Tingen”. No site, crie a campanha de exemplo para treinar o painel e use os personagens prontos para uma one-shot.','A ready session to start with: the session cycle and the Rulebook’s Setting 1, “Office Hours in Tingen”. On the site, create the example campaign to practice with the panel and use the ready-made characters for a one-shot.'],
  tabs:[[10,'The session cycle'],[10,'Ready-made settings',0],[10,'Ready-made settings',1],[10,'Table safety']]},
 troca:{t:['Troca de caminho','Switching Pathways'],d:['Pela Permutabilidade, um Beyonder troca para um Caminho vizinho compatível a partir da Sequência 4, mantendo os poderes já ganhos. O grupo do Senhor dos Mistérios (Tolo, Porta, Erro) só troca a partir da Sequência 3. Os vizinhos de cada Caminho aparecem na página dele no compêndio.','Through Permutability, a Beyonder switches to a compatible neighboring Pathway from Sequence 4 on, keeping the powers already gained. The Lord of Mysteries group (Fool, Door, Error) only switches from Sequence 3. Each Pathway\'s neighbors are listed on its compendium page.'],
  tabs:[[6,'Laws of the Divine']]}};
async function guide(el,a){const k=(a&&a[0])||'',i=L==='pt'?0:1,s=T();
 if(!GUIDES[k]){el.innerHTML=`<div class="head"><div><div class="kick">${esc(s.refK)}</div><h1>${esc(s.gdT)}</h1><p class="sub">${esc(s.gdSub)}</p></div></div><div class="grid">${Object.entries(GUIDES).map(([kk,g])=>`<a class="panel gcard" href="#/guia/${kk}"><h2 class="h3">${esc(g.t[i])}</h2><p class="sub sm">${esc(g.d[i])}</p></a>`).join('')}<a class="panel gcard" href="#/avancar"><h2 class="h3">${esc(L==='pt'?'Como avançar de Sequência':'How to advance a Sequence')}</h2><p class="sub sm">${esc(L==='pt'?'Cinco passos, da Digestão à poção nova.':'Five steps, from Digestion to the new potion.')}</p></a><a class="panel gcard" href="#/treino"><h2 class="h3">${esc(L==='pt'?'Treino de regras':'Rules practice')}</h2><p class="sub sm">${esc(L==='pt'?'Dez perguntas com a explicação de cada resposta.':'Ten questions with the explanation of each answer.')}</p></a></div>`;return}
 const g=GUIDES[k];el.innerHTML=`<p class="empty"><span class="spin"></span> ${esc(t().load)}</p>`;
 let D=[],E=[];try{[D,E]=await Promise.all([fetch('data/tables-'+(L==='pt'?'pt':'en')+'.json').then(r=>r.json()),fetch('data/tables-en.json').then(r=>r.json())])}catch(e){el.innerHTML=`<p class="notice bad">${esc(t().loadErr)}</p>`;return}
 const find=(c,ti,nth=0)=>{let n=0;for(let j=0;j<E.length;j++)if(E[j].c===c&&E[j].t===ti){if(n===nth)return j;n++}return -1};
 const tbl=r=>`<div class="tw" tabindex="0" role="region" aria-label="${L==='pt'?'Tabela (role para os lados)':'Table (scroll sideways)'}"><table class="t lt"><thead><tr>${r[0].map(h=>`<th scope="col">${esc(h)}</th>`).join('')}</tr></thead><tbody>${r.slice(1).map(row=>`<tr>${row.map((v,j)=>j===0?`<th scope="row">${esc(v)}</th>`:`<td>${esc(v)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
 const parts=g.tabs.map(([c,ti,nth])=>{const j=find(c,ti,nth||0);if(j<0)return '';const d=D[j];return `<section class="panel gsec"><h2>${esc(d.t||d.s)}</h2><p class="cite">${esc(s.gdBook)}, ${esc(s.gdCh)} ${d.c} · ${esc(d.s)}</p>${d.n?`<p class="sub sm">${esc(d.n)}</p>`:''}${tbl(d.r)}</section>`}).join('');
 el.innerHTML=`<div class="head"><div><div class="kick"><a href="#/guia">${esc(s.gdT)}</a></div><h1>${esc(g.t[i])}</h1><p class="sub">${esc(g.d[i])}</p><p class="muted sm rtime">${(()=>{const w=parts.replace(/<[^>]+>/g,' ').split(/\s+/).filter(Boolean).length,m=Math.max(1,Math.round(w/200));return L==='pt'?`Cerca de ${m} min de leitura`:`About ${m} min to read`})()}</p></div></div>${parts}
  ${g.ext?`<p style="margin-top:14px"><a class="btn ghost sm" href="${esc(g.ext[0])}" target="_blank" rel="noopener">${esc(g.ext[1])} ↗</a></p>`:''}<p class="muted sm" style="margin-top:18px">${esc(s.gdMore)} <a href="#/compendio/tabelas">${esc(s.gdAll)}</a> · <a href="#/faq">FAQ</a></p>`}

export const routes={parceiros:async(el,a,c)=>(await import('./info.js')).partners(el,a,c),termos:async(el,a,c)=>(await import('./info.js')).terms(el,a,c),avancar:async(el,a,c)=>(await import('./info.js')).advance(el,a,c),acessibilidade:async(el,a,c)=>(await import('./info.js')).a11y(el,a,c),roteiro:async(el,a,c)=>(await import('./info.js')).roadmap(el,a,c),treino:async(el,a,c)=>(await import('./quiz.js')).view(el,a,c),guia:guide,rolar:goto('#/compendio/rolador'),referencia:goto('#/compendio/escudo'),glossario:glossary,faq,erratas:errata,versao:version};

const PT={nxK:'Sua próxima sessão:',nxC:'Campanha',nxZ:'horário deste aparelho',readK:'Continuar lendo o compêndio:',gdT:'Guias',gdSub:'Explicações curtas, cada uma com as tabelas do Livro de Regras que regem o assunto.',gdBook:'Livro de Regras',gdCh:'Cap.',gdMore:'As regras completas estão no Livro de Regras.',gdAll:'Todas as tabelas',bkT:'Cópias de segurança deste aparelho',bkSub:'Uma cópia por dia das fichas guardadas neste navegador, dos últimos 7 dias. Restaurar cria fichas novas, com a data no nome; nenhuma ficha atual é substituída.',bkN:n=>n===1?'1 ficha':`${n} fichas`,bkGo:'Restaurar como cópias',bkSuf:d=>` (cópia de ${d})`,bkDone:n=>n===1?'1 ficha restaurada como cópia.':`${n} fichas restauradas como cópias.`,bkFull:p=>`As fichas já ocupam cerca de ${p}% do espaço que este navegador dá ao site. Exporte todas para um arquivo ou envie para a sua conta antes que ele encha.`,now:'agora mesmo',min:m=>`há ${m} min`,hour:h=>`há ${h} h`,day:d=>d===1?'ontem':`há ${d} dias`,unnamed:'Sem nome',seq:n=>`Sequência ${n}`,
 contK:'Bem-vindo de volta',contT:'Continue de onde parou',wizT:'Sua criação está esperando',contB:n=>`Abrir ${n}`,wizN:(a,b)=>`Você parou no passo ${a} de ${b} da criação guiada.`,wizB:'Continuar a criação',
 refK:'Consulta',none:'Nada por aqui ainda.',
 gT:'Glossário PT↔EN',gSub:'Os termos oficiais do sistema e da tradução, nos dois idiomas. Os nomes vêm do mesmo dicionário que traduz a ficha.',gQ:'Buscar em português ou inglês',gPh:'ex.: Seer, Vidente, Flaw',gNone:'Nenhum termo encontrado.',gN:n=>`${n} ${n===1?'termo':'termos'}`,
 fT:'Perguntas frequentes',fSub:'As dúvidas que mais aparecem no Discord, respondidas como o autor respondeu lá.',fMore:'Não achou a resposta? Pergunte no fórum de dúvidas do Discord.',fBooks:'Livros em PDF',
 eT:'Erratas',eSub:'As correções dos livros, na mesma ordem do canal de Erratas do Discord. O que já está nos PDFs e o que vem na próxima revisão.',eDisc:'Canal no Discord',eNews:'Novidades do site',ePlan:'Planejada',eDone:'Já nos PDFs',
 vT:'Versão do site',vV:'Versão publicada',vC:'Espaço usado no aparelho',vL:'Dados do B&M neste navegador',vN:'Conexão',on:'online',off:'sem internet'};
const EN={nxK:'Your next session:',nxC:'Campaign',nxZ:'this device\'s time',readK:'Continue reading the compendium:',gdT:'Guides',gdSub:'Short explanations, each with the Rulebook tables that govern the topic.',gdBook:'Rulebook',gdCh:'Ch.',gdMore:'The full rules are in the Rulebook.',gdAll:'All tables',bkT:'Backups on this device',bkSub:'One copy a day of the sheets kept in this browser, for the last 7 days. Restoring creates new sheets with the date in the name; no current sheet is replaced.',bkN:n=>n===1?'1 sheet':`${n} sheets`,bkGo:'Restore as copies',bkSuf:d=>` (copy from ${d})`,bkDone:n=>n===1?'1 sheet restored as a copy.':`${n} sheets restored as copies.`,bkFull:p=>`Sheets already use about ${p}% of the space this browser gives the site. Export them all to a file or send them to your account before it fills up.`,now:'just now',min:m=>`${m} min ago`,hour:h=>`${h} h ago`,day:d=>d===1?'yesterday':`${d} days ago`,unnamed:'Unnamed',seq:n=>`Sequence ${n}`,
 contK:'Welcome back',contT:'Pick up where you left off',wizT:'Your character is waiting',contB:n=>`Open ${n}`,wizN:(a,b)=>`You stopped at step ${a} of ${b} of guided creation.`,wizB:'Continue creating',
 refK:'Reference',none:'Nothing here yet.',
 gT:'PT↔EN glossary',gSub:'The official terms of the system and the translation, in both languages. Names come from the same dictionary that translates the sheet.',gQ:'Search in Portuguese or English',gPh:'e.g. Seer, Vidente, Flaw',gNone:'No terms found.',gN:n=>`${n} ${n===1?'term':'terms'}`,
 fT:'Frequently asked questions',fSub:'The questions that come up most on Discord, answered the way the author answered them there.',fMore:'Didn’t find it? Ask in the Discord questions forum.',fBooks:'PDF books',
 eT:'Errata',eSub:'The book corrections, in the same order as the Discord Errata channel. What is already in the PDFs and what comes in the next revision.',eDisc:'Discord channel',eNews:'Site news',ePlan:'Planned',eDone:'In the PDFs',
 vT:'Site version',vV:'Published version',vC:'Space used on this device',vL:'B&M data in this browser',vN:'Connection',on:'online',off:'offline'};
