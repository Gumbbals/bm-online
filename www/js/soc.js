// Comunidade: vitrine de fichas com curtidas, perfil público e mural de apoiadores.
// Tudo aqui é opcional: nada fica público sem o dono ligar, e desligar apaga o que foi publicado.
import {base,$,esc,L,sym,pathName,N,toast,copy,LINKS,fmtDate,core} from './util.js';
import * as eng from './eng.js';

const T=()=>L==='pt'?{
 comH:'Comunidade',comS:'Fichas que os jogadores escolheram mostrar. Só aparece aqui o que o dono colocou na vitrine.',recent:'Recentes',top:'Mais curtidas',
 empty:'A vitrine ainda está vazia. Abra uma ficha sua, toque em Compartilhar e depois em Mostrar na vitrine.',mine:'Minhas fichas',by:'de',like:'Curtir',unlike:'Tirar curtida',likes:n=>n===1?'1 curtida':n+' curtidas',needLogin:'Entre na sua conta para curtir.',
 open:'Ver ficha',noCloud:'A vitrine precisa do site conectado à nuvem.',noSeq:'Sem poção',
 showBtn:'Mostrar na vitrine',showStop:'Tirar da vitrine',showOn:'Ficha na vitrine da Comunidade.',showOff:'Ficha fora da vitrine.',showFail:'Não foi possível mudar a vitrine. Tente de novo.',
 ppH:'Perfil público',ppP:'Desligado, ninguém vê o seu perfil. Ligado, quem tiver o link vê seu nome de exibição, título, nível, conquistas e as fichas que você pôs na vitrine. Seu e-mail nunca aparece.',
 ppOn:'Tornar meu perfil público',ppOff:'Deixar meu perfil privado',ppCopy:'Copiar link do perfil',ppCopied:'Link do perfil copiado',ppIsOn:'Seu perfil está público.',ppIsOff:'Seu perfil está privado.',ppNeed:'Entre na sua conta para ter um perfil público.',ppFail:'Não foi possível mudar o perfil. Tente de novo.',
 uNo:'Este perfil não é público ou não existe.',uLvl:n=>`Nível ${n}`,uAch:'Conquistas',uAchN:n=>n===1?'1 conquista':n+' conquistas',uSheets:'Fichas na vitrine',uNoSheets:'Nenhuma ficha na vitrine.',uDays:'Dias de visita',uRead:'Sequências lidas',uBest:'Maior sequência de dias',uCom:'Ver a Comunidade',
 supH:'Mural de apoiadores',supS:'Beyonders & Mysteries é feito por fãs e distribuído de graça. Quem apoia ajuda a manter o site no ar e os próximos volumes saindo.',supEmpty:'O mural está esperando o primeiro nome.',supHow:'Os nomes entram aqui com a autorização de cada apoiador. Apoiou e quer aparecer? Avise no Discord.',supA:'Apoiar pelo Ko-fi',supL:'Apoiar pelo LivePix (só Brasil)',supNote:'O Ko-fi serve para o público geral; o LivePix funciona apenas para brasileiros.',supOld:'Já apoia pelo Apoia.se? Nada muda: o link antigo continua valendo.',
}:{
 comH:'Community',comS:'Sheets players chose to show. Only what the owner put in the showcase appears here.',recent:'Recent',top:'Most liked',
 empty:'The showcase is still empty. Open one of your sheets, tap Share and then Show in the showcase.',mine:'My sheets',by:'by',like:'Like',unlike:'Remove like',likes:n=>n===1?'1 like':n+' likes',needLogin:'Sign in to like sheets.',
 open:'View sheet',noCloud:'The showcase needs the site connected to the cloud.',noSeq:'No potion',
 showBtn:'Show in the showcase',showStop:'Remove from the showcase',showOn:'Sheet is in the Community showcase.',showOff:'Sheet removed from the showcase.',showFail:'Could not change the showcase. Try again.',
 ppH:'Public profile',ppP:'Off, no one sees your profile. On, anyone with the link sees your display name, title, level, achievements and the sheets you put in the showcase. Your email is never shown.',
 ppOn:'Make my profile public',ppOff:'Make my profile private',ppCopy:'Copy profile link',ppCopied:'Profile link copied',ppIsOn:'Your profile is public.',ppIsOff:'Your profile is private.',ppNeed:'Sign in to have a public profile.',ppFail:'Could not change the profile. Try again.',
 uNo:'This profile is not public or does not exist.',uLvl:n=>`Level ${n}`,uAch:'Achievements',uAchN:n=>n===1?'1 achievement':n+' achievements',uSheets:'Sheets in the showcase',uNoSheets:'No sheets in the showcase.',uDays:'Days visited',uRead:'Sequences read',uBest:'Longest run of days',uCom:'See the Community',
 supH:'Supporters wall',supS:'Beyonders & Mysteries is made by fans and given away for free. Supporters help keep the site online and the next volumes coming.',supEmpty:'The wall is waiting for its first name.',supHow:'Names are added here with each supporter\'s permission. Supported and want to appear? Tell us on Discord.',supA:'Support on Ko-fi',supL:'Support on LivePix (Brazil only)',supNote:'Ko-fi works for supporters anywhere in the world.',supOld:'Already supporting on Apoia.se? Nothing changes: the old link still works.',
};
export const tx=T;
const okIco=x=>x&&/^data:image\/(webp|jpeg|png);base64,/.test(x);
const HEART='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 20s-7-4.4-7-9.6A3.9 3.900 0 0 1 12 8a3.900 3.900 0 0 1 7 2.400C19 15.600 12 20 12 20z" fill="var(--f,none)" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>';
const nLikes=x=>Object.keys(x.likes||{}).length;

function card(x,uid,s){const n=nLikes(x),mine=!!(uid&&(x.likes||{})[uid]),has=x.seq!==null&&x.seq!==undefined;
 return `<article class="panel shw" data-id="${esc(x.id)}"><a class="sc" href="#/ver/${encodeURIComponent(x.id)}" aria-label="${esc(s.open)}: ${esc(x.name||'Beyonder')}"><div class="sy${okIco(x.ico)?' pic':''}">${okIco(x.ico)?`<img src="${x.ico}" alt="" width="64" height="64">`:sym(x.path||'Fool')}</div><div style="min-width:0"><h3>${esc(x.name||'Beyonder')}</h3><div class="meta">${esc(pathName(x.path||'Fool'))}</div><div class="meta">${has?esc((L==='pt'?'Sequência ':'Sequence ')+x.seq+' · '+N(x.seqName||'')):esc(s.noSeq)}</div></div></a>
 <div class="shwf"><a class="muted sm" href="#/u/${encodeURIComponent(x.owner)}">${esc(s.by)} ${esc(x.ownerName||'?')}</a><button type="button" class="likeb" data-like="${esc(x.id)}" aria-pressed="${mine}" aria-label="${esc(mine?s.unlike:s.like)}: ${esc(x.name||'Beyonder')}. ${esc(s.likes(n))}">${HEART}<b>${n}</b></button></div></article>`}

function bindLikes(el,c,get,redraw){const s=T();el.addEventListener('click',async e=>{const b=e.target.closest('[data-like]');if(!b)return;const u=c.store.user();if(!u){toast(s.needLogin);return}
 const x=get(b.dataset.like);if(!x)return;x.likes=x.likes||{};const on=!x.likes[u.uid];if(on)x.likes[u.uid]=true;else delete x.likes[u.uid];redraw();
 try{await c.store.likeShow(x.id,on);if(on)dispatchEvent(new CustomEvent('bm-ev',{detail:{k:'like'}}))}catch(er){console.warn(er);if(on)delete x.likes[u.uid];else x.likes[u.uid]=true;redraw();toast(s.showFail)}})}

export async function community(el,_,c){const s=T();
 el.innerHTML=`${eng.banner('backlund-city',s.comH)}<div class="head"><div><div class="kick">B&amp;M Online</div><h1>${esc(s.comH)}</h1><p class="sub">${esc(s.comS)}</p></div><div class="row"><a class="btn ghost sm" href="#/fichas">${esc(s.mine)}</a><a class="btn ghost sm" href="#/apoiadores">${esc(s.supH)}</a></div></div><div id="cb"><p class="empty"><span class="spin"></span></p></div>`;
 const box=$('#cb',el);if(c.mode!=='cloud'){box.innerHTML=`<p class="notice">${esc(s.noCloud)}</p>`;return}
 let list=[];try{list=await c.store.listShow()}catch(e){console.warn(e)}
 let sort='recent';
 const draw=()=>{const u=c.store.user();const l=[...list].sort(sort==='top'?(a,b)=>nLikes(b)-nLikes(a)||(b.at||0)-(a.at||0):(a,b)=>(b.at||0)-(a.at||0));
  box.innerHTML=list.length?`<div class="chips" role="group" aria-label="${esc(s.comH)}" style="margin-bottom:16px"><button class="chip" type="button" data-so="recent" aria-pressed="${sort==='recent'}">${esc(s.recent)}</button><button class="chip" type="button" data-so="top" aria-pressed="${sort==='top'}">${esc(s.top)}</button></div><div class="grid">${l.map(x=>card(x,u&&u.uid,s)).join('')}</div>`:`<p class="empty">${esc(s.empty)}</p>`};
 box.addEventListener('click',e=>{const b=e.target.closest('[data-so]');if(b){sort=b.dataset.so;draw();const n=box.querySelector(`[data-so="${sort}"]`);if(n)n.focus()}});
 bindLikes(box,c,id=>list.find(x=>x.id===id),draw);draw()}

export async function publicProfile(el,[uid],c){const s=T();let p=null,list=[];
 if(c.mode==='cloud'&&uid){try{p=await c.store.getProfilePub(uid)}catch(e){}}
 if(!p){el.innerHTML=`<h1 class="sr">${esc(s.ppH)}</h1><p class="notice bad">${esc(s.uNo)}</p><a class="btn ghost" href="#/comunidade">${esc(s.uCom)}</a>`;return}
 try{list=await c.store.listShow(uid)}catch(e){}
 let SYM=null;if(p.av){try{SYM=(await core()).SYM}catch(e){}}
 let SB={};if(p.sb){try{SB=(await fetch('data/selos.json',{cache:'no-cache'}).then(r=>r.json()))[uid]||{}}catch(e){}}
 const sbH=[SB.ap?(L==='pt'?'Apoiador':'Supporter'):'',SB.er?(L==='pt'?'Relatou errata':'Errata reporter'):''].filter(Boolean).map(t=>`<span class="badge">${esc(t)}</span>`).join(' ');
 const A=eng.achList(),got=A.filter(a=>(p.ach||{})[a.id]);const lv=Math.max(0,Math.min(9,+p.lv||0));
 el.innerHTML=`${eng.banner('sefirah-castle')}<div class="head"><div><div class="kick">${esc(s.ppH)}</div><h1>${p.av&&SYM?sym(p.av,'ppav'):''}${esc(p.name||'Beyonder')}</h1>${sbH?`<p class="pfsb">${sbH}</p>`:''}${(p.camps||[]).length?`<p class="sm">${esc(L==='pt'?'Joga em':'Plays in')}: ${esc(p.camps.join(', '))}</p>`:''}<p class="sub">${esc(p.title||eng.e().levels[lv])} · ${esc(s.uLvl(lv+1))}</p></div><a class="btn ghost sm" href="#/comunidade">${esc(s.uCom)}</a></div>
 <dl class="pf-stats"><div><dt>${esc(s.uAch)}</dt><dd>${got.length}</dd></div><div><dt>${esc(s.uDays)}</dt><dd>${+p.days||1}</dd></div><div><dt>${esc(s.uBest)}</dt><dd>${+p.best||1}</dd></div><div><dt>${esc(s.uRead)}</dt><dd>${+p.read||0}</dd></div></dl>
 <section><div class="pf-h"><h2>${esc(s.uSheets)}</h2></div><div id="us">${list.length?`<div class="grid">${list.map(x=>card(x,(c.store.user()||{}).uid,s)).join('')}</div>`:`<p class="empty">${esc(s.uNoSheets)}</p>`}</div></section>
 <section><div class="pf-h"><h2>${esc(s.uAch)}</h2><span class="muted">${esc(s.uAchN(got.length))}</span></div>${got.length?`<ul class="achs">${got.map(a=>`<li class="got"><span class="am" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg></span><span><b>${esc(a.name)}</b><span class="muted sm">${esc(a.desc)}</span></span></li>`).join('')}</ul>`:''}</section>`;
 const us=$('#us',el);const redraw=()=>{us.innerHTML=`<div class="grid">${list.map(x=>card(x,(c.store.user()||{}).uid,s)).join('')}</div>`};bindLikes(us,c,id=>list.find(x=>x.id===id),redraw)}

// Painel "Perfil público" dentro da página de perfil.
export function profilePanel(box,c){const s=T();const u=c.store.user();
 if(c.mode!=='cloud'||!u){box.innerHTML=`<div class="panel"><h2>${esc(s.ppH)}</h2><p class="sub sm">${esc(s.ppP)}</p><p class="muted">${esc(s.ppNeed)}</p><a class="btn ghost sm" href="#/entrar">${esc(L==='pt'?'Entrar':'Sign in')}</a></div>`;return}
 const draw=()=>{const on=!!eng.prof().pub;box.innerHTML=`<div class="panel"><h2>${esc(s.ppH)}</h2><p class="sub sm">${esc(s.ppP)}</p><p class="${on?'status ok':'muted'}" id="pps">${esc(on?s.ppIsOn:s.ppIsOff)}</p><div class="row"><button class="btn ${on?'ghost':''} sm" type="button" id="ppt" aria-pressed="${on}">${esc(on?s.ppOff:s.ppOn)}</button>${on?`<button class="btn ghost sm" type="button" id="ppc">${esc(s.ppCopy)}</button><a class="btn ghost sm" href="#/u/${encodeURIComponent(u.uid)}">${esc(L==='pt'?'Ver como os outros veem':'See it as others do')}</a>`:''}</div></div>`;
  if(on){const p=eng.prof(),pt=L==='pt';core().then(({SYM})=>{const d=document.createElement('div');d.className='ppopt';d.style.marginTop='12px';
   d.innerHTML=`<label class="sm">${pt?'Símbolo do perfil':'Profile symbol'} <select id="ppav"><option value="">${pt?'Nenhum':'None'}</option>${Object.keys(SYM).map(k=>`<option value="${esc(k)}" ${p.av===k?'selected':''}>${esc(pathName(k))}</option>`).join('')}</select></label>
   <label class="sm" style="display:block;margin-top:8px"><input type="checkbox" id="ppsb" ${p.showB?'checked':''}> ${pt?'Mostrar meus selos (apoiador, relatou errata), se eu tiver':'Show my badges (supporter, errata reporter), if I have any'}</label>
   <label class="sm" style="display:block;margin-top:8px"><input type="checkbox" id="ppcm" ${p.showC?'checked':''}> ${pt?'Mostrar os nomes das campanhas em que jogo':'Show the names of the campaigns I play in'}</label>`;box.querySelector('.panel').append(d);
   d.querySelector('#ppav').onchange=e=>eng.setPubOpt(c.store,{av:e.target.value}).catch(()=>toast(s.ppFail));
   d.querySelector('#ppsb').onchange=e=>eng.setPubOpt(c.store,{showB:e.target.checked}).catch(()=>toast(s.ppFail));
   d.querySelector('#ppcm').onchange=async e=>{let cn=[];if(e.target.checked){try{cn=(await c.store.myCampaigns()).filter(x=>x.role==='player'&&!x.archived).map(x=>String(x.name||'').slice(0,60)).filter(Boolean)}catch(x){}}eng.setPubOpt(c.store,{showC:e.target.checked,cn}).catch(()=>toast(s.ppFail))}}).catch(()=>{})}
  $('#ppt',box).onclick=async e=>{e.target.disabled=true;try{await eng.setPublic(c.store,!on);draw();$('#ppt',box).focus()}catch(x){console.warn(x);toast(s.ppFail);e.target.disabled=false}};
  const cp=$('#ppc',box);if(cp)cp.onclick=async()=>{if(await copy(base()+'#/u/'+encodeURIComponent(u.uid)))toast(s.ppCopied)}};
 draw()}

export async function supporters(el){const s=T();let list=[];try{const r=await fetch('data/apoiadores.json',{cache:'no-cache'});if(r.ok)list=await r.json()}catch(e){}
 if(!Array.isArray(list))list=[];
 el.innerHTML=`${eng.banner('spirit-world')}<div class="head"><div><div class="kick">B&amp;M Online</div><h1>${esc(s.supH)}</h1><p class="sub">${esc(s.supS)}</p></div></div>
 <div class="row" style="margin-bottom:10px"><a class="btn" href="${LINKS.kofi}" target="_blank" rel="noopener">${esc(s.supA)}</a>${L==='pt'?`<a class="btn ghost" href="${LINKS.live}" target="_blank" rel="noopener">${esc(s.supL)}</a>`:''}</div><p class="muted sm" style="margin-bottom:26px">${esc(s.supNote)} <a href="${LINKS.apoia}" target="_blank" rel="noopener">${esc(s.supOld)}</a></p>
 ${list.length?`<ul class="wall">${list.map(x=>`<li><b>${esc(String(x.name||''))}</b>${x.note?`<span class="muted sm">${esc(String(x.note))}</span>`:''}</li>`).join('')}</ul>`:`<p class="empty">${esc(s.supEmpty)}</p>`}<p class="sub sm" style="margin-top:22px">${esc(s.supHow)}</p>`}
