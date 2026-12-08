import {$,esc,L,t,core,caminhos,caminhosIdx,caminho,gerador,sym,copy,toast,pathName} from './util.js';
import {loadTr} from './tr.js';
import {compare,read as markRead,e as et,prof} from './eng.js';
const bev=(k,o={})=>dispatchEvent(new CustomEvent('bm-ev',{detail:Object.assign({k},o)}));
import {pathArt,artCredit,ARTKEY} from './x.js';

const TP={9:6,8:6,7:7,6:7,5:8,4:8,3:9,2:9,1:10,0:10},TC={9:6,8:6,7:7,6:8,5:9,4:10,3:10,2:10,1:10,0:10},TS={9:5,8:6,7:6,6:7,5:7,4:8,3:8,2:8,1:8,0:8};
const TG=n=>5+Math.floor((10-n)/5);
const tetos=(p,n)=>[(p.perfil==='Corpóreo'?TC:TP)[n],TS[n],TG(n)];
const pn=p=>L==='pt'?p.pt:p.en;
const ATN={Strength:'Força',Dexterity:'Destreza',Stamina:'Vigor',Presence:'Presença',Manipulation:'Manipulação',Appearance:'Aparência',Perception:'Percepção',Intelligence:'Inteligência',Wisdom:'Sabedoria'};
const acTxt=sq=>Object.entries(sq.ac||{}).map(([a,v])=>`${L==='pt'?ATN[a]:a} ${v}`).join(' · ');
const hist=[];
const X=()=>L==='pt'?{cards:'Cartas',rd:'Leitura',fo:'Modo leitura',se:'Sépia',fsm:'Diminuir o texto',fsp:'Aumentar o texto',lh:'Linhas espaçadas',lnk:'Copiar link desta habilidade',lnkOk:'Link copiado. Cole no Discord para mostrar este poder.',fav:'Favoritas',favAdd:'Favoritar',favRm:'Tirar das favoritas',favNone:'Nenhuma habilidade favoritada ainda. Toque na estrela de uma habilidade para guardá-la aqui.',favLocal:'As favoritas ficam guardadas neste navegador.',
  cardsSub:'Os 22 Caminhos. Toque numa carta para virar.',flip:'Virar carta',back:'Voltar',open:'Abrir',from:'Começa como',to:'Termina como',abil:'habilidades',vlad:'A escada',vladSub:'Do topo (Sequência 0) à base (Sequência 9). Toque num degrau para abrir as habilidades.',seen:'já lida',
  up:'Mover para cima',down:'Mover para baixo',drag:'Arraste para reordenar os painéis. A ordem fica guardada neste navegador.',reset:'Restaurar ordem'}
 :{cards:'Cards',rd:'Reading',fo:'Reading mode',se:'Sepia',fsm:'Smaller text',fsp:'Larger text',lh:'Wider line spacing',lnk:'Copy a link to this ability',lnkOk:'Link copied. Paste it on Discord to show this power.',fav:'Favorites',favAdd:'Add to favorites',favRm:'Remove from favorites',favNone:'No favorite abilities yet. Tap the star on an ability to keep it here.',favLocal:'Favorites are kept in this browser.',
  cardsSub:'The 22 Pathways. Tap a card to flip it.',flip:'Flip card',back:'Back',open:'Open',from:'Starts as',to:'Ends as',abil:'abilities',vlad:'The ladder',vladSub:'From the top (Sequence 0) to the base (Sequence 9). Tap a rung to open its abilities.',seen:'already read',
  up:'Move up',down:'Move down',drag:'Drag to reorder the panels. The order is kept in this browser.',reset:'Reset order'};
const LS={get(k,d){try{const v=JSON.parse(localStorage.getItem(k)||'null');return v??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const LNK='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>';
const STAR='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 3.6l2.6 5.4 5.9.8-4.3 4.1 1 5.9L12 17l-5.2 2.8 1-5.9L3.5 9.8l5.9-.8z" fill="var(--f,none)" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>';

// ---------- Poção e ritual da Sequência (fonte: data/fd.json, a mesma da ficha; Volumes I e II) ----------
let _fd=null;const fdata=()=>_fd||(_fd=fetch('data/fd.json').then(r=>r.json()).catch(e=>{_fd=null;throw e}));
async function potion(el,path,n,tok,nm=()=>null){if(!el)return;const me=path+'|'+n;el.dataset.pot=me;const stale=()=>!el.isConnected||el.dataset.pot!==me;let F;try{F=await fdata()}catch(e){return}if(stale())return;
 const f=(F.F[path]||{})[n],r=(F.R[path]||{})[n],g=(F.G||[]).find(x=>x[2].includes(path));if(!f&&!r&&!g)return;
 let tr=x=>x;if(L==='pt'){try{tr=await loadTr()}catch(e){}}if(stale())return;
 el.querySelector('.grpn')?.remove();
 if(g){const G=L==='pt'?{h:'Grupo do Caminho',others:'Caminhos vizinhos',alone:'Único Caminho do grupo: não há vizinho para trocar.',rule:st=>`Permutabilidade: da Sequência ${st} em diante, dá para trocar para um Caminho vizinho compatível, mantendo os poderes já ganhos (Livro de Regras, Cap. 6).`}
   :{h:'Pathway group',others:'Neighboring Pathways',alone:'Only Pathway in its group: no neighbor to switch to.',rule:st=>`Permutability: from Sequence ${st} on, a Beyonder can switch to a compatible neighboring Pathway and keep the powers already gained (Rulebook, Ch. 6).`};
  const st=g[2].includes('Fool')?3:4,nb=g[2].filter(k=>k!==path).map(k=>{const v=nm(k);return v==null?esc(k):`<a href="#/compendio/caminhos/${encodeURIComponent(k)}">${esc(v)}</a>`});
  const gd=document.createElement('div');gd.className='grpn';
  gd.innerHTML=`<h3>${esc(G.h)}</h3><p>${esc(tr(g[0]))} · ${esc(tr(g[1]))}</p>${nb.length?`<p><span class="muted sm">${esc(G.others)}:</span> ${nb.join(', ')}</p><p class="sub sm">${esc(G.rule(st))}</p>`:`<p class="sub sm">${esc(G.alone)}</p>`}`;
  el.appendChild(gd)}
 if(!f&&!r){el.querySelector('.potn')?.remove();return}
 const P=L==='pt'?{h:'Poção e avanço',sp:'Fórmula, ingredientes e ritual ficam fechados para quem prefere descobrir em jogo.',act:'Método de atuação',noact:'A obra não dá regra de atuação: atue o papel que o nome descreve (Livro de Regras, Cap. 4).',m:'Ingredientes principais',sup:'Ingredientes suplementares',rit:'Ritual de avanço',src:'Volumes I e II, fórmula de cada Sequência. Ingredientes e rituais seguem a obra.',rep:'Relatar erro deste Caminho'}
  :{h:'Potion and advancement',sp:'Formula, ingredients and ritual stay closed for anyone who would rather discover them in play.',act:'Acting method',noact:'The canon gives no acting rule: act out the role its name describes (Rulebook, Ch. 4).',m:'Main ingredients',sup:'Supplementary ingredients',rit:'Advancement ritual',src:'Volumes I and II, each Sequence’s formula. Ingredients and rituals follow the novels.',rep:'Report an error in this Pathway'};
 const list=v=>v.split('; ').map(x=>esc(tr(x))).join('; ');const row=(dt,dd)=>`<div class="full"><dt>${esc(dt)}</dt><dd>${dd}</dd></div>`;
 el.querySelector('.potn')?.remove();const d=document.createElement('details');d.className='potn';
 d.innerHTML=`<summary><b>${esc(P.h)}</b></summary><p class="sub sm">${esc(P.sp)}</p><dl>${f&&f.a?row(P.act,f.a==='—'?esc(P.noact):esc(tr(f.a))):''}${f&&f.m?row(P.m,list(f.m)):''}${f&&f.s?row(P.sup,list(f.s)):''}${r?row(P.rit,esc(tr(r))):''}</dl>
  <p class="sub sm">${esc(P.src)} <a href="discord/" data-discord>${esc(P.rep)}</a></p>`;el.appendChild(d)}

// ---------- Tabelas: todas as tabelas do Livro de Regras, por capítulo, com busca ----------
const TB=()=>L==='pt'?{tab:'Tabelas',roll:n=>`Rolar 1d${n}`,rolled:(n,t)=>`Saiu ${n}${t?': '+t:''}`,sub:'Todas as tabelas do Livro de Regras num lugar só, na ordem dos capítulos. Busque por qualquer palavra de dentro da tabela.',q:'Buscar nas tabelas (ex.: dificuldade, dano, Recursos)…',all:'Todos os capítulos',ch:'Cap.',book:'Livro de Regras',n:(a,b)=>`${a} de ${b} tabelas`,none:'Nenhuma tabela com esse termo.',open:'Abrir todas',close:'Fechar todas'}
 :{tab:'Tables',roll:n=>`Roll 1d${n}`,rolled:(n,t)=>`Rolled ${n}${t?': '+t:''}`,sub:'Every table in the Rulebook in one place, in chapter order. Search for any word inside a table.',q:'Search the tables (e.g. difficulty, damage, Resources)…',all:'All chapters',ch:'Ch.',book:'Rulebook',n:(a,b)=>`${a} of ${b} tables`,none:'No table matches that term.',open:'Open all',close:'Close all'};
const TBC={};
async function tables(box,arg){const x=TB();bev('tables');
 const D=TBC[L]||(TBC[L]=await (await fetch('data/tables-'+(L==='pt'?'pt':'en')+'.json')).json());
 const chs=[...new Map(D.map(d=>[d.c,d.cn])).entries()];
 const norm=s=>s.normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
 const IDX=D.map(d=>norm([d.cn,d.s,d.t,d.n||'',...d.r.flat()].join(' ')));
 box.innerHTML=`<p class="sub">${esc(x.sub)}</p><div class="row tbf"><input type="search" id="tq" class="sp" placeholder="${esc(x.q)}" aria-label="${esc(x.q)}"><select id="tc" aria-label="${esc(x.all)}"><option value="">${esc(x.all)}</option>${chs.map(([n,cn])=>`<option value="${n}">${esc(x.ch)} ${n} · ${esc(cn)}</option>`).join('')}</select><button class="btn ghost sm" type="button" id="topen">${esc(x.open)}</button></div><p class="muted sm" id="tn" aria-live="polite"></p><div id="tl"></div>`;
 const tl=$('#tl',box),tn=$('#tn',box),q=$('#tq',box),cs=$('#tc',box);
 // Tabelas de sorteio (cabeçalho 1d10/D10): botão que rola e marca a linha. Faixas como "9–10", "1 a 2", "1 to 2".
 const die=r=>{return /^\s*1?d10\s*$/i.test(String(r[0][0]))?10:0};
 const rng=v=>{const m=String(v).match(/^\s*(\d+)(?:\s*(?:–|-|a|to)\s*(\d+))?\s*$/);return m?[+m[1],+(m[2]||m[1])]:null};
 const tbl=(r,i)=>{const dd=die(r);return `<div class="tw" tabindex="0" role="region" aria-label="${L==='pt'?'Tabela (role para os lados)':'Table (scroll sideways)'}">${dd?`<div class="row tbroll"><button class="btn sm" type="button" data-troll="${i}">${esc(x.roll(dd))}</button><span class="sm" aria-live="polite" id="trr${i}"></span></div>`:''}<table class="t lt"><thead><tr>${r[0].map(h=>`<th scope="col">${esc(h)}</th>`).join('')}</tr></thead><tbody>${r.slice(1).map(row=>`<tr>${row.map((v,j)=>j===0?`<th scope="row">${esc(v)}</th>`:`<td>${esc(v)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`};
 const draw=()=>{const k=norm(q.value.trim()),cf=cs.value;let last=0,h='',n=0;
  D.forEach((d,i)=>{if(cf&&String(d.c)!==cf)return;if(k&&!k.split(/\s+/).every(w=>IDX[i].includes(w)))return;n++;
   if(d.c!==last){if(last)h+='</section>';h+=`<section class="tbch"><h3>${esc(x.ch)} ${d.c} · ${esc(d.cn)}</h3>`;last=d.c}
   h+=`<details class="panel tbx" data-i="${i}" ${k?'open':''}><summary><b>${esc(d.t||d.s)}</b> <span class="muted sm">· ${esc(d.s)}</span></summary><p class="cite">${esc(x.book)}, ${esc(x.ch.toLowerCase())} ${d.c} · ${esc(d.s)}</p>${d.n?`<p class="sub sm">${esc(d.n)}</p>`:''}${k?tbl(d.r,i):''}</details>`});
  if(last)h+='</section>';tl.innerHTML=n?h:`<p class="empty">${esc(x.none)}</p>`;tn.textContent=x.n(n,D.length)};
 tl.addEventListener('toggle',e=>{const d=e.target;if(d.tagName==='DETAILS'&&d.open&&!d.querySelector('table'))d.insertAdjacentHTML('beforeend',tbl(D[+d.dataset.i].r,+d.dataset.i))},true);
 tl.addEventListener('click',e=>{const b=e.target.closest('[data-troll]');if(!b)return;const i=+b.dataset.troll,r=D[i].r,dd=die(r),n=d10s(1)[0];
  const rows=[...b.closest('.tw').querySelectorAll('tbody tr')];rows.forEach(t=>t.classList.remove('hitr'));
  const k=r.slice(1).findIndex(row=>{const g=rng(row[0]);return g&&n>=g[0]&&n<=g[1]});if(k>=0){rows[k].classList.add('hitr');rows[k].scrollIntoView({block:'nearest'})}
  $('#trr'+i,box).textContent=x.rolled(n,k>=0?r[k+1].slice(1).join(' · '):'')});
 let tm;q.oninput=()=>{clearTimeout(tm);tm=setTimeout(draw,150)};cs.onchange=draw;
 $('#topen',box).onclick=e=>{const ds=[...tl.querySelectorAll('details')];const op=!ds.every(d=>d.open);ds.forEach(d=>d.open=op);e.currentTarget.textContent=op?x.close:x.open};
 if(arg&&/^\d+$/.test(arg))cs.value=arg;draw();
}

// Trilha: itens [rótulo, link]; o último é a página atual.
function crumb(it){return `<ol>${it.map(([l,h],i)=>i===it.length-1?`<li><span aria-current="page">${esc(l)}</span></li>`:`<li><a href="${esc(h)}">${esc(l)}</a></li>`).join('')}</ol>`}
export async function viewCompendium(el,[tab='caminhos',arg,arg2,arg3],c){const s=t().comp;
 const tabs=Object.entries(Object.assign({livros:L==='pt'?'Por livro':'By book',regras:L==='pt'?'Livro de Regras':'Rulebook',vol3:L==='pt'?'Volume III: regras':'Volume III: rules',caminhos:s.tabs.caminhos,tabelas:TB().tab,cartas:X().cards},s.tabs,{comparar:et().cmpTab,artefatos:L==='pt'?'Artefatos':'Artifacts',naopadrao:L==='pt'?'Não padrão':'Non-standard'})).map(([k,v])=>`<a href="#/compendio/${k}" ${k===tab?'aria-current="page"':''}>${esc(v)}</a>`).join('');
 const tabN=Object.assign({livros:L==='pt'?'Por livro':'By book',regras:L==='pt'?'Livro de Regras':'Rulebook',vol3:L==='pt'?'Volume III: regras':'Volume III: rules',cartas:X().cards,comparar:et().cmpTab,tabelas:TB().tab,artefatos:L==='pt'?'Artefatos':'Artifacts',naopadrao:L==='pt'?'Não padrão':'Non-standard'},s.tabs)[tab]||s.tabs.caminhos;
 el.innerHTML=`<div class="head"><div><nav class="crumb" id="crumb" aria-label="${esc(L==='pt'?'Você está em':'You are here')}">${crumb([[s.title,'#/compendio'],[tabN,'#/compendio/'+tab]])}</nav><h1>${esc(s.title)}</h1><p class="sub">${esc(s.sub)}</p></div><a class="btn ghost sm help" href="#/guia" aria-label="${esc(L==='pt'?'Ajuda desta tela':'Help for this screen')}" title="${esc(L==='pt'?'Ajuda desta tela':'Help for this screen')}">?</a></div><nav class="tabs2" aria-label="${esc(s.title)}">${tabs}</nav><h2 class="sr">${esc(Object.assign({cartas:X().cards,comparar:et().cmpTab,tabelas:TB().tab},s.tabs)[tab]||s.tabs.caminhos)}</h2><div id="cb"><p class="empty"><span class="spin"></span> ${esc(t().load)}</p></div>`;
 const box=$('#cb',el);
 const f=({livros:books,regras:async(b,a,c,a2)=>(await import('./rb.js')).view(b,a,c,a2),vol3:async(b,a,c,a2)=>(await import('./rb.js')).view(b,a,c,a2,'v3'),naopadrao:async(b,a)=>(await import('./np.js')).view(b,a),artefatos:async(b,a)=>(await import('./art.js')).view(b,a),tabelas:tables,caminhos:explorer,escada:ladder,arquetipos:archetypes,rolador:roller,gerador:generator,escudo:screen,comparar:compare,cartas:cards}[tab]||explorer);
 try{await f(box,arg,c,arg2,arg3)}catch(e){console.error(e);box.innerHTML=`<p class="notice bad">${esc(t().loadErr)}</p>`}
}

// Item 31: o compêndio separado por livro, para o jogador saber onde cada coisa está.
async function books(box){const pt=L==='pt';let D=[],P=[];try{D=await caminhosIdx();P=(await core()).S.P}catch(e){}
 const pl=v=>D.map((p,i)=>[p,i]).filter(([p])=>p.vol===v).map(([p,i])=>`<li><a href="#/compendio/caminhos/${encodeURIComponent((P[i]||[])[0]||'')}">${esc(pn(p))}</a></li>`).join('');
 const B=[[pt?'Livro de Regras':'Rulebook',pt?'As regras que valem para todo Caminho: testes, combate, misticismo, Estabilidade, equipamento, Arquétipos.':'The rules for every pathway: rolls, combat, mysticism, Stability, equipment, Archetypes.',
   `<li><a href="#/compendio/regras/1">${pt?'Ler o Livro de Regras, capítulo por capítulo':'Read the Rulebook, chapter by chapter'}</a></li><li><a href="#/compendio/tabelas">${esc(TB().tab)}</a></li><li><a href="#/compendio/escada">${esc(t().comp.tabs.escada)}</a></li><li><a href="#/compendio/arquetipos">${esc(t().comp.tabs.arquetipos)}</a></li><li><a href="#/referencia">${pt?'Referência rápida':'Quick reference'}</a></li><li><a href="#/glossario">${pt?'Glossário':'Glossary'}</a></li>`],
  ['Volume I',pt?'Caminhos do Divino, primeira metade, com Sequências e habilidades.':'Pathways of the Divine, first half, with Sequences and abilities.',pl('v1')],
  ['Volume II',pt?'Caminhos do Divino, segunda metade.':'Pathways of the Divine, second half.',pl('v2')],
  ['Volume III',pt?'Artefatos Selados e itens místicos.':'Sealed Artifacts and mystical items.',`<li><a href="#/compendio/vol3/3">${pt?'Regras: o que é, criação, uso e contenção':'Rules: what it is, creation, use and containment'}</a></li><li><a href="#/compendio/artefatos">${pt?'Catálogo de Artefatos':'Artifact catalog'}</a></li><li><a href="#/compendio/gerador">${esc(t().comp.tabs.gerador)}</a></li>`],
  ['Volume IV',pt?'Caminhos não padrão, ligados às Divindades Exteriores. Conteúdo avançado.':'Non-standard pathways, tied to the Outer Deities. Advanced content.',`<li><a href="#/compendio/naopadrao">${pt?'Abrir o Volume IV':'Open Volume IV'}</a></li>`]];
 // Item 958: trilha de leitura por papel, apontando para os capítulos que já estão no site
 const ch=(n,t)=>`<a href="#/compendio/regras/${n}">${pt?'Cap.':'Ch.'} ${n}${t?' · '+esc(t):''}</a>`,v3=`<a href="#/compendio/vol3/3">${pt?'Volume III':'Volume III'}</a>`,v4=`<a href="#/compendio/naopadrao">${pt?'Volume IV':'Volume IV'}</a>`;
 const TR=pt?[['Jogador','Para criar e jogar o primeiro Beyonder.',[ch(1,'O mundo'),ch(2,'Regras fundamentais'),ch(3,'Criação de personagem'),ch(4,'Caminho e Sequência'),'o seu Caminho no Volume I ou II',ch(9,'Estabilidade')]],
  ['Mestre','Para narrar uma campanha.',[ch(2),ch(5,'Efeitos Beyonder'),ch(6,'Misticismo'),ch(8,'Combate'),ch(9),ch(10,'Guia do Narrador'),v3]],
  ['Quem cria homebrew','Para criar Caminhos, habilidades e itens que conversem com o sistema.',[ch(4),ch(5),ch(7,'Equipamentos e itens místicos'),ch(11,'Apêndice A · Classificação de regras'),v3,v4]]]
 :[['Player','To build and play your first Beyonder.',[ch(1,'The world'),ch(2,'Core rules'),ch(3,'Character creation'),ch(4,'Pathway and Sequence'),'your Pathway in Volume I or II',ch(9,'Stability')]],
  ['Game Master','To run a campaign.',[ch(2),ch(5,'Beyonder Effects'),ch(6,'Mysticism'),ch(8,'Combat'),ch(9),ch(10,"Narrator's Guide"),v3]],
  ['Homebrew creator','To make Pathways, abilities and items that fit the system.',[ch(4),ch(5),ch(7,'Equipment and mystical items'),ch(11,'Appendix A · Rules classification'),v3,v4]]];
 box.innerHTML=`<section class="panel trl"><h2>${pt?'Por onde começar a ler':'Where to start reading'}</h2><div class="trlg">${TR.map(([h,d,l])=>`<div><h3>${esc(h)}</h3><p class="sm muted">${esc(d)}</p><ol class="sm">${l.map(x=>`<li>${x}</li>`).join('')}</ol></div>`).join('')}</div></section><div class="bkgrid">${B.map(([h,d,l])=>`<section class="panel bk"><h2>${esc(h)}</h2><p class="sub sm">${esc(d)}</p><ul class="bkl">${l}</ul></section>`).join('')}</div>`}

const nH=q=>q.h?q.h.length:q.nh[1];
async function explorer(box,arg,c,a2,a3){const s=t().comp;const slug=v=>String(v||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,60);let want=a3?slug(decodeURIComponent(a3)):'';let D=(await caminhosIdx()).slice(),all=false,dn=0;const {S}=await core();
 const full=async i=>{if(!all&&!D[i].seqs[0].h)D[i]=await caminho(i)};
 const sa=slug(decodeURIComponent(arg||'')).replace(/^(caminho-d[oa]s?-|the-)/,'').replace(/-pathway$/,'');let cur=Math.max(0,S.P.findIndex((p,i)=>p[0]===arg||(sa&&[p[0],(D[i]||{}).pt,(D[i]||{}).en].some(n=>slug(n).replace(/^(caminho-d[oa]s?-|the-)/,'').replace(/-pathway$/,'')===sa)))),seq=/^(sequencia-|sequence-|seq-?)?\d$/.test(a2||'')?+String(a2).slice(-1):9,filt='all';let favs=new Set(LS.get('bm-fav',[]));const x=X();const fk=(p,sq,h)=>S.P[D.indexOf(p)][0]+'|'+sq.n+'|'+h[3];
 box.innerHTML=`<div class="row sqbar" style="margin-bottom:12px"><select id="ps" style="width:auto;max-width:100%" aria-label="${esc(s.tabs.caminhos)}"></select><div class="chips" id="sq" role="group" aria-label="${esc(s.seq)}"></div></div>
  <div class="row" style="margin-bottom:16px"><input type="search" id="q" placeholder="${esc(s.q)}" aria-label="${esc(s.q)}" style="flex:1 1 260px;width:auto"><div class="chips"><button class="chip" data-f="all" type="button">${esc(s.all)}</button><button class="chip" data-f="new" type="button">${esc(s.nw)}</button><button class="chip" data-f="enh" type="button">${esc(s.enh)}</button><button class="chip" data-f="fav" type="button">★ ${esc(x.fav)}</button></div><div class="chips rdset" role="group" aria-label="${esc(x.rd)}"><button class="chip" type="button" data-rfs="-1" aria-label="${esc(x.fsm)}">A−</button><button class="chip" type="button" data-rfs="1" aria-label="${esc(x.fsp)}">A+</button><button class="chip" type="button" data-rlh="1" aria-pressed="false">${esc(x.lh)}</button><button class="chip" type="button" data-rfo="1" aria-pressed="false">${esc(x.fo)}</button><button class="chip" type="button" data-rse="1" aria-pressed="false">${esc(x.se)}</button>${L==='pt'?`<button class="chip" type="button" data-ren="1" aria-pressed="${document.documentElement.classList.contains('ennm')}" title="Mostra o nome oficial em inglês ao lado de cada habilidade">Nome em inglês</button>`:''}</div></div>
  <div class="side s300"><aside class="summary" id="sum"></aside><div style="min-width:0"><h2 class="sr">${esc(s.hab)}</h2><div id="cards"></div></div></div>`;
 const ps=$('#ps',box);ps.innerHTML=['v1','v2'].map(v=>`<optgroup label="Volume ${v==='v1'?'I':'II'}">${D.map((p,i)=>p.vol===v?`<option value="${i}">${esc(pn(p))}</option>`:'').join('')}</optgroup>`).join('');ps.value=cur;
 const hl=(x,q)=>{const e=esc(x);if(!q)return e;return e.replace(new RegExp('('+esc(q).replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','gi'),'<mark>$1</mark>')};
 // item 378: a parte “[Adaptação: …]” do texto vira um bloco à parte, com selo, para separar o cânone da adaptação para o jogo
 const adp=(tx,q)=>{const R=/\s*\[(Adaptation|Adaptação)(?::\s*([^\]]*))?\]/g,notes=[];const main=String(tx||'').replace(R,(m,w,n)=>{notes.push(n||'');return ''}).trim();
  return `<p>${hl(main,q)}</p>${notes.length?`<p class="adpn"><span class="badge adpb" title="${esc(L==='pt'?'Mecânica criada para o jogo, não vem do cânone':'Mechanics made for the game, not from canon')}">${esc(L==='pt'?'Adaptação':'Adaptation')}</span>${notes.filter(Boolean).map(n=>' '+hl(n,q)).join(' ')}</p>`:''}`};
 const card=(h,p,sq,q,where)=>{const enh=h[0]===1;const k=fk(p,sq,h),on=favs.has(k);const sl=slug(h[3]),url=`#/compendio/caminhos/${encodeURIComponent(S.P[D.indexOf(p)][0])}/${sq.n}/${sl}`;return `<article class="acard ${enh?'enh':''}"${where?'':` id="h-${sl}"`}><button class="lnk" type="button" data-lnk="${esc(url)}" aria-label="${esc(x.lnk)}" title="${esc(x.lnk)}">${LNK}</button><button class="fav" type="button" data-fav="${esc(k)}" aria-pressed="${on}" aria-label="${esc(on?x.favRm:x.favAdd)}" title="${esc(on?x.favRm:x.favAdd)}">${STAR}</button><div class="ty">${enh?s.tyE:s.tyN}</div><h3>${hl(L==='pt'?h[1]:h[3],q)}${L==='pt'&&h[3]&&h[3]!==h[1]?`<span class="oname" lang="en"> (${esc(h[3])})</span>`:''}</h3>${(()=>{const mine=String((L==='pt'?h[2]:h[4])||'').trim();return mine?adp(mine,q):`<p class="notr"><span class="badge">${L==='pt'?'Ainda sem tradução':'Not translated yet'}</span></p><div lang="${L==='pt'?'en':'pt-BR'}">${adp(L==='pt'?h[4]:h[2],q)}</div>`})()}${where?`<div class="where">${esc(pn(p))} · ${s.seq} ${sq.n}: ${esc(L==='pt'?sq.pt:sq.en)}</div>`:''}</article>`};
 async function draw(){const tok=++dn;const q0=$('#q',box).value.trim();
  try{if(!all&&(filt==='fav'||q0.length>=2)){$('#cards',box).innerHTML=`<p class="empty"><span class="spin"></span> ${esc(t().load)}</p>`;D=await caminhos();all=true}await full(cur)}catch(e){if(tok===dn)$('#cards',box).innerHTML=`<p class="notice bad">${esc(t().loadErr)}</p>`;return}
  if(tok!==dn)return;const p=D[cur],sq=p.seqs.find(x=>x.n===seq),[tp,ts,tg]=tetos(p,seq);markRead(S.P[cur][0],seq);{const cr=document.getElementById('crumb'),pc='#/compendio/caminhos/'+encodeURIComponent(S.P[cur][0]);if(cr)cr.innerHTML=crumb([[t().comp.title,'#/compendio'],[t().comp.tabs.caminhos,'#/compendio/caminhos'],[pathName(S.P[cur][0]),pc],[`${s.seq} ${seq}`,pc+'/'+seq]])}try{localStorage.setItem('bm-lastread',JSON.stringify({p:S.P[cur][0],s:seq,at:Date.now()}))}catch(e){}
  $('#sq',box).innerHTML=Array.from({length:10},(_,i)=>9-i).map(n=>`<button class="chip" type="button" data-s="${n}" aria-pressed="${n===seq}" title="${esc(s.seq)} ${n}">${n}</button>`).join('');
  box.querySelectorAll('[data-f]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===filt));
  const ne=sq.h.filter(h=>h[0]===1).length;
  $('#sum',box).innerHTML=`<figure class="pwfig">${pathArt(S.P[cur][0],{cls:'pw-art',sizes:'190px',desc:true})}${ARTKEY[S.P[cur][0]]?`<figcaption>${artCredit('pw_'+ARTKEY[S.P[cur][0]])}</figcaption>`:''}</figure><div style="width:64px;height:64px;color:var(--gold);margin-bottom:8px">${sym(S.P[cur][0])}</div><div class="kick">${esc(pn(p))} · ${esc(s.seq)} ${sq.n}</div><div class="sn">${esc(L==='pt'?sq.pt:sq.en)}</div><div class="muted sm" lang="${L==='pt'?'en':'pt-BR'}">${esc(L==='pt'?'EN: '+sq.en:'PT: '+sq.pt)}</div>
   <dl><div><dt>${esc(s.esp)}</dt><dd>${sq.esp}</dd></div><div><dt>${esc(s.int)}</dt><dd>${sq.int}</dd></div><div><dt>${esc(s.prim)} · ${esc(s.teto)}</dt><dd>${esc(L==='pt'?p.prim:p.prim_en)} ${tp}</dd></div><div><dt>${esc(s.sec)} · ${esc(s.teto)}</dt><dd>${esc(L==='pt'?p.sec:p.sec_en)} ${ts}</dd></div>
   <div><dt>${esc(s.oth)}</dt><dd>${esc(s.teto)} ${tg}</dd></div><div><dt>${esc(s.perfil)}</dt><dd>${esc(L==='pt'?p.perfil:p.perfil_en)}</dd></div>${acTxt(sq)?`<div class="full"><dt>${esc(s.acl)}</dt><dd>${esc(acTxt(sq))}</dd></div>`:''}<div class="full"><dt>${esc(s.hab)}</dt><dd>${ne} ${esc(s.enh.toLowerCase())} · ${sq.h.length-ne} ${esc(s.nw.toLowerCase())}</dd></div></dl><p class="sub sm" style="margin-top:10px">${esc(s.note)}</p>`;
  // item 497: data da última revisão do texto deste Caminho (gerada no build quando o conteúdo muda)
  if(p.rev){let dd=p.rev;try{dd=new Date(p.rev+'T12:00').toLocaleDateString(L==='pt'?'pt-BR':'en-GB',{day:'numeric',month:'long',year:'numeric'})}catch(e){}$('#sum',box).insertAdjacentHTML('beforeend',`<p class="sm soft crev">${esc(L==='pt'?'Última revisão desta página: ':'Page last revised: ')}${esc(dd)}</p>`)}
  // item 588: histórico de mudanças deste Caminho, tirado das Erratas (cada entrada que cita o Caminho pelo nome)
  {const nm=L==='pt'?p.pt:p.en,myDn=dn;(window._bmErr||(window._bmErr=fetch('data/erratas.json').then(r=>r.json()).catch(()=>[]))).then(E=>{if(myDn!==dn||!nm)return;const it=[];(E||[]).forEach(x=>{const b=x[L==='pt'?'pt':'en']||{};(b.i||[]).forEach(t=>{if(t.includes(nm))it.push([x.d,t,x.st])})});if(!it.length)return;
   $('#sum',box).insertAdjacentHTML('beforeend',`<details class="pwlog sm"><summary>${esc(L==='pt'?'Histórico de mudanças deste Caminho':'Change history of this Pathway')} (${it.length})</summary><ul style="padding-left:1.2em;margin:6px 0">${it.map(([d,t,st])=>`<li><span class="muted">${esc(d)}${st==='plan'?(L==='pt'?' · planejado':' · planned'):''}</span> ${esc(t)}</li>`).join('')}</ul><a href="#/erratas">${esc(L==='pt'?'Todas as erratas':'All errata')}</a></details>`)})}
  potion($('#sum',box),S.P[cur][0],sq.n,dn,k=>{const i=S.P.findIndex(q=>q[0]===k);return i<0?null:pn(D[i])});
  const q=$('#q',box).value.trim();let h='';
  if(filt==='fav'){const out=[];D.forEach(pp=>pp.seqs.forEach(ss=>ss.h.forEach(h2=>{if(favs.has(fk(pp,ss,h2)))out.push(card(h2,pp,ss,'',true))})));h=out.length?`<p class="sub">${esc(x.favLocal)}</p>`+out.join(''):`<p class="empty">${esc(x.favNone)}</p>`}
  else if(q.length>=2){const ql=q.toLowerCase();let n=0;const out=[];D.forEach(pp=>pp.seqs.forEach(ss=>ss.h.forEach(x=>{if(filt==='new'&&x[0]!==0||filt==='enh'&&x[0]!==1)return;if(((L==='pt'?x[1]+' '+x[2]:x[3]+' '+x[4])).toLowerCase().includes(ql)){n++;if(out.length<80)out.push(card(x,pp,ss,q,true))}})));
   h=`<p class="sub">${esc(s.results(n))}${n>80?' · 80':''}</p>`+(out.join('')||`<p class="empty">${esc(s.none)}</p>`)}
  else h=sq.h.filter(x=>filt==='all'||(filt==='new'?x[0]===0:x[0]===1)).map(x=>card(x,p,sq,'',false)).join('');
  $('#cards',box).innerHTML=h;
  if(want){const el2=document.getElementById('h-'+want);want='';if(el2){el2.classList.add('hit');el2.scrollIntoView({block:'center'});el2.setAttribute('tabindex','-1');el2.focus({preventScroll:true})}}}
 ps.onchange=()=>{cur=+ps.value;seq=9;$('#q',box).value='';history.replaceState(null,'','#/compendio/caminhos/'+encodeURIComponent(S.P[cur][0]));draw()};
 $('#q',box).oninput=draw;
 const RD=()=>{let r={fs:0,lh:0};try{r=Object.assign(r,JSON.parse(localStorage.getItem('bm-read')||'{}'))}catch(e){}return r};
 const rdApply=()=>{const r=RD(),c=$('#cards',box);if(!c)return;c.dataset.fs=r.fs;c.dataset.lh=r.lh;const lb=box.querySelector('[data-rlh]');if(lb)lb.setAttribute('aria-pressed',String(!!r.lh));box.classList.toggle('rmode',!!r.fo);box.classList.toggle('rsep',!!r.se);const sb=box.querySelector('[data-rse]');if(sb)sb.setAttribute('aria-pressed',String(!!r.se));const fb=box.querySelector('[data-rfo]');if(fb)fb.setAttribute('aria-pressed',String(!!r.fo))};rdApply();
 box.addEventListener('click',e=>{const b=e.target.closest('[data-ren]');if(!b)return;const on=!document.documentElement.classList.contains('ennm');document.documentElement.classList.toggle('ennm',on);try{localStorage.setItem('bm-ennames',on?'1':'0')}catch(x){}b.setAttribute('aria-pressed',String(on))});
 box.addEventListener('click',e=>{const b=e.target.closest('[data-rfs],[data-rlh],[data-rfo],[data-rse]');if(!b)return;const r=RD();if(b.dataset.rfs)r.fs=Math.max(-1,Math.min(2,r.fs+ +b.dataset.rfs));else if(b.dataset.rfo)r.fo=r.fo?0:1;else if(b.dataset.rse)r.se=r.se?0:1;else r.lh=r.lh?0:1;try{localStorage.setItem('bm-read',JSON.stringify(r))}catch(x){}rdApply()});
 box.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.lnk){const u=location.origin+location.pathname+b.dataset.lnk;toast(await copy(u)?x.lnkOk:u);return}if(b.dataset.fav){const k=b.dataset.fav;if(favs.has(k))favs.delete(k);else{favs.add(k);bev('fav')}LS.set('bm-fav',[...favs]);if(filt==='fav')draw();else{const on=favs.has(k);b.setAttribute('aria-pressed',on);b.setAttribute('aria-label',on?x.favRm:x.favAdd);b.title=on?x.favRm:x.favAdd}return}if(b.dataset.s!==undefined){seq=+b.dataset.s;if(filt==='fav')filt='all';$('#q',box).value='';draw()}if(b.dataset.f){filt=b.dataset.f;draw()}});
 await draw();
}

async function ladder(box){bev('ladder');const s=t().comp;const D=await caminhosIdx();const {S}=await core();let cur=0;
 const x=X();box.innerHTML=`<p class="sub">${esc(s.escSub)}</p><select id="ps" style="width:auto;max-width:100%;margin-bottom:12px" aria-label="${esc(s.tabs.caminhos)}"></select><div class="side s340 vlwrap"><section aria-labelledby="vlh"><h2 id="vlh" class="vlh">${esc(x.vlad)}</h2><p class="sub sm">${esc(x.vladSub)}</p><ol class="vlad" id="vl"></ol></section><div style="min-width:0"><div class="chart" id="ch"></div><div class="legend" id="lg"></div><div class="tw" tabindex="0" role="region" aria-label="${L==='pt'?'Tabela (role para os lados)':'Table (scroll sideways)'}"><table class="t" id="tb"></table></div></div></div>`;
 const ps=$('#ps',box);ps.innerHTML=D.map((p,i)=>`<option value="${i}">${esc(pn(p))}</option>`).join('');
 function draw(){const p=D[cur];const W=640,H=270,l=40,r=16,top=14,b=48;const xs=n=>l+(9-n)*(W-l-r)/9,ys=v=>top+(10-v)*(H-top-b)/10;
  const C={gold:'#cfa95e',blue:'#9aa3dc',soft:'#b3acc2',ok:'#9fd1ae',bad:'#e8776d',line:'rgba(235,229,214,.12)',faint:'#8d88a4'};
  const lines=[[n=>tetos(p,n)[0],C.gold],[n=>tetos(p,n)[1],C.blue],[n=>tetos(p,n)[2],C.soft],[n=>p.seqs.find(x=>x.n===n).esp/2,C.ok,'4 3'],[n=>p.seqs.find(x=>x.n===n).int/2,C.bad,'4 3']];
  let g='';for(let v=0;v<=10;v+=2)g+=`<line x1="${l}" x2="${W-r}" y1="${ys(v)}" y2="${ys(v)}" stroke="${C.line}"/><text x="${l-8}" y="${ys(v)+4}" text-anchor="end" font-size="11" fill="${C.faint}">${v}</text>`;
  for(let n=9;n>=0;n--)g+=`<text x="${xs(n)}" y="${H-30}" text-anchor="middle" font-size="11" fill="${C.faint}">${n}</text>`;
  g+=`<text x="${(W+l)/2}" y="${H-8}" text-anchor="middle" font-size="10" fill="${C.faint}">${esc(s.seq)} 9 → 0</text>`;
  for(const [f,col,d] of lines){const pts=[];for(let n=9;n>=0;n--)pts.push(xs(n)+','+ys(f(n)));g+=`<polyline points="${pts.join(' ')}" fill="none" stroke="${col}" stroke-width="2.4" ${d?`stroke-dasharray="${d}"`:''} stroke-linejoin="round"/><circle cx="${xs(0)}" cy="${ys(f(0))}" r="3.5" fill="${col}"/>`}
  $('#ch',box).innerHTML=`<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(s.tabs.escada)}: ${esc(pn(p))}">${g}</svg>`;
  $('#lg',box).innerHTML=[[s.prim+' ('+(L==='pt'?p.prim:p.prim_en)+')',C.gold],[s.sec+' ('+(L==='pt'?p.sec:p.sec_en)+')',C.blue],[s.lgO,C.soft],[s.lgE,C.ok],[s.lgI,C.bad]].map(([a,col])=>`<span><i style="background:${col}"></i>${esc(a)}</span>`).join('');
  let rows=`<tr><th>${esc(s.seq)}</th><th>${esc(s.prim)}</th><th>${esc(s.sec)}</th><th>${esc(s.lgO)}</th><th>${esc(s.esp)}</th><th>${esc(s.int)}</th></tr>`;
  for(let n=9;n>=0;n--){const q=p.seqs.find(x=>x.n===n);const [a,b2,c2]=tetos(p,n);rows+=`<tr><td>${n} · ${esc(L==='pt'?q.pt:q.en)}</td><td>${a}</td><td>${b2}</td><td>${c2}</td><td>${q.esp}</td><td>${q.int}</td></tr>`}
  $('#tb',box).innerHTML=rows;
  const key=S.P[cur][0],rd=prof().read||{};let v='';
  for(let n=0;n<=9;n++){const q=p.seqs.find(z=>z.n===n);const seen=!!rd[key+'|'+n];v+=`<li><a class="rung${seen?' seen':''}" href="#/compendio/caminhos/${encodeURIComponent(key)}/${n}"><b>${n}</b><span class="rn">${esc(L==='pt'?q.pt:q.en)}${seen?`<i class="rs" title="${esc(x.seen)}" aria-label="${esc(x.seen)}">✓</i>`:''}</span><small>${esc(s.esp)} ${q.esp} · ${esc(s.int)} ${q.int} · ${nH(q)} ${esc(x.abil)}</small></a></li>`}
  $('#vl',box).innerHTML=v}
 ps.onchange=()=>{cur=+ps.value;draw()};draw();
}

async function archetypes(box){bev('arch');const s=t().comp;const {S}=await core();const A=[...S.ARCHX].sort((a,b)=>(L==='pt'?a.pt:a.en).localeCompare(L==='pt'?b.pt:b.en,L));
 box.innerHTML=`<p class="sub">${esc(s.archSub)}</p><div class="tw" tabindex="0" role="region" aria-label="${L==='pt'?'Tabela (role para os lados)':'Table (scroll sideways)'}"><table class="t"><tr>${s.archT.map(x=>`<th style="text-align:left">${esc(x)}</th>`).join('')}</tr>${A.map(a=>`<tr><td style="text-align:left;font-family:var(--disp);color:var(--gold2);white-space:nowrap">${esc(L==='pt'?a.pt:a.en)}</td><td style="text-align:left">${esc(L==='pt'?a.pt_d:a.en_d)}</td><td style="text-align:left">${esc(L==='pt'?a.pt_t:a.en_t)}</td></tr>`).join('')}</table></div>`;
}

// Rolador avulso (#/compendio/rolador, também em #/rolar): lembra a última parada, guarda as 50 últimas rolagens no aparelho
// e sorteia com crypto.getRandomValues. Contagem igual à da ficha (Livro de Regras, Cap. 2).
const RX=()=>L==='pt'?{why:'Motivo (opcional)',whyPh:'ex.: arrombar a porta',again:'Repetir a última',free:'Dados comuns (para as tabelas dos livros)',clear:'Limpar histórico'}:{why:'Reason (optional)',whyPh:'e.g. force the door',again:'Repeat last roll',free:'Plain dice (for the books’ tables)',clear:'Clear history'};
export const d10s=n=>{const a=new Uint32Array(Math.max(0,n));crypto.getRandomValues(a);return Array.from(a,x=>1+x%10)};
function roller(box){const s=t().comp,rx=RX();const st=LS.get('bm-roll',{pool:5,meta:2,esp:0,det:0,dif:6,why:''});let dif=st.dif||6;
 if(!hist.length)hist.push(...LS.get('bm-roll-h',[]));
 box.innerHTML=`<p class="sub">${esc(s.rolSub)}</p><div class="side s340"><form class="panel" id="rf">
  <label class="f">${esc(s.pool)}<input type="number" inputmode="numeric" id="pool" min="1" max="30" value="${+st.pool||5}"></label><div class="f" style="font-family:var(--disp);font-size:var(--bm-fs-2xs);letter-spacing:.14em;text-transform:uppercase;color:var(--soft);margin-bottom:14px">${esc(s.dif)}<div class="chips" id="difs" style="margin-top:6px"></div></div>
  <label class="f">${esc(s.meta)}<input type="number" inputmode="numeric" id="meta" min="1" max="20" value="${+st.meta||2}"></label><label class="f">${esc(s.espS)}<input type="number" inputmode="numeric" id="esp" min="0" max="3" value="${+st.esp||0}"></label><label class="f">${esc(s.det)}<input type="number" inputmode="numeric" id="det" min="0" max="10" value="${+st.det||0}"></label>
  <label class="f">${esc(rx.why)}<input type="text" id="why" maxlength="80" value="${esc(st.why||'')}" placeholder="${esc(rx.whyPh)}"></label>
  <button class="btn" type="submit" style="width:100%">${esc(s.go)}</button><button class="btn ghost" type="button" id="again" style="width:100%;margin-top:8px" ${hist.length?'':'disabled'}>${esc(rx.again)}</button>
  <p class="f" style="margin:14px 0 6px">${esc(rx.free)}</p><div class="chips" id="free">${[4,6,8,10,12,20,100].map(n=>`<button type="button" class="chip" data-f="${n}">1d${n}</button>`).join('')}</div><p id="freeo" aria-live="polite" style="font-family:var(--disp);min-height:1.4em;margin:6px 0 0"></p></form><div><div class="panel" id="res"><p class="empty">${esc(s.empty)}</p></div><div class="panel" style="margin-top:16px"><h3>${esc(s.hist)}</h3><div class="feed" id="hi"></div></div></div></div>`;
 const difs=()=>{$('#difs',box).innerHTML=[3,4,5,6,7,8,9,10].map(d=>`<button type="button" class="chip" data-d="${d}" aria-pressed="${d===dif}">${d}</button>`).join('')};difs();
 const hh=()=>{$('#hi',box).innerHTML=hist.length?hist.slice(0,12).map(h=>`<div>${esc(h)}</div>`).join('')+`<button class="btn ghost sm" type="button" id="hcp" style="margin-top:10px">${esc(L==='pt'?'Copiar última rolagem para o Discord':'Copy last roll for Discord')}</button>`:`<p class="empty">—</p>`;const hb=$('#hcp',box);if(hb)hb.onclick=async()=>toast(await copy('🎲 **'+hist[0]+'**')?s.copied:t().copyFail)};hh();
 // setas mudam a dificuldade quando o foco está nos botões de dificuldade
 $('#difs',box).addEventListener('keydown',e=>{const k={ArrowLeft:-1,ArrowDown:-1,ArrowRight:1,ArrowUp:1}[e.key];if(!k)return;e.preventDefault();dif=Math.max(3,Math.min(10,dif+k));difs();$(`#difs [data-d="${dif}"]`,box).focus()});
 box.addEventListener('click',e=>{const b=e.target.closest('[data-d]');if(b){dif=+b.dataset.d;difs();$(`#difs [data-d="${dif}"]`,box).focus()}
  const f=e.target.closest('[data-f]');if(f){const m=+f.dataset.f,a=new Uint32Array(1);crypto.getRandomValues(a);$('#freeo',box).textContent=`1d${m}: ${1+a[0]%m}`}});
 $('#again',box).onclick=()=>{const l=LS.get('bm-roll',null);if(!l)return;$('#pool',box).value=l.pool;$('#meta',box).value=l.meta;$('#esp',box).value=l.esp;$('#det',box).value=l.det;$('#why',box).value=l.why||'';dif=l.dif;difs();$('#rf',box).requestSubmit()};
 $('#rf',box).onsubmit=e=>{e.preventDefault();const n=Math.max(1,Math.min(30,+$('#pool',box).value||1)),meta=Math.max(1,+$('#meta',box).value||1),sp=Math.max(0,Math.min(3,+$('#esp',box).value||0)),det=Math.max(0,+$('#det',box).value||0);
  const why=$('#why',box).value.trim();LS.set('bm-roll',{pool:n,meta,esp:sp,det,dif,why});$('#again',box).disabled=false;
  const fd=Math.max(3,dif-sp);const r=d10s(n);let hits=0,ones=0,tens=0;for(const d of r){if(d>=fd)hits++;if(d===10&&fd<10)tens++;if(d===1)ones++}
  const net=hits+tens-ones+det;const G=s.grades;let g,cls;
  if(hits===0&&ones>0&&det===0){g=G.cat;cls='bad'}else if(net>meta){g=G.perf;cls='good'}else if(net===meta){g=G.com;cls='good'}else if(meta>1&&net===meta-1){g=G.par;cls=''}else if(net>=1){g=G.fal;cls='bad'}else{g=G.zero;cls='bad'}
  $('#res',box).innerHTML=`<div class="dice">${r.map(d=>`<span class="die ${d===1?'one':d===10&&fd<10?'crit':d>=fd?'hit':''}">${d}</span>`).join('')}</div><div class="verdict ${cls}">${esc(g)}</div><p style="margin:6px 0 0">${esc(s.net)}: <b>${net}</b> / ${meta} · ${esc(s.difFinal)} ${fd}${det?` · +${det} Det.`:''}</p>${g===G.cat?`<p class="sub sm">${esc(s.catNote)}</p>`:''}`;
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches){const res=$('#res',box);res.classList.remove('settled');const ds=[...res.querySelectorAll('.die')];
   ds.forEach((el,i)=>{const fin=el.textContent,cls=el.className;el.className='die roll';el.style.setProperty('--k',i);let n=0;const tm=setInterval(()=>{el.textContent=1+Math.floor(Math.random()*10);if(++n>3+i%3){clearInterval(tm);el.textContent=fin;el.className=cls+' land'}},50)});
   setTimeout(()=>{res.classList.add('settled');if(cls==='bad'&&g===G.cat)res.classList.add('shake')},360)}
  hist.unshift(`${why?why+' · ':''}${n}d10 · ${fd} → ${net}/${meta} · ${g}`);hist.length=Math.min(hist.length,50);LS.set('bm-roll-h',hist);hh();bev('roll',{cata:g===G.cat,succ:net})};
}

const GX=()=>L==='pt'?{h:'Criar um Artefato Selado (Volume III, Cap. 2)',sub:'Escolha a origem e as Sequências: o Grau sai da Sequência da Característica e a Limpeza da Selagem muda Defeitos e cláusulas.',org:'Origem',nat:'Fusão natural',seal:'Selagem',cq:'Sequência da Característica',sq:'Sequência de quem sela',par:'Selador do Caminho do Paragon (do Artesão em diante)',nm:'Nome do artefato',eff:'Efeito Principal (uma habilidade da Característica)',add:'Adicionar a uma ficha',pickS:'Escolha a ficha',noS:'Você ainda não tem fichas.',added:'Artefato adicionado ao cartão de Artefatos da ficha.',unnamed:'Artefato sem nome',pick:'escolha um',
 bands:['Limpeza da Selagem: Limpa. Role o Defeito duas vezes e escolha; uma cláusula a menos.','Limpeza da Selagem: Padrão. Defeito e cláusulas como na tabela.','Limpeza da Selagem: Suja. Uma cláusula a mais.','Limpeza da Selagem: Armadilha. Dois Defeitos e uma cláusula a mais: o Defeito fica forte demais para o Grau.']}
:{h:'Create a Sealed Artifact (Volume III, Ch. 2)',sub:'Pick the origin and the Sequences: the Grade comes from the Characteristic’s Sequence, and Sealing Cleanliness changes Flaws and clauses.',org:'Origin',nat:'Natural fusion',seal:'Sealing',cq:'Characteristic’s Sequence',sq:'Sealer’s Sequence',par:'Sealer of the Paragon pathway (from the Artisan on)',nm:'Artifact name',eff:'Main Effect (an ability of the Characteristic)',add:'Add to a sheet',pickS:'Choose the sheet',noS:'You have no sheets yet.',added:'Artifact added to the sheet’s Artifacts card.',unnamed:'Unnamed artifact',pick:'pick one',
 bands:['Sealing Cleanliness: Clean. Roll the Flaw twice and pick; one clause fewer.','Sealing Cleanliness: Standard. Flaw and clauses as in the table.','Sealing Cleanliness: Dirty. One extra clause.','Sealing Cleanliness: Trap. Two Flaws and one extra clause: the Flaw is heavier than the Grade.']};
async function generator(box){const s=t().comp;const GE=await gerador();let grau=3,last='';
 box.innerHTML=`<p class="sub">${esc(s.gerSub)}</p><div class="row" style="margin-bottom:14px"><span class="kick">${esc(s.grau)}</span><span class="chips" id="gr"></span><label class="row sm"><input type="checkbox" id="amp"> ${esc(s.amp)}</label><button class="btn" id="gen" type="button">${esc(s.gen)}</button><button class="btn ghost" id="cp" type="button">${esc(s.copy)}</button></div>
 <details class="panel gcr" id="gcr"><summary>${esc(GX().h)}</summary><p class="sub sm">${esc(GX().sub)}</p>
  <div class="rqgrid"><label class="f">${esc(GX().org)}<select id="gorg"><option value="n">${esc(GX().nat)}</option><option value="s">${esc(GX().seal)}</option></select></label>
  <label class="f">${esc(GX().cq)}<select id="gcq"><option value="">—</option>${[9,8,7,6,5,4,3,2,1,0].map(n=>`<option>${n}</option>`).join('')}</select></label>
  <label class="f" id="gsqw">${esc(GX().sq)}<select id="gsq"><option value="">—</option>${[9,8,7,6,5,4,3,2,1,0].map(n=>`<option>${n}</option>`).join('')}</select></label>
  <label class="f"><span><input type="checkbox" id="gpar"> ${esc(GX().par)}</span></label></div>
  <label class="f">${esc(GX().nm)}<input id="gnm" maxlength="80"></label><label class="f">${esc(GX().eff)}<textarea id="geff" maxlength="600"></textarea></label>
  <p class="sm" id="gband" aria-live="polite"></p><button class="btn ghost sm" type="button" id="gadd">${esc(GX().add)}</button><span id="gaddw"></span></details>
 <div class="panel out" id="art"></div>
 <div class="panel" style="margin-top:22px" id="npcn"><h3>${esc(L==='pt'?'Nomes de NPC':'NPC names')}</h3><p class="sub sm">${esc(L==='pt'?'Nomes reais da época: Loen (inglês vitoriano) e Intis (francês). Clique num nome para copiar.':'Real names of the period: Loen (Victorian English) and Intis (French). Click a name to copy it.')}</p>
  <div class="row"><select id="nmr" aria-label="${esc(L==='pt'?'Região':'Region')}"><option value="loen">Loen</option><option value="intis">Intis</option></select><select id="nmg" aria-label="${esc(L==='pt'?'Gênero':'Gender')}"><option value="">${esc(L==='pt'?'Qualquer':'Any')}</option><option value="f">${esc(L==='pt'?'Feminino':'Female')}</option><option value="m">${esc(L==='pt'?'Masculino':'Male')}</option></select><button class="btn" type="button" id="nmgo">${esc(L==='pt'?'Sortear 6':'Roll 6')}</button></div><div class="chips" id="nml" style="margin-top:10px"></div></div>
 <div class="panel" style="margin-top:22px" id="wxp"><h3>${esc(L==='pt'?'Clima e hora em Backlund':'Weather and time in Backlund')}</h3><p class="sub sm">${esc(L==='pt'?'Dois d10 para abrir uma cena na capital.':'Two d10s to open a scene in the capital.')}</p><button class="btn" type="button" id="wxgo">${esc(L==='pt'?'Rolar':'Roll')}</button><dl id="wxo" style="margin-top:10px"></dl></div>`;
 const d10=()=>d10s(1)[0];
 import('./names.js').then(N2=>{const go=()=>{$('#nml',box).innerHTML=Array.from({length:6},()=>N2.npcName($('#nmr',box).value,$('#nmg',box).value)).map(n=>`<button type="button" class="chip" data-nm="${esc(n)}">${esc(n)}</button>`).join('')};
  const wx=()=>{const k=L==='pt'?'pt':'en',a=d10s(2);$('#wxo',box).innerHTML=`<div><dt>${esc(L==='pt'?'Clima':'Weather')} (${a[0]})</dt><dd>${esc(N2.WX[k][a[0]-1])}</dd></div><div><dt>${esc(L==='pt'?'Hora':'Time')} (${a[1]})</dt><dd>${esc(N2.HR[k][a[1]-1])}</dd></div>`};$('#wxgo',box).onclick=wx;
  $('#nmgo',box).onclick=go;$('#nmr',box).onchange=go;$('#nmg',box).onchange=go;go();
  $('#nml',box).addEventListener('click',async e=>{const b=e.target.closest('[data-nm]');if(b)toast(await copy(b.dataset.nm)?(L==='pt'?'Nome copiado':'Name copied'):b.dataset.nm)})}).catch(()=>{});
 const gb=()=>{$('#gr',box).innerHTML=[3,2,1,0].map(g=>`<button type="button" class="chip" data-g="${g}" aria-pressed="${g===grau}">${g}</button>`).join('')};
 // Itens 526 e 527 (Volume III, Cap. 2): Grau pela Sequência da Característica e Limpeza da Selagem pela distância entre selador e Característica:
 // Limpa (3+ à frente) rola o Defeito de novo e escolhe e tem uma cláusula a menos; Suja (1–2 atrás) uma cláusula a mais; Armadilha (3+ atrás) dois Defeitos e uma cláusula a mais.
 // O Paragon, do Artesão em diante, conta uma faixa mais limpa. Na fusão natural não há selador: faixa Padrão.
 const band=()=>{const cq=$('#gcq',box).value,sq=$('#gsq',box).value;if($('#gorg',box).value!=='s'||cq===''||sq==='')return 1;const d=(+cq)-(+sq);let b=d>=3?0:d>=0?1:d>=-2?2:3;if($('#gpar',box).checked)b=Math.max(0,b-1);return b};
 const flawRoll=(G,col)=>{let r=d10();let row=G.def_.rows.slice(1).find(x=>x[0]===String(r)||(r>=9&&/9/.test(x[0])));let flaw=`${row[1]}: ${row[col]}`,roll=`1d10 = ${r}`;
  if(r>=9&&$('#amp',box).checked){const r2=d10();const a=G.amp.rows.slice(1).find(x=>x[0]===String(r2));flaw=`${a[1]}: ${a[col]}`;roll+=` → ${G.amp.t} 1d10 = ${r2}`}return [flaw,roll]};
 function gen(){const G=GE[L];{const cq=$('#gcq',box).value;if(cq!==''){const q=+cq;grau=q>=7?3:q>=5?2:q>=2?1:0;gb()}}const col=grau>=2?2:3;const bd=band();
  $('#gsqw',box).hidden=$('#gorg',box).value!=='s';$('#gband',box).textContent=GX().bands[bd];
  let r=d10();let row=G.def_.rows.slice(1).find(x=>x[0]===String(r)||(r>=9&&/9/.test(x[0])));let flaw=`${row[1]}: ${row[col]}`,roll=`1d10 = ${r}`;
  if(bd===0){const [f2,r2]=flawRoll(G,col);flaw+=` / ${f2}`;roll+=` · ${r2} (${GX().pick})`}if(bd===3){const [f2,r2]=flawRoll(G,col);flaw+=` + ${f2}`;roll+=` · ${r2}`}
  if(r>=9&&$('#amp',box).checked){const r2=d10();const a=G.amp.rows.slice(1).find(x=>x[0]===String(r2));flaw=`${a[1]}: ${a[col]}`;roll+=` → ${G.amp.t} 1d10 = ${r2}`}
  const clRow=G.cl.rows.slice(1).find(x=>x[0]===String(grau));const ncl=Math.max(1,(parseInt(clRow[1])||4)+(bd===0?-1:bd>=2?1:0));const used=new Set(),cls=[];let guard=0;
  while(cls.length<ncl&&guard++<50){const c=d10();if(c===10){cls.push({c:s.theme,det:'—',rc:10});continue}if(used.has(c))continue;used.add(c);const cat=G.cat.rows[c][1];const d=d10();const dr=G.det.rows.find(x=>x[0]===cat);cls.push({c:cat,det:dr?dr[Math.ceil(d/2)]:'—',rc:c,rd:d})}
  const sg=d10();let sig='';for(const x of G.sinal.rows.slice(1)){if(x[0]===String(sg))sig=x[1];if(x[2]===String(sg))sig=x[3]}
  $('#art',box).innerHTML=`<h4>${esc(s.grau)} ${grau}</h4><h4>${esc(s.defeito)}</h4><p>${esc(flaw)} <span class="roll">${esc(roll)}</span></p><h4>${esc(s.protocolo)} · ${esc(s.clN(cls.length))}</h4>${cls.map(c=>`<p><b>${esc(c.c)}</b>: ${esc(c.det)} <span class="roll">${c.rc}${c.rd?' / '+c.rd:''}</span></p>`).join('')}<h4>${esc(s.sinal)}</h4><p>${esc(sig)} <span class="roll">1d10 = ${sg}</span></p>`;
  last=`${s.grau} ${grau}\n${s.defeito}: ${flaw}\n${s.protocolo}:\n`+cls.map(c=>`- ${c.c}: ${c.det}`).join('\n')+`\n${s.sinal}: ${sig}`}
 box.addEventListener('click',e=>{const b=e.target.closest('[data-g]');if(b){grau=+b.dataset.g;gb();gen()}});
 ['#gorg','#gcq','#gsq','#gpar'].forEach(k=>$(k,box).onchange=gen);
 $('#gadd',box).onclick=async()=>{const w=$('#gaddw',box);let ls=[];try{ls=(await (await import('./store.js')).listSheets()).filter(x=>!x.trashed)}catch(e){}
  w.innerHTML=ls.length?` <select id="gpick" aria-label="${esc(GX().pickS)}"><option value="">${esc(GX().pickS)}…</option>${ls.map(x=>`<option value="${esc(x.id)}">${esc(x.name||t().sheets.unnamed)}</option>`).join('')}</select>`:` <span class="sm muted">${esc(GX().noS)}</span>`;
  const sel=$('#gpick',box);if(sel)sel.onchange=async()=>{if(!sel.value)return;const st=await import('./store.js');const rec=await st.getSheet(sel.value);if(!rec)return;const d=rec.data||{};d.art=Array.isArray(d.art)?d.art:[];
   const L2=last.split('\n'),fl=(L2.find(x=>x.startsWith(s.defeito))||'').replace(s.defeito+': ',''),pr=L2.slice(L2.findIndex(x=>x.startsWith(s.protocolo))+1).filter(x=>x.startsWith('- ')).map(x=>x.slice(2)).join(' · ');
   d.art.push({n:$('#gnm',box).value.trim()||GX().unnamed,g:grau,q:$('#gcq',box).value===''?9:+$('#gcq',box).value,e:$('#geff',box).value.trim().slice(0,1200),f:fl.slice(0,800),p:pr.slice(0,800)});
   await st.saveSheet(sel.value,{name:rec.name,path:rec.path,seq:rec.seq,seqName:rec.seqName,tier:rec.tier},d,{rev:rec.rev});toast(GX().added);w.innerHTML=''}};
 $('#gen',box).onclick=()=>{gen();bev('gen')};$('#amp',box).onchange=gen;$('#cp',box).onclick=async()=>{toast(await copy(last)?s.copied:t().copyFail)};
 gb();gen();
}

async function screen(box){bev('shield');const s=t().escudo;const {S}=await core();let tr=x=>x;
 if(L==='pt'){try{tr=await loadTr()}catch(e){}}
 const x=X();let ti=0;const T=(h,rows,cols)=>{const k='p'+(ti++);return `<div class="panel scp" data-k="${k}" draggable="true"><div class="scph"><h3>${esc(h)}</h3><span class="scpb"><button type="button" class="mv" data-mv="-1" aria-label="${esc(x.up)}: ${esc(h)}" title="${esc(x.up)}">↑</button><button type="button" class="mv" data-mv="1" aria-label="${esc(x.down)}: ${esc(h)}" title="${esc(x.down)}">↓</button></span></div><div class="tw" tabindex="0" role="region" aria-label="${L==='pt'?'Tabela (role para os lados)':'Table (scroll sideways)'}"><table class="t lt">${cols?`<tr>${cols.map(c=>`<th>${esc(c)}</th>`).join('')}</tr>`:''}${rows.join('')}</table></div></div>`};
 const cond=S.COND.map(([f,n,p,r])=>`<tr><td>${f===5?'5+':f}</td><td><b>${esc(tr(n))}</b></td><td>${p?'−'+p+'d':'—'}</td><td>${esc(r?tr(r):'—')}</td></tr>`);
 const two=(arr,h)=>arr.map(([n,d],i)=>`<tr><td><b>${esc(tr(n))}</b></td><td>${esc(tr(d))}</td></tr>`);
 const exh=S.EXH.map((d,i)=>`<tr><td><b>${i}</b></td><td>${esc(tr(d))}</td></tr>`);
 // Tabelas do próprio Livro de Regras que a mesa mais consulta (dificuldade, graus, dano, descanso, moeda...), com o capítulo citado.
 let book='';try{const R=await fetch('data/tables-'+(L==='pt'?'pt':'en')+'.json').then(r=>r.json());const ix=L==='pt'?0:1;
  const W=[['Definindo a dificuldade','Setting the difficulty'],['Modificadores','Modifiers'],['Graus de resultado','Degrees of result'],['Definindo a meta de sucessos','Setting the success target'],['Tipos de dano','Damage types'],['Descanso','Rest'],['A moeda','Currency'],['Espiritualidade e Integridade por Sequência','Spirituality and Integrity per Sequence']];
  book=W.map(w=>{const x=R.find(y=>y.t===w[ix]);if(!x)return '';const cap=(L==='pt'?'Livro de Regras, Cap. ':'Rulebook, Ch. ')+x.c;return T(x.t,x.r.slice(1).map(r=>`<tr>${r.map((v,i)=>`<td>${i?esc(v):`<b>${esc(v)}</b>`}</td>`).join('')}</tr>`),x.r[0]).replace('</h3>',`</h3><small class="muted">${esc(cap)}</small>`)}).join('')}catch(e){}
 box.innerHTML=`<p class="sub">${esc(s.sub)}</p><p class="sub sm">${esc(x.drag)} <button class="btn ghost sm" type="button" id="scr0">${esc(x.reset)}</button></p><div class="screen" id="scr">${T(s.cond,cond,s.condT)}${T(s.phys,two(S.PHYS))}${T(s.bands,two(S.BANDS))}${T(s.rungs,two(S.RUNGS))}${T(s.exh,exh,[s.lvl,''])}${book}</div>`;
 const sc=$('#scr',box),def=[...sc.children].map(e=>e.dataset.k);const keep=()=>LS.set('bm-scr',[...sc.children].map(e=>e.dataset.k));
 const apply=o=>o.forEach(k=>{const e=sc.querySelector(`[data-k="${k}"]`);if(e)sc.appendChild(e)});
 {const o=LS.get('bm-scr',null);if(Array.isArray(o)&&o.length){apply(o.filter(k=>def.includes(k)));def.filter(k=>!o.includes(k)).forEach(k=>sc.appendChild(sc.querySelector(`[data-k="${k}"]`)))}}
 $('#scr0',box).onclick=()=>{apply(def);keep()};
 sc.addEventListener('click',e=>{const b=e.target.closest('[data-mv]');if(!b)return;const p2=b.closest('.scp'),d=+b.dataset.mv;if(d<0&&p2.previousElementSibling)sc.insertBefore(p2,p2.previousElementSibling);else if(d>0&&p2.nextElementSibling)sc.insertBefore(p2.nextElementSibling,p2);else return;keep();b.focus()});
 let drag=null;sc.addEventListener('dragstart',e=>{drag=e.target.closest('.scp');if(drag){drag.classList.add('dragging');try{e.dataTransfer.effectAllowed='move';e.dataTransfer.setData('text/plain',drag.dataset.k)}catch(_){}}});
 sc.addEventListener('dragover',e=>{if(!drag)return;e.preventDefault();const o=e.target.closest('.scp');if(!o||o===drag)return;const r=o.getBoundingClientRect();const after=(e.clientY-r.top)>r.height/2;sc.insertBefore(drag,after?o.nextSibling:o)});
 sc.addEventListener('dragend',()=>{if(drag){drag.classList.remove('dragging');drag=null;keep()}});
}

async function cards(box){const s=t().comp,x=X();const D=await caminhosIdx();const {S}=await core();
 const pt=L==='pt',uq=f=>[...new Set(D.map(p=>p[f]))].sort((a,b)=>a.localeCompare(b));
 const flt=`<div class="row cflt" style="flex-wrap:wrap;gap:8px;margin:0 0 12px"><label class="sm">${esc(s.perfil)} <select id="cfp"><option value="">${pt?'Todos':'All'}</option>${uq(pt?'perfil':'perfil_en').map(v=>`<option>${esc(v)}</option>`).join('')}</select></label><label class="sm">${esc(s.prim)} <select id="cfa"><option value="">${pt?'Todos':'All'}</option>${uq(pt?'prim':'prim_en').map(v=>`<option>${esc(v)}</option>`).join('')}</select></label><span class="muted sm" id="cfn" aria-live="polite"></span></div>`;
 box.innerHTML=`<p class="sub">${esc(x.cardsSub)}</p>${flt}<div class="flips">${D.map((p,i)=>{const k=S.P[i][0],a=p.seqs.find(z=>z.n===9),z=p.seqs.find(q=>q.n===0),n=p.seqs.reduce((t2,q)=>t2+nH(q),0);const art=pathArt(k,{cls:'fl-art',sizes:'(max-width:600px) 45vw, 240px',alt:''});
  return `<div class="flip" data-i="${i}" data-pf="${esc(pt?p.perfil:p.perfil_en)}" data-pa="${esc(pt?p.prim:p.prim_en)}"><div class="fl-in"><button type="button" class="fl-f" aria-label="${esc(pn(p))}. ${esc(x.flip)}">${art||''}<span class="fl-sy">${sym(k)}</span><span class="fl-n">${esc(pn(p))}</span><span class="fl-v">Volume ${p.vol==='v1'?'I':'II'}</span></button>
  <div class="fl-b" inert><div class="fl-sy sm">${sym(k)}</div><h3>${esc(pn(p))}</h3><dl><div><dt>${esc(s.prim)}</dt><dd>${esc(L==='pt'?p.prim:p.prim_en)}</dd></div><div><dt>${esc(s.sec)}</dt><dd>${esc(L==='pt'?p.sec:p.sec_en)}</dd></div><div><dt>${esc(s.perfil)}</dt><dd>${esc(L==='pt'?p.perfil:p.perfil_en)}</dd></div><div><dt>${esc(x.abil)}</dt><dd>${n}</dd></div>
  <div class="full"><dt>${esc(x.from)} · ${esc(s.seq)} 9</dt><dd>${esc(L==='pt'?a.pt:a.en)}</dd></div><div class="full"><dt>${esc(x.to)} · ${esc(s.seq)} 0</dt><dd>${esc(L==='pt'?z.pt:z.en)}</dd></div></dl>
  <div class="row"><a class="btn sm" href="#/compendio/caminhos/${encodeURIComponent(k)}" aria-label="${esc(x.open)}: ${esc(pn(p))}">${esc(x.open)}</a><button type="button" class="btn ghost sm" data-back>${esc(x.back)}</button></div></div></div></div>`}).join('')}</div>`;
 {const fp=box.querySelector('#cfp'),fa=box.querySelector('#cfa'),fn=box.querySelector('#cfn');const ap=()=>{let n=0;box.querySelectorAll('.flip').forEach(c2=>{const v=(!fp.value||c2.dataset.pf===fp.value)&&(!fa.value||c2.dataset.pa===fa.value);c2.hidden=!v;if(v)n++});fn.textContent=fp.value||fa.value?(pt?`${n} de ${D.length}`:`${n} of ${D.length}`):''};fp.onchange=ap;fa.onchange=ap}
 box.addEventListener('click',e=>{const f=e.target.closest('.fl-f'),b=e.target.closest('[data-back]');if(!f&&!b)return;const c2=(f||b).closest('.flip');const on=!c2.classList.contains('on');c2.classList.toggle('on',on);
  const fr=c2.querySelector('.fl-f'),bk=c2.querySelector('.fl-b');fr.inert=on;bk.inert=!on;if(on){bev('flip');bk.querySelector('a').focus({preventScroll:true})}else fr.focus({preventScroll:true})});
}
