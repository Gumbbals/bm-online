import {base,$,$$,esc,L,t,N,pathName,sym,toast,copy,fmtDate,caminhosIdx} from './util.js';
import {emptyState} from './x.js';
import {loadTr} from './tr.js';
import * as sess from './sess.js';

function gate(el,c){const s=t().camps;
 if(c.mode!=='cloud'){el.innerHTML=`<div class="head"><div><h1>${esc(s.title)}</h1><p class="sub">${esc(s.sub)}</p></div></div><p class="notice">${esc(s.needLocal)}</p>`;return false}
 if(!c.store.user()){el.innerHTML=`<div class="head"><div><h1>${esc(s.title)}</h1><p class="sub">${esc(s.sub)}</p></div></div><p class="notice">${esc(s.need)}</p><a class="btn" href="#/entrar">${esc(t().signin)}</a>`;return false}
 return true}

export async function viewCampaigns(el,_,c){const s=t().camps;const inv=(_&&_[0])||'';if(inv){try{sessionStorage.setItem('bm-inv',inv)}catch(e){}}if(!gate(el,c))return;
 let list=[];try{list=await c.store.myCampaigns()}catch(e){console.error(e)}
 list.forEach(x=>rememberNext(x.id,x));
 const cardC=x=>`<a class="panel sc" href="#/campanha/${encodeURIComponent(x.id)}"><div class="sy"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M4 5c3-1 5-1 8 1 3-2 5-2 8-1v14c-3-1-5-1-8 1-3-2-5-2-8-1z M12 6v14"/></svg></div><div style="min-width:0"><h3>${esc(x.name)}</h3><div class="meta">${esc(x.role==='gm'?s.gm:s.player+' · '+s.gm+': '+(x.gmName||''))}</div><div class="meta">${Object.keys(x.members||{}).length} ${esc(t().camp.members.toLowerCase())}</div>${nextLine(x)?`<div class="meta nxt">${nextLine(x)}</div>`:''}</div></a>`;const act=list.filter(x=>!x.archived),arc=list.filter(x=>x.archived);
 el.innerHTML=`<div class="head"><div><div class="kick">B&amp;M Online</div><h1>${esc(s.title)}</h1><p class="sub">${esc(s.sub)}</p></div></div>
 <div class="two" style="margin-bottom:24px">
  <form class="panel" id="fc"><h3>${esc(s.create)}</h3><label class="f">${esc(s.cname)}<input type="text" id="cn" maxlength="80" required></label><label class="f">${esc(s.cdesc)}<input type="text" id="cd" maxlength="300"></label><button class="btn" type="submit">${esc(s.create)}</button></form>
  <form class="panel" id="fj"><h3>${esc(s.join)}</h3><label class="f">${esc(s.code)}<input type="text" id="jc" maxlength="12" autocapitalize="characters" autocomplete="off" style="letter-spacing:.25em;text-transform:uppercase"></label><p class="err" id="je"></p><button class="btn ghost" type="submit">${esc(s.joinGo)}</button></form>
 </div>
 <div class="grid">${act.length?act.map(cardC).join(''):emptyState('camps')}</div>${arc.length?`<details class="arcd"><summary>${esc(AR().l(arc.length))}</summary><div class="grid">${arc.map(cardC).join('')}</div></details>`:''}`;
 {let iv='';try{iv=sessionStorage.getItem('bm-inv')||''}catch(e){}if(iv){$('#jc',el).value=iv;try{sessionStorage.removeItem('bm-inv')}catch(e){}setTimeout(()=>{if(el.isConnected)$('#fj',el).requestSubmit()},50)}}
 $('#fc',el).onsubmit=async e=>{e.preventDefault();const n=$('#cn',el).value.trim();if(!n)return;const b=e.submitter;if(b)b.disabled=true;
  try{const id=await c.store.createCampaign(n,$('#cd',el).value.trim());dispatchEvent(new CustomEvent('bm-ev',{detail:{k:'camp'}}));location.hash='#/campanha/'+id}catch(x){console.error(x);toast(t().sheet.err);if(b)b.disabled=false}};
 $('#fj',el).onsubmit=async e=>{e.preventDefault();$('#je',el).textContent='';try{const id=await c.store.joinCampaign($('#jc',el).value);dispatchEvent(new CustomEvent('bm-ev',{detail:{k:'join'}}));location.hash='#/campanha/'+id}catch(x){if(x.code!=='bad-code')console.error(x);$('#je',el).textContent=x.code==='bad-code'?s.badCode:t().sheet.err}};
}

const RX=[['clap','👏',['Aplaudir','Applaud']],['gasp','😱',['Espanto','Gasp']],['dice','🎲',['Que rolagem','What a roll']],['skull','💀',['Que azar','Ouch']],['fire','🔥',['Incrível','Awesome']]];
const rxRow=(r,uid)=>{const m=r.rx||{},cnt={};Object.values(m).forEach(k=>{cnt[k]=(cnt[k]||0)+1});return `<span class="rxs" role="group" aria-label="${L==='pt'?'Reações':'Reactions'}">${RX.map(([k,em,nm])=>`<button type="button" class="rx" data-rx="${k}" data-roll="${esc(r.id)}" aria-pressed="${m[uid]===k}" aria-label="${esc(nm[L==='pt'?0:1])}${cnt[k]?' ('+cnt[k]+')':''}" title="${esc(nm[L==='pt'?0:1])}"><span aria-hidden="true">${em}</span>${cnt[k]?`<b>${cnt[k]}</b>`:''}</button>`).join('')}</span>`};
const statBox=(sm)=>{const st=t().camp.stats;sm=sm||{};
 return `<dl class="stats"><div class="${sm.free<=1?'warn':''}"><dt>${esc(st.free)}</dt><dd>${sm.free??'—'}/${sm.integ??'—'}</dd></div><div><dt>${esc(st.spi)}</dt><dd>${sm.spiCur??'—'}/${sm.spi??'—'}</dd></div><div><dt>${esc(st.det)}</dt><dd>${sm.detT??'—'}/${sm.det??'—'}</dd></div><div class="${sm.san>2?'warn':''}"><dt>${esc(st.san)}</dt><dd>${sm.san??0}</dd></div></dl>`};

function quickRoll(pool,dif,goal){const r=Array.from({length:pool},()=>1+Math.floor(Math.random()*10));let hits=0,ones=0,tens=0;
 for(const d of r){if(d>=dif)hits++;if(d===10&&dif<10)tens++;if(d===1)ones++}const net=hits+tens-ones;const g=t().comp.grades;
 const grade=hits===0&&ones>0?g.cat:net>goal?g.perf:net===goal?g.com:goal>1&&net===goal-1?g.par:net>=1?g.fal:g.zero;
 return {r,net,grade}}

// Aviso do Mestre e link do Discord da campanha (também usados na ficha vinculada)
// Cor de cada jogador, derivada do id (a mesma em qualquer aparelho e tela da campanha).
const pcol=id=>{let h=2166136261;for(const c of String(id||''))h=Math.imul(h^c.charCodeAt(0),16777619)>>>0;return `hsl(${Math.round((h%997)*137.508)%360} 55% 58%)`};
const AR=()=>L==='pt'?{a:'Arquivar campanha',u:'Reabrir campanha',n:'Campanha arquivada. Fichas, wiki, notas e rolagens continuam guardadas; o Mestre pode reabrir quando quiser.',l:n=>`Arquivadas (${n})`,ok:'Campanha arquivada.',uo:'Campanha reaberta.'}
 :{a:'Archive campaign',u:'Reopen campaign',n:'Archived campaign. Sheets, wiki, notes and rolls stay saved; the GM can reopen it at any time.',l:n=>`Archived (${n})`,ok:'Campaign archived.',uo:'Campaign reopened.'};
// Digestão (0 a 100) e Atuações à espera de conferência, lidas da ficha que o Mestre já recebe.
function digB(x){const d=x&&x.data;if(!d||x.seq===null||x.seq===undefined||x.seq===0)return '';const g=Math.max(0,Math.min(100,+d.dig||0)),pend=(Array.isArray(d.actl)?d.actl:[]).filter(a=>a&&!a.ok).length,pt=L==='pt';
 return ` <span class="badge dig${g>=100?' rdy':''}">${g>=100?(pt?'Pronto para avançar':'Ready to advance'):`${pt?'Digestão':'Digestion'} ${g}/100`}</span>${pend?` <span class="badge">${pt?(pend===1?'1 Atuação para conferir':pend+' Atuações para conferir'):(pend===1?'1 Acting to check':pend+' Actings to check')}</span>`:''}`}
const RV=()=>L==='pt'?{rl:'Resumo da última sessão (todos veem ao abrir a campanha)',rph:'ex.: O grupo achou o diário do capitão; Audrey ficou devendo um favor ao Clube do Tarô.',rh:'Na última sessão',sh:'Segurança da mesa: Linhas e Véus',ss:'Linhas não entram no jogo. Véus podem acontecer, mas fora de cena, sem descrição. Combine na sessão zero; qualquer pessoa pode pedir mudança a qualquer momento.',li:'Linhas',ve:'Véus',lph:'ex.: violência contra crianças',vph:'ex.: tortura; corrupção do corpo pela Perda de Controle'}
 :{rl:'Recap of the last session (everyone sees it when opening the campaign)',rph:'e.g. The party found the captain\'s diary; Audrey owes the Tarot Club a favor.',rh:'Last session',sh:'Table safety: Lines and Veils',ss:'Lines stay out of the game. Veils may happen, but off screen, with no description. Agree on them in session zero; anyone can ask for a change at any time.',li:'Lines',ve:'Veils',lph:'e.g. violence against children',vph:'e.g. torture; body corruption from Loss of Control'};
const CN=()=>L==='pt'?{nx:'Próxima sessão (data e hora no seu fuso)',nxt:'Próxima sessão',nxtz:'no horário deste aparelho',h:'Aviso e canal da mesa',nl:'Aviso para os jogadores (aparece no topo da campanha e das fichas)',nph:'ex.: Sessão de sexta começa 18h; tragam a ficha atualizada.',ll:'Link do canal da campanha no Discord',ok:'Salvo.',bad:'Use um link do Discord (https://discord.com/… ou https://discord.gg/…).',from:'Aviso do Mestre',open:'Abrir o canal da campanha no Discord'}
 :{nx:'Next session (date and time in your time zone)',nxt:'Next session',nxtz:'in this device\'s time',h:'Table notice and channel',nl:'Notice for the players (shown at the top of the campaign and of their sheets)',nph:'e.g. Friday\'s session starts at 6 pm; bring your sheet up to date.',ll:'Campaign channel link on Discord',ok:'Saved.',bad:'Use a Discord link (https://discord.com/… or https://discord.gg/…).',from:'Notice from the GM',open:'Open the campaign channel on Discord'};
// Mesa ao vivo (itens 385, 603, 626, 627, 678): cena atual, regras da casa, música por link externo e documento revelado.
// Tudo fica no documento da campanha, que só o Mestre escreve e os membros leem (regras do Firestore sem mudança).
const LV=()=>L==='pt'?{h:'Mesa ao vivo',sc:'Cena atual (nome e lugar)',scph:'ex.: Cais de Backlund, noite de neblina',sct:'Cena atual',hr:'Regras da casa (aparecem para os jogadores com o selo)',hrph:'ex.: Atuação vale em dobro em cenas de interlúdio.',hs:'Regra da casa',mu:'Música ambiente (link do YouTube ou do Spotify; nada toca sozinho)',mub:'Abrir a música da cena',mubad:'Use um link do YouTube ou do Spotify (https://…).',ht:'Título do documento',htph:'ex.: Recorte do Tingen Daily',hd:'Documento para os jogadores (carta, recorte, bilhete)',hdph:'Escreva o texto; ele só aparece quando você marcar “Revelar”.',hon:'Revelar o documento aos jogadores agora',hl:'Documento revelado pelo Mestre'}
 :{h:'Live table',sc:'Current scene (name and place)',scph:'e.g. Backlund docks, foggy night',sct:'Current scene',hr:'House rules (players see them with the seal)',hrph:'e.g. Acting counts double in interlude scenes.',hs:'House rule',mu:'Ambient music (YouTube or Spotify link; nothing plays by itself)',mub:'Open the scene music',mubad:'Use a YouTube or Spotify link (https://…).',ht:'Handout title',htph:'e.g. Tingen Daily clipping',hd:'Handout for the players (letter, clipping, note)',hdph:'Write the text; it only shows once you tick “Reveal”.',hon:'Reveal the handout to the players now',hl:'Handout revealed by the GM'};
export const okMusic=u=>{try{const x=new URL(u);return x.protocol==='https:'&&/^(www\.|m\.|music\.)?(youtube\.com|youtu\.be)$|^open\.spotify\.com$/.test(x.hostname)}catch(e){return false}};
export function liveH(C){if(!C)return '';let h='';const sc=(C.scene||'').trim(),hr=(C.house||'').trim(),mu=okMusic(C.music||'')?C.music:'',hd=C.handOn?(C.hand||'').trim():'',ht=(C.handT||'').trim();
 if(sc||mu)h+=`<div class="notice clive">${sc?`<span><b>${esc(LV().sct)}:</b> ${esc(sc)}</span>`:''}${mu?` <a class="btn ghost sm" href="${esc(mu)}" target="_blank" rel="noopener">${esc(LV().mub)}</a>`:''}</div>`;
 if(hr)h+=`<div class="panel house"><span class="hseal">${esc(LV().hs)}</span>${para(hr)}</div>`;
 const od=C.ord;if(od&&Array.isArray(od.l)&&od.l.length){const cur=od.l[Math.min(od.t||0,od.l.length-1)];h+=`<div class="panel ordp" aria-live="polite"><b>${esc(L==='pt'?'Ordem de iniciativa':'Initiative order')}</b> <span class="muted sm">${esc(L==='pt'?'Rodada':'Round')} ${+od.r||1}</span>${cur?`<p class="ordnow">${esc(L==='pt'?'Vez de':'Turn')}: <b>${esc(cur.n)}</b></p>`:''}<ol>${od.l.map((x,i)=>`<li class="${i===(od.t||0)?'cur':''}">${esc(x.n)}${x.i!=null&&x.i!==''?` <span class="muted sm">(${esc(String(x.i))})</span>`:''}</li>`).join('')}</ol></div>`}
 if(hd)h+=`<details class="panel handout" open><summary><b>${esc(LV().hl)}${ht?`: ${esc(ht)}`:''}</b></summary><div class="paper">${para(hd)}</div></details>`;
 return h}
export const okLink=u=>{try{const x=new URL(u);return x.protocol==='https:'&&/^(www\.)?(discord\.com|discord\.gg|discordapp\.com)$/.test(x.hostname)}catch(e){return false}};
const toLocalInput=ms=>{const d=new Date(ms),z=n=>String(n).padStart(2,'0');return `${d.getFullYear()}-${z(d.getMonth()+1)}-${z(d.getDate())}T${z(d.getHours())}:${z(d.getMinutes())}`};
export function nextLine(C){const t=+(C&&C.next);if(!t||t<Date.now()-3*36e5)return '';let f='';try{f=new Date(t).toLocaleString(L==='pt'?'pt-BR':'en-GB',{weekday:'long',day:'numeric',month:'long',hour:'2-digit',minute:'2-digit'})}catch(e){return ''}
 return `<b>${esc(CN().nxt)}:</b> <time datetime="${new Date(t).toISOString()}">${esc(f)}</time> <span class="muted sm">(${esc(CN().nxtz)})</span>`}
// Próxima sessão guardada no aparelho (bm-next), para o início mostrar sem carregar o Firebase.
export function rememberNext(id,C){if(!id)return;let m={};try{m=JSON.parse(localStorage.getItem('bm-next')||'{}')||{}}catch(e){}
 const t=+(C&&C.next);if(C&&t>Date.now()-3*36e5)m[id]={n:String(C.name||'').slice(0,80),t};else delete m[id];
 try{localStorage.setItem('bm-next',JSON.stringify(m))}catch(e){}}
const para=x=>esc(x).split(/\n{2,}/).map(p=>`<p>${p.replace(/\n/g,'<br>')}</p>`).join('');
function recapH(C){if(!C)return '';const r=(C.recap||'').trim(),l=(C.lines||'').trim(),v=(C.veils||'').trim();let h='';
 if(r)h+=`<details class="panel recap" open><summary><b>${esc(RV().rh)}</b></summary>${para(r)}</details>`;
 if(l||v)h+=`<div class="panel lv"><h3>${esc(RV().sh)}</h3><p class="muted sm">${esc(RV().ss)}</p>${l?`<p><b>${esc(RV().li)}:</b> ${esc(l)}</p>`:''}${v?`<p><b>${esc(RV().ve)}:</b> ${esc(v)}</p>`:''}</div>`;
 return h}
export function campNote(C){if(!C)return '';const n=(C.notice||'').trim(),l=okLink(C.link||'')?C.link:'',nx=nextLine(C),lv=liveH(C);if(!n&&!l&&!nx)return lv;
 if(nx&&!n&&!l)return `<div class="notice cnote">${nx}</div>`+lv;
 return `<div class="notice cnote">${nx?`<span>${nx}</span>`:''}${n?`<span><b>${esc(CN().from)}:</b> ${esc(n)}</span>`:''}${l?` <a class="btn ghost sm" href="${esc(l)}" target="_blank" rel="noopener">${esc(CN().open)}</a>`:''}</div>`+lv}
export async function viewCampaign(el,[id],c){const s=t().camp,sc=t().camps;if(!gate(el,c))return;const u=c.store.user();
 el.innerHTML=`<p class="empty"><span class="spin"></span> ${esc(t().load)}</p>`;
 let C=null,first=true,sheets=[],rolls=[],mySheets=null,SE=null,fresh=new Set();
 const gm=()=>C&&C.gm===u.uid;
 const unC=c.store.watchCampaign(id,x=>{C=x;rememberNext(id,C);if(!C){el.innerHTML=`<p class="notice bad">${esc(sc.notFound)}</p><a class="btn ghost" href="#/campanhas">← ${esc(sc.title)}</a>`;return}if(first){first=false;layout()}else{head();members();cards();wiki();if(ATT)ATT.redraw()}},
  e=>{console.warn(e);el.innerHTML=`<p class="notice bad">${esc(sc.notFound)}</p><a class="btn ghost" href="#/campanhas">← ${esc(sc.title)}</a>`});
 c.addClean(unC);
 function layout(){
  el.innerHTML=`<div class="head"><div><a class="btn ghost sm" href="#/campanhas">← ${esc(sc.title)}</a><div class="kick" style="margin-top:14px" id="role"></div><h1 id="cn"></h1><p class="sub" id="cd"></p></div><div class="row" style="align-items:flex-end"><a class="btn ghost sm help" href="#/guia/mestre" aria-label="${esc(L==='pt'?'Ajuda desta tela':'Help for this screen')}" title="${esc(L==='pt'?'Ajuda desta tela':'Help for this screen')}">?</a><div id="codebox"></div>${sess.button()}</div></div>
  <div id="cnote"></div>
  <div class="side"><div>
   ${gm()?`<div class="row cardh"><h2 style="margin:0 auto 0 0">${esc(s.sheets)}</h2><input type="search" id="cq" placeholder="${esc(L==='pt'?'Buscar personagem, NPC ou página':'Find a character, NPC or page')}" aria-label="${esc(L==='pt'?'Buscar personagem, NPC ou página':'Find a character, NPC or page')}"><button class="btn ghost sm" type="button" id="ccmp" aria-pressed="false">${esc(L==='pt'?'Compacto':'Compact')}</button></div><div class="grid" id="cards"></div>`:`<div class="panel"><h3>${esc(s.mine)}</h3><div id="mine"></div></div>`}
   ${gm()?`<div class="panel" style="margin-top:22px"><h3>${esc(t().threats.title)}</h3><p class="muted sm" style="margin:0 0 8px">${esc(t().threats.sub)}</p><div id="thr"></div></div>`:''}
   <div class="panel wiki" style="margin-top:22px" id="wiki"></div>
   <div class="panel" style="margin-top:22px"><div class="row" style="justify-content:space-between"><h3 style="margin:0">${esc(s.feed)}</h3><button class="btn ghost sm" type="button" id="flog">${esc(L==='pt'?'Copiar para o Discord':'Copy for Discord')}</button></div><div class="feed" id="feed"></div></div>
  </div><div style="display:grid;gap:18px">
   <form class="panel" id="qr"><h3>${esc(s.roll)}</h3><label class="f">${esc(s.label)}<input type="text" id="ql" maxlength="80"></label><div class="row" style="flex-wrap:nowrap"><label class="f" style="flex:1">${esc(s.pool)}<input type="number" id="qp" min="1" max="30" value="5"></label><label class="f" style="flex:1">${esc(s.dif)}<input type="number" id="qd" min="3" max="10" value="6"></label><label class="f" style="flex:1">${esc(s.goal)}<input type="number" id="qg" min="1" max="20" value="1"></label></div><div id="qo"></div><button class="btn" type="submit" style="width:100%">${esc(s.go)}</button></form>
   <div class="panel"><h3>${esc(s.members)}</h3><div id="mem"></div></div>
   ${gm()?`<div class="panel"><h3>${esc(CN().h)}</h3><label class="f">${esc(CN().nl)}<textarea id="cno" maxlength="400" placeholder="${esc(CN().nph)}"></textarea></label><label class="f">${esc(CN().nx)}<input type="datetime-local" id="cnx"></label><label class="f">${esc(CN().ll)}<input type="url" id="clk" maxlength="200" placeholder="https://discord.com/channels/…" inputmode="url"></label><label class="f">${esc(RV().rl)}<textarea id="crc" maxlength="1500" placeholder="${esc(RV().rph)}"></textarea></label><h3 style="margin-top:14px">${esc(RV().sh)}</h3><p class="muted sm">${esc(RV().ss)}</p><label class="f">${esc(RV().li)}<textarea id="cli" maxlength="600" placeholder="${esc(RV().lph)}"></textarea></label><label class="f">${esc(RV().ve)}<textarea id="cve" maxlength="600" placeholder="${esc(RV().vph)}"></textarea></label>
   <h3 style="margin-top:14px">${esc(LV().h)}</h3><label class="f">${esc(LV().sc)}<input type="text" id="csc" maxlength="120" placeholder="${esc(LV().scph)}"></label><label class="f">${esc(LV().mu)}<input type="url" id="cmu" maxlength="200" inputmode="url" placeholder="https://www.youtube.com/watch?v=…"></label><label class="f">${esc(LV().hr)}<textarea id="chr" maxlength="800" placeholder="${esc(LV().hrph)}"></textarea></label><label class="f">${esc(LV().ht)}<input type="text" id="cht" maxlength="80" placeholder="${esc(LV().htph)}"></label><label class="f">${esc(LV().hd)}<textarea id="chd" maxlength="1500" placeholder="${esc(LV().hdph)}"></textarea></label><label class="ck"><input type="checkbox" id="chon"> ${esc(LV().hon)}</label><p class="status" id="cns" aria-live="polite"></p></div>`:''}
   ${gm()?`<div class="panel" id="att"></div>`:''}
   ${gm()?`<div class="panel"><div class="row" style="justify-content:space-between"><h3 style="margin:0">${esc(s.notes)}</h3><button class="btn ghost sm" type="button" id="ntts">${esc(L==='pt'?'Marcar a hora':'Add the time')}</button></div><textarea id="nt"></textarea><p class="status" id="nts"></p></div>`:''}
   <div class="panel"><div id="danger"></div></div>
  </div></div>`;
  head();members();wiki();SE=sess.mount(el,c,{id,name:()=>C?C.name:''});
  if(gm()){c.addClean(c.store.watchCampaignSheets(id,x=>{sheets=x;cards()}));cards();
   c.store.getPNotes(id).then(m=>{PN=m||{};cards()}).catch(e=>console.warn(e));
   import('./att.js').then(m=>{ATT=m.mount($('#att',el),{id,store:c.store,members:()=>C&&C.members})}).catch(e=>console.warn(e));
   const cq=$('#cq',el),cc=$('#ccmp',el),fold=v=>String(v||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
   const filt=()=>{const q=fold(cq.value.trim());$$('#cards > .panel',el).forEach(p=>{p.hidden=!!q&&!fold(p.textContent+' '+(p.querySelector('.pn')||{}).value).includes(q)});
    $$('#thr .th',el).forEach(r=>{r.hidden=!!q&&!fold([...r.querySelectorAll('input[type=text],textarea')].map(i=>i.value).join(' ')).includes(q)});
    $$('.wlist li',el).forEach(li=>{const b=li.querySelector('[data-wp]');const pg=b&&pages().find(x=>x.id===b.dataset.wp);li.hidden=!!q&&!fold(pg?pg.t+' '+(pg.x||''):li.textContent).includes(q)})};cq.oninput=filt;cardsHook=filt;
   let cmp=false;try{cmp=localStorage.getItem('bm-gmcmp')==='1'}catch(e){}
   const setC=()=>{$('#cards',el).classList.toggle('compact',cmp);cc.setAttribute('aria-pressed',String(cmp))};setC();cc.onclick=()=>{cmp=!cmp;try{localStorage.setItem('bm-gmcmp',cmp?'1':'0')}catch(e){}setC()};
   $('#cards',el).addEventListener('input',e=>{const i=e.target.closest('.pn');if(!i)return;PN[i.dataset.pn]=i.value.slice(0,140);clearTimeout(pnT);pnT=setTimeout(()=>c.store.setPNotes(id,PN).catch(x=>console.warn(x)),900)});
   {const tb=$('#ntts',el);if(tb)tb.onclick=()=>{const n=$('#nt',el);if(!n)return;const d=new Date(),z=x=>String(x).padStart(2,'0'),st=`[${z(d.getHours())}:${z(d.getMinutes())}] `;
    const a=n.selectionStart??n.value.length,b=n.selectionEnd??a,pre=n.value.slice(0,a),lead=pre&&!pre.endsWith('\n')?'\n':'';n.value=pre+lead+st+n.value.slice(b);const p=(pre+lead+st).length;n.focus();n.setSelectionRange(p,p);n.dispatchEvent(new Event('input'))}}
   c.store.getNotes(id).then(v=>{const n=$('#nt',el);if(!n)return;n.value=v;let tm;n.oninput=()=>{clearTimeout(tm);$('#nts',el).textContent='…';tm=setTimeout(async()=>{await c.store.setNotes(id,n.value);$('#nts',el).textContent=s.notesSaved},900)}}).catch(e=>console.warn(e))}
  if(gm()){let tm;const save=()=>{clearTimeout(tm);$('#cns',el).textContent='…';tm=setTimeout(async()=>{const lk=$('#clk',el).value.trim();if(lk&&!okLink(lk)){$('#cns',el).textContent=CN().bad;return}const mu=$('#cmu',el).value.trim();if(mu&&!okMusic(mu)){$('#cns',el).textContent=LV().mubad;return}
   const nv=$('#cnx',el).value,nt=nv?new Date(nv).getTime():null;try{await c.store.updateCampaign(id,{notice:$('#cno',el).value.trim().slice(0,400),link:lk,next:Number.isFinite(nt)?nt:null,recap:$('#crc',el).value.trim().slice(0,1500),lines:$('#cli',el).value.trim().slice(0,600),veils:$('#cve',el).value.trim().slice(0,600),scene:$('#csc',el).value.trim().slice(0,120),music:mu,house:$('#chr',el).value.trim().slice(0,800),handT:$('#cht',el).value.trim().slice(0,80),hand:$('#chd',el).value.trim().slice(0,1500),handOn:$('#chon',el).checked});$('#cns',el).textContent=CN().ok}catch(e){console.warn(e);$('#cns',el).textContent=t().sheet.err}},900)};
   $('#cno',el).oninput=save;$('#clk',el).oninput=save;$('#cnx',el).onchange=save;['#crc','#cli','#cve','#csc','#cmu','#chr','#cht','#chd'].forEach(k=>{$(k,el).oninput=save});$('#chon',el).onchange=save}
  if(gm())threats();
  else mine();
  c.addClean(c.store.watchRolls(id,x=>{rolls=x;fresh=SE?SE.rolls(x):new Set();feed()}));feed();
  $('#flog',el).onclick=async()=>{if(!rolls.length){toast(s.noFeed);return}const tx=await feedText();toast(await copy(tx)?(L==='pt'?'Registro copiado. Cole no canal da campanha.':'Log copied. Paste it in the campaign channel.'):t().copyFail)};
  $('#qr',el).onsubmit=async e=>{e.preventDefault();const p=Math.max(1,Math.min(30,+$('#qp',el).value||1)),d=Math.max(3,Math.min(10,+$('#qd',el).value||6)),g=Math.max(1,+$('#qg',el).value||1);const lab=$('#ql',el).value.trim();
   const q=quickRoll(p,d,g);sess.dice();$('#qo',el).innerHTML=`<div class="dice">${q.r.map(x=>`<span class="die ${x===1?'one':x===10&&d<10?'crit':x>=d?'hit':''}">${x}</span>`).join('')}</div><p class="verdict ${q.net>=g?'good':'bad'}" style="font-size:var(--bm-fs-base)">${esc(q.grade)} · ${q.net}/${g}</p>`;
   try{await c.store.addRoll(id,`${lab?lab+': ':''}${q.r.join(' ')} vs ${d} → ${q.net}/${g} · ${q.grade}`,gm()?s.gmBy:'')}catch(x){console.warn(x)}};
  danger();
 }
 async function threats(){const box=$('#thr',el);if(!box)return;const ts=t().threats;let TH={list:[],turn:0,round:1};
  try{TH=Object.assign(TH,await c.store.getThreats(id))}catch(e){console.warn(e)}
  // Ordem visível aos jogadores (itens 387 e 677): só nome e iniciativa vão para o documento da campanha; dano e notas ficam com o Mestre.
  let tm;const save=()=>{clearTimeout(tm);tm=setTimeout(()=>{const {_ok,...T2}=TH;c.store.setThreats(id,T2).catch(e=>console.warn(e));
   const o=TH.pub?{r:TH.round,t:TH.turn,l:TH.list.filter(x=>(x.n||'').trim()).map(x=>({n:String(x.n).trim().slice(0,60),i:x.ini===''?null:x.ini}))}:null;
   const k=JSON.stringify(o);if(k!==TH._ok){TH._ok=k;c.store.updateCampaign(id,{ord:o}).catch(e=>console.warn(e))}},700)};
  const draw=()=>{const L2=TH.list;box.innerHTML=(L2.length?`<div class="thr">${L2.map((x,i)=>`<div class="th ${i===TH.turn?'cur':''}"><input type="number" data-f="ini" data-i="${i}" value="${x.ini??''}" aria-label="${esc(ts.ini)}" class="ini"><input type="text" data-f="n" data-i="${i}" value="${esc(x.n||'')}" placeholder="${esc(ts.name)}" aria-label="${esc(ts.name)}">
   <span class="hp" title="${esc(ts.dmg)} / ${esc(ts.integ)}"><button type="button" data-hp="-1" data-i="${i}" aria-label="−">−</button><b>${x.d||0}/${x.m||8}</b><button type="button" data-hp="1" data-i="${i}" aria-label="+">+</button></span>
   <input type="number" data-f="m" data-i="${i}" value="${x.m||8}" aria-label="${esc(ts.integ)}" class="ini" title="${esc(ts.integ)}"><button type="button" class="x" data-rm="${i}" aria-label="${esc(ts.del)}">×</button>
   <input type="text" data-f="o" data-i="${i}" value="${esc(x.o||'')}" placeholder="${esc(ts.note)}" class="note"></div>`).join('')}</div>`:`<p class="empty">${esc(ts.empty)}</p>`)+
   `<div class="row" style="margin-top:10px"><button class="btn sm" type="button" data-tadd>${esc(ts.add)}</button><button class="btn ghost sm" type="button" data-tpath aria-expanded="false">${esc(L==='pt'?'Do Caminho…':'From a Pathway…')}</button>${L2.length?`<button class="btn ghost sm" type="button" data-tsort>${esc(ts.sort)}</button><button class="btn ghost sm" type="button" data-tnext>${esc(ts.turn)}</button><span class="muted sm">${esc(ts.round)} ${TH.round}</span>`:''}</div><label class="ck" style="margin-top:8px"><input type="checkbox" data-tpub ${TH.pub?'checked':''}> ${esc(L==='pt'?'Mostrar a ordem (só nomes e iniciativa) aos jogadores':'Show the order (names and initiative only) to the players')}</label>`;if(cardsHook)cardsHook()};
  box.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
   if(b.dataset.tadd!==undefined){TH.list.push({n:'',ini:'',m:8,d:0,o:''})}
   else if(b.dataset.tpath!==undefined){const f=box.querySelector('.tpf');if(f){f.remove();b.setAttribute('aria-expanded','false');return}b.setAttribute('aria-expanded','true');
    caminhosIdx().then(C=>{if(box.querySelector('.tpf'))return;const d=document.createElement('div');d.className='tpf row';
     d.innerHTML=`<select class="tpp" aria-label="${esc(L==='pt'?'Caminho':'Pathway')}">${C.map((c,i)=>`<option value="${i}">${esc(L==='pt'?c.pt:c.en)}</option>`).join('')}</select><select class="tps" aria-label="${esc(L==='pt'?'Sequência':'Sequence')}">${[9,8,7,6,5,4,3,2,1,0].map(n=>`<option value="${n}">${esc((L==='pt'?'Sequência ':'Sequence ')+n)}</option>`).join('')}</select><button class="btn sm" type="button" data-tpgo>${esc(L==='pt'?'Adicionar':'Add')}</button>`;
     box.appendChild(d);d._C=C}).catch(()=>toast(t().loadErr));return}
   else if(b.dataset.tpgo!==undefined){const f=box.querySelector('.tpf'),C=f._C,c=C[+f.querySelector('.tpp').value],q=c.seqs.find(x=>x.n===+f.querySelector('.tps').value);if(!q)return;
    TH.list.push({n:`${L==='pt'?q.pt:q.en} (${L==='pt'?c.pt:c.en})`,ini:'',m:+q.int||8,d:0,o:`${L==='pt'?'Sequência':'Sequence'} ${q.n} · ${L==='pt'?'Espiritualidade':'Spirituality'} ${q.esp}`})}
   else if(b.dataset.tsort!==undefined){TH.list.sort((a,b2)=>(+b2.ini||0)-(+a.ini||0));TH.turn=0}
   else if(b.dataset.tnext!==undefined){TH.turn++;if(TH.turn>=TH.list.length){TH.turn=0;TH.round++}}
   else if(b.dataset.rm!==undefined){TH.list.splice(+b.dataset.rm,1);TH.turn=Math.min(TH.turn,Math.max(0,TH.list.length-1))}
   else if(b.dataset.hp){const x=TH.list[+b.dataset.i];x.d=Math.max(0,Math.min(+x.m||8,(x.d||0)+(+b.dataset.hp)))}
   else return;save();draw()});
  box.addEventListener('input',e=>{const x=e.target;if(x.dataset.f===undefined)return;const it=TH.list[+x.dataset.i];if(!it)return;it[x.dataset.f]=x.type==='number'?(x.value===''?'':+x.value):x.value;if(x.dataset.f==='m'){it.d=Math.min(it.d||0,+x.value||0)}save()});
  box.addEventListener('change',e=>{if(e.target.dataset.tpub!==undefined){TH.pub=e.target.checked;save();return}if(e.target.dataset.f==='m')draw()});
  draw()}
 // ---------- wiki da mesa ----------
 let wsel=null,wedit=null;
 const WK=()=>L==='pt'?{h:'Wiki da mesa',sub:'Lugares, pessoas e fatos da campanha. Todos da mesa leem; só o Mestre escreve. Use [[Título]] para ligar páginas.',none:'Nenhuma página ainda.',add:'Nova página',edit:'Editar',del:'Apagar página',delQ:'Apagar esta página?',yes:'Apagar',no:'Cancelar',save:'Salvar',cancel:'Cancelar',t:'Título',x:'Texto',back:'Todas as páginas',miss:'(página ainda não escrita)',full:'Limite de 40 páginas.',saved:'Página salva.'}
  :{h:'Table wiki',sub:'Places, people and facts of the campaign. Everyone at the table reads; only the GM writes. Use [[Title]] to link pages.',none:'No pages yet.',add:'New page',edit:'Edit',del:'Delete page',delQ:'Delete this page?',yes:'Delete',no:'Cancel',save:'Save',cancel:'Cancel',t:'Title',x:'Text',back:'All pages',miss:'(page not written yet)',full:'Limit of 40 pages.',saved:'Page saved.'};
 const pages=()=>Array.isArray(C&&C.wiki)?C.wiki:[];
 const wtext=x=>esc(x||'').split(/\n{2,}/).map(par=>`<p>${par.replace(/\n/g,'<br>').replace(/\[\[([^\]\n]{1,80})\]\]/g,(m,ti)=>{const pg=pages().find(q=>q.t.toLowerCase()===ti.toLowerCase());return pg?`<button type="button" class="link" data-wp="${esc(pg.id)}">${ti}</button>`:`<span class="muted">${ti} ${esc(WK().miss)}</span>`})}</p>`).join('');
 function wiki(force){const box=$('#wiki',el);if(!box)return;const f=box.querySelector('#wf');if(!force&&f&&f.contains(document.activeElement))return;const w=WK(),P=pages();
  if(wedit){box.innerHTML=`<h3>${esc(w.h)}</h3><form id="wf"><label class="f">${esc(w.t)}<input type="text" id="wt" maxlength="80" required value="${esc(wedit.t||'')}"></label><label class="f">${esc(w.x)}<textarea id="wx" maxlength="4000" rows="10">${esc(wedit.x||'')}</textarea></label><div class="row"><button class="btn sm" type="submit">${esc(w.save)}</button><button class="btn ghost sm" type="button" id="wc">${esc(w.cancel)}</button></div></form>`;return}
  const cur=P.find(q=>q.id===wsel);
  if(cur){box.innerHTML=`<div class="row" style="justify-content:space-between"><button type="button" class="link" id="wb">← ${esc(w.back)}</button>${gm()?`<span class="row"><button class="btn ghost sm" type="button" id="we">${esc(w.edit)}</button><button class="btn bad sm" type="button" id="wd">${esc(w.del)}</button></span>`:''}</div><h3>${esc(cur.t)}</h3><div class="wtx">${wtext(cur.x)}</div>`;return}
  box.innerHTML=`<div class="row" style="justify-content:space-between"><h3 style="margin:0">${esc(w.h)}</h3>${gm()?`<button class="btn ghost sm" type="button" id="wn">${esc(w.add)}</button>`:''}</div><p class="sub sm">${esc(w.sub)}</p>${P.length?`<ul class="wlist">${[...P].sort((a,b)=>a.t.localeCompare(b.t,L==='pt'?'pt-BR':'en')).map(q=>`<li><button type="button" class="link" data-wp="${esc(q.id)}">${esc(q.t)}</button></li>`).join('')}</ul>`:`<p class="empty">${esc(w.none)}</p>`}`;if(cardsHook)cardsHook()}
 async function wsave(list){try{await c.store.updateCampaign(id,{wiki:list});return true}catch(e){console.warn(e);toast(t().sheet.err);return false}}
 el.addEventListener('click',async e=>{const b=e.target.closest('#wiki button');if(!b)return;const w=WK();
  if(b.dataset.wp){wsel=b.dataset.wp;wedit=null;wiki(true);return}
  if(b.id==='wb'){wsel=null;wiki(true);return}
  if(b.id==='wn'){if(pages().length>=40){toast(w.full);return}wedit={id:'',t:'',x:''};wiki(true);$('#wt',el).focus();return}
  if(b.id==='we'){const cur=pages().find(q=>q.id===wsel);if(cur){wedit={...cur};wiki(true);$('#wx',el).focus()}return}
  if(b.id==='wc'){wedit=null;wiki(true);return}
  if(b.id==='wd'){const box=b.parentElement;box.innerHTML=`<span class="sm" style="color:var(--bad)">${esc(w.delQ)}</span><button class="btn bad sm" type="button" id="wdy">${esc(w.yes)}</button><button class="btn ghost sm" type="button" id="wdn">${esc(w.no)}</button>`;return}
  if(b.id==='wdn'){wiki(true);return}
  if(b.id==='wdy'){const list=pages().filter(q=>q.id!==wsel);if(await wsave(list)){wsel=null;C={...C,wiki:list};wiki()}return}});
 el.addEventListener('submit',async e=>{if(e.target.id!=='wf')return;e.preventDefault();const tt=$('#wt',el).value.trim().slice(0,80),xx=$('#wx',el).value.slice(0,4000);if(!tt)return;
  const P=pages();const pid=wedit.id||Math.random().toString(36).slice(2,10);const pg={id:pid,t:tt,x:xx,at:Date.now()};const list=wedit.id?P.map(q=>q.id===pid?pg:q):[...P,pg].slice(0,40);
  if(await wsave(list)){wedit=null;wsel=pid;C={...C,wiki:list};wiki(true);toast(WK().saved)}});
 function head(){const nb=$('#cnote',el);if(nb)nb.innerHTML=(C&&C.archived?`<p class="notice carc">${esc(AR().n)}</p>`:'')+campNote(C)+recapH(C);
  [['#crc','recap'],['#cli','lines'],['#cve','veils']].forEach(([k,f])=>{const x=$(k,el);if(x&&document.activeElement!==x)x.value=C[f]||''});
  const no=$('#cno',el),lk=$('#clk',el),nx=$('#cnx',el);if(no&&document.activeElement!==no)no.value=C.notice||'';if(nx&&document.activeElement!==nx)nx.value=C.next?toLocalInput(C.next):'';if(lk&&document.activeElement!==lk)lk.value=C.link||'';[['#csc','scene'],['#cmu','music'],['#chr','house'],['#cht','handT'],['#chd','hand']].forEach(([k,f])=>{const x=$(k,el);if(x&&document.activeElement!==x)x.value=C[f]||''});{const x=$('#chon',el);if(x&&document.activeElement!==x)x.checked=!!C.handOn}
  $('#cn',el).textContent=C.name;$('#cd',el).textContent=C.desc||'';$('#role',el).textContent=gm()?sc.gm:`${sc.player} · ${sc.gm}: ${C.gmName||''}`;
  $('#codebox',el).innerHTML=gm()?`<div><div class="kick">${esc(s.code)}</div><div class="row" style="margin-top:6px"><span class="code">${esc(C.code)}</span><button class="btn ghost sm" id="cc" type="button">${esc(s.copy)}</button><button class="btn ghost sm" id="ccl" type="button">${esc(L==='pt'?'Copiar link de convite':'Copy invite link')}</button></div></div>`:'';{const b=$('#ccl',el);if(b)b.onclick=async()=>{await copy(base()+'#/campanhas/'+encodeURIComponent(C.code));toast(L==='pt'?'Link de convite copiado':'Invite link copied')}}
  const cc=$('#cc',el);if(cc)cc.onclick=async()=>{if(await copy(C.code))toast(s.copied);else toast(t().copyFail)}}
 function members(){const m=Object.entries(C.members||{});const box=$('#mem',el);if(!box)return;
  box.innerHTML=`<div class="mem"><span>${esc(C.gmName||'')} <span class="badge">${esc(sc.gm)}</span></span></div>`+(m.length?m.map(([k,v])=>`<div class="mem pc" style="--pc:${pcol(k)}"><span>${esc(v.name||'?')}${k===u.uid?` <span class="muted sm">(${esc(s.you)})</span>`:''}</span>${gm()?`<button class="btn bad sm" data-kick="${esc(k)}" type="button">${esc(s.kick)}</button>`:''}</div>`).join(''):`<p class="empty">${esc(s.noMembers)}</p>`)}
 let PN={},pnT,cardsHook=null,ATT=null;
 function cards(){const box=$('#cards',el);if(!box)return;if(box.contains(document.activeElement)&&document.activeElement.classList.contains('pn'))return;const mem=C.members||{};const list=sheets.filter(x=>mem[x.owner]);
  box.innerHTML=list.length?list.map(x=>`<div class="panel pcb" style="--pc:${pcol(x.owner)}"><a class="sc" href="#/ficha/${encodeURIComponent(x.id)}"><div class="sy${x.ico?' pic':''}">${x.ico&&/^data:image\/(webp|jpeg|png);base64,/.test(x.ico)?`<img src="${x.ico}" alt="" width="56" height="56">`:sym(x.path||'Fool')}</div><div style="min-width:0"><h3>${esc(x.name||t().sheets.unnamed)}</h3><div class="meta">${esc((mem[x.owner]||{}).name||x.ownerName||'')}</div><div class="meta">${esc(pathName(x.path||'Fool'))}${x.seq!==null&&x.seq!==undefined?' · '+esc(N(x.seqName||''))+' · '+x.seq:''}</div>${x.sum&&x.sum.cond?`<span class="badge">${esc(N(x.sum.cond))}</span>`:''}${x.sum&&x.sum.rung?` <span class="badge" style="color:var(--bad)">${esc(s.rung)} ${x.sum.rung}</span>`:''}${digB(x)}</div></a>${statBox(x.sum)}<input type="text" class="pn" data-pn="${esc(x.id)}" maxlength="140" value="${esc(PN[x.id]||'')}" placeholder="${esc(L==='pt'?'Nota do Mestre (só você vê)':'GM note (only you see it)')}" aria-label="${esc(L==='pt'?'Nota do Mestre sobre este personagem':'GM note about this character')}"></div>`).join(''):`<p class="empty">${esc(s.noSheets)}</p>`;if(cardsHook)cardsHook()}
 async function mine(){const box=$('#mine',el);if(!box)return;if(!mySheets){try{mySheets=(await c.store.listSheets()).filter(x=>!x.local)}catch(e){mySheets=[]}}
  if(!mySheets.length){box.innerHTML=`<p class="empty">${esc(s.noCloud)}</p><a class="btn sm" href="#/criar">${esc(t().nav.create)}</a>`;return}
  const cur=mySheets.find(x=>x.campaign===id);
  box.innerHTML=`<label class="f">${esc(s.pick)}<select id="ms"><option value="">—</option>${mySheets.map(x=>`<option value="${esc(x.id)}" ${x.campaign===id?'selected':''}>${esc(x.name||t().sheets.unnamed)} · ${esc(pathName(x.path||'Fool'))}</option>`).join('')}</select></label>${cur?`<a class="btn ghost sm" href="#/ficha/${encodeURIComponent(cur.id)}">${esc(s.open)}</a>`:''}`;
  $('#ms',el).onchange=async e=>{const v=e.target.value;try{for(const x of mySheets.filter(x=>x.campaign===id&&x.id!==v)){await c.store.attachSheet(x.id,null);x.campaign=null}
   if(v){await c.store.attachSheet(v,{id,gm:C.gm});mySheets.find(x=>x.id===v).campaign=id}toast(s.attached);mine()}catch(x){console.error(x);toast(t().sheet.err)}}}
 function feed(){const box=$('#feed',el);if(!box)return;box.innerHTML=rolls.length?rolls.map(r=>`<div class="${fresh.has(r.id)?'new':''} pc" style="--pc:${pcol(r.uid)}"><small>${esc(fmtDate(r.at))} · ${esc(r.name||'')}${r.char?' · '+esc(r.char):''}</small><span class="trw">${esc(r.text)}</span>${rxRow(r,u.uid)}</div>`).join(''):`<p class="empty">${esc(s.noFeed)}</p>`;
  if(L==='pt')loadTr().then(tr=>box.querySelectorAll('.trw').forEach(x=>{x.textContent=tr(x.textContent)})).catch(()=>{})}
 // Registro em texto: cabeçalho com a campanha e a data, rolagens em ordem; corta as mais antigas para caber numa mensagem do Discord.
 async function feedText(){let tr=x=>x;if(L==='pt'){try{tr=await loadTr()}catch(e){}}
  const head=`**${C?C.name:''}** · ${new Date().toLocaleDateString(L==='pt'?'pt-BR':'en-GB')}\n`;const lines=[...rolls].reverse().map(r=>`🎲 **${r.char||r.name||''}**: ${tr(r.text||'')}`);
  let out=[],n=head.length;for(let i=lines.length-1;i>=0;i--){if(n+lines[i].length+1>1950)break;out.unshift(lines[i]);n+=lines[i].length+1}return head+out.join('\n')}
 function danger(){const d=$('#danger',el);const del=gm();d.innerHTML=`${del?`<button class="btn ghost" id="darc" type="button" style="width:100%;margin-bottom:8px">${esc(C&&C.archived?AR().u:AR().a)}</button>`:''}<button class="btn bad" id="dz" type="button" style="width:100%">${esc(del?s.del:s.leave)}</button>`;
  const da=$('#darc',el);if(da)da.onclick=async()=>{const on=!(C&&C.archived);da.disabled=true;try{await c.store.updateCampaign(id,{archived:on});C.archived=on;toast(on?AR().ok:AR().uo);head();danger()}catch(x){console.error(x);toast(t().sheet.err);da.disabled=false}};
  $('#dz',el).onclick=()=>{const DL=L==='pt'?{k:'As fichas dos jogadores continuam com eles; somem a wiki, as notas e as rolagens desta mesa.',t:n=>`Digite o nome da campanha (${n}) para confirmar`}:{k:'Players keep their sheets; this table\'s wiki, notes and rolls are gone.',t:n=>`Type the campaign name (${n}) to confirm`};
   d.innerHTML=`<p style="color:var(--bad)">${esc(del?s.delQ:s.leaveQ)}</p>${del?`<p class="sm">${esc(DL.k)}</p><label class="f sm">${esc(DL.t(C&&C.name||''))}<input type="text" id="dcn" autocomplete="off"></label>`:''}<div class="row"><button class="btn bad sm" id="dy" type="button" ${del?'disabled':''}>${esc(t().sheets.yes.replace(/,.*/,''))}</button><button class="btn ghost sm" id="dn" type="button">${esc(t().sheets.no)}</button></div>`;
   const dcn=$('#dcn',el);if(dcn){const nf=v=>String(v||'').trim().toLowerCase();dcn.oninput=()=>{$('#dy',el).disabled=nf(dcn.value)!==nf(C&&C.name)};dcn.focus()}
   $('#dn',el).onclick=danger;$('#dy',el).onclick=async()=>{try{if(del)await c.store.deleteCampaign(C);else await c.store.leaveCampaign(id);location.hash='#/campanhas'}catch(x){console.error(x);toast(t().sheet.err)}}}}
 el.addEventListener('click',async e=>{const x=e.target.closest('[data-rx]');if(x){const r=rolls.find(q=>q.id===x.dataset.roll);if(!r)return;const cur=(r.rx||{})[u.uid];try{await c.store.reactRoll(id,r.id,cur===x.dataset.rx?null:x.dataset.rx)}catch(er){console.warn(er)}return}const b=e.target.closest('[data-kick]');if(b&&gm()){try{await c.store.kick(id,b.dataset.kick)}catch(x){console.error(x)}}});
}
