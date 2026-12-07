// ---- B&M Online bridge: active only when the sheet is embedded with ?embed=1 ----
;(function(){
 if(!/[?&]embed=1/.test(location.search))return;
 const H=document.documentElement;H.classList.add('bm-embed','bm-wait');
 // até os dados da ficha chegarem, a ficha fica travada: assim nada digitado antes é sobrescrito pelo carregamento
 const lock=on=>{H.classList.toggle('bm-wait',on);const m=document.querySelector('main');if(m){m.inert=on;on?m.setAttribute('aria-busy','true'):m.removeAttribute('aria-busy')}};
 lock(true);setTimeout(()=>{if(!ready)lock(false)},15000);
 const post=m=>{try{parent.postMessage(Object.assign({bmSheet:1},m),'*')}catch(e){}};
 const KEYS={concept:/^(Table and concept|Mesa e conceito)/,arch:/^(Archetype and Determination|Arquétipo e Determinação)/,path:/^(Pathway and Sequence|Caminho e Sequência)/,attr:/^(Attributes|Atributos)/,abil:/^(Abilities|Habilidades)/,bg:/^(Backgrounds|Antecedentes)/,adv:/^(Advantages and Disadvantages|Vantagens e Desvantagens)/,fix:/^(To fix|A corrigir)/,multi:/^(Multiple pathways|Múltiplos caminhos)/};
 let focusK=null,last='',lastLog=null,ready=false;
 function tag(){document.querySelectorAll('#vbuild > .card').forEach(c=>{if(!c.dataset.k){const h=c.querySelector('h2');const t=(h?h.textContent:'').trim();for(const k in KEYS)if(KEYS[k].test(t)){c.dataset.k=k;break}}
   c.style.display=focusK&&!focusK.includes(c.dataset.k)?'none':''})}
 function info(){const d=D();return {seq:d.seq,name:d.name,path:S.path,tier:S.tier,left:d.left,warns:d.warns.map(w=>document.documentElement.lang==='pt-BR'&&window.BM_tr?window.BM_tr(w):w),warnsEN:d.warns.slice(),acting:!!S.acting,cu:d.T.cu,bgT:d.T.bg,bgTot:d.bgTot,
   ag:d.ag,ab:d.bg,integ:d.integ,free:d.free,cond:d.cond[1],spi:d.spiM,spiCur:S.spi??d.spiM,det:S.det,detT:S.detT,san:S.san||0,rung:S.rung||0,exh:S.exh||0,char:S.name||'',ico:(S.mcf&&S.icoM)||S.ico||''}}
 let lh=0;function hgt(){if(!H.classList.contains('bm-wiz')&&!H.classList.contains('bm-auto'))return;const m=document.querySelector('main');const h=Math.ceil((m?m.getBoundingClientRect().bottom+scrollY:document.documentElement.scrollHeight)+24);if(Math.abs(h-lh)>4){lh=h;post({h})}}
 function push(force){hgt();if(!ready)return;const j=JSON.stringify(S);if(force||j!==last){last=j;post({state:JSON.parse(j),info:info()})}
   const l=S.log&&S.log[0];if(lastLog!==null&&l&&l!==lastLog)post({roll:l,char:S.name||'',ico:(S.mcf&&S.icoM)||S.ico||''});lastLog=l||''}
 const _render=render;render=function(){_render();try{tag()}catch(e){}push()};
 setInterval(()=>push(),1200);
 addEventListener('hashchange',()=>{try{tag()}catch(e){}push()});
 addEventListener('message',e=>{const m=e.data;if(!m||typeof m!=='object')return;
  if(m.bmLoad){S=fromRaw(m.bmLoad);if(!S.attr||!S.abil){S=blank()}fitDmg();ready=true;lastLog=(S.log&&S.log[0])||'';last=JSON.stringify(S);
   if(m.focus!==undefined)focusK=m.focus;H.classList.toggle('bm-wiz',!!m.wiz);H.classList.toggle('bm-auto',!!m.autoH);
   if(m.tab&&location.hash!=='#'+m.tab)location.hash='#'+m.tab;
   // personagem pronto: preenche os pontos de criação com a distribuição sugerida do Caminho, uma vez
   if(S.pregen){delete S.pregen;try{autoBuild()}catch(e){console.warn(e)}}
   render();UND.length=0;RED.length=0;lock(false);post({loaded:1,info:info()})}
  if(m.bmFocus!==undefined){focusK=m.bmFocus;H.classList.toggle('bm-wiz',!!m.wiz);tag();scrollTo(0,0);lh=0;setTimeout(hgt,60)}
  // item 83: Desfazer no passo de Atributos do criador guiado (a barra da ficha fica escondida lá)
  if(m.bmUndo){post({undone:undoRedo(true)})}
  if(m.bmPatch){Object.assign(S,m.bmPatch);fitDmg();render()}
  // item 388: o Mestre trava a Construção durante a sessão (campo lockB da campanha); não fica salvo na ficha
  if(m.bmGmLock!==undefined){window.BM_gmLock=!!m.bmGmLock;window.BM_camp=true;render()}
  if(m.bmHideR!==undefined){window.BM_hideR=!!m.bmHideR;render()}
  // item 679: quando o Mestre mostra a ordem de iniciativa, a ficha do jogador vai para o modo Combate; ao acabar, volta ao modo de antes
  if(m.bmCombat!==undefined){const on=!!m.bmCombat;if(on&&!window.BM_cb&&S._qm!=='c'){S._qmPrev=S._qm||'';S._qm='c';S._qmAuto=1}else if(!on&&window.BM_cb&&S._qmAuto){S._qm=S._qmPrev||'';S._qmAuto=0}window.BM_cb=on;render()}
  // item 167: o item dado a outro personagem sai do inventário e fica no registro
  if(m.bmGaveItem){const g=m.bmGaveItem,x=(S.inv||[])[g.i];if(x&&x.n===g.n){S.inv.splice(g.i,1);S.log.unshift(document.documentElement.lang==='pt-BR'?`Deu ${g.n} para ${g.to}`:`Gave ${g.n} to ${g.to}`);S.log=S.log.slice(0,30);render()}}
  if(Array.isArray(m.bmGive)){window.BM_give=m.bmGive.slice(-40);render()}
  // Pedido de rolagem do Mestre (itens 389 e 621): abre o rolador com a parada pedida e rola
  if(m.bmRoll&&typeof m.bmRoll==='object'){const q=m.bmRoll;if(location.hash!=='#play')location.hash='#play';render();
   setTimeout(()=>{const set=(id,v)=>{const x=document.getElementById(id);if(x&&v!=null&&[...x.options].some(o=>o.value===String(v))){x.value=String(v);x.dispatchEvent(new Event('change',{bubbles:true}))}};
    set('ra',q.a);set('rb',q.ab||'');set('rd',q.d);setTimeout(()=>{const b=document.querySelector('[data-act="roll"]');if(b){b.scrollIntoView({block:'center'});b.click()}},60)},60)}
  if(m.bmGet)post({state:JSON.parse(JSON.stringify(S)),info:info()});
 });
 const st=document.createElement('style');st.textContent=`.bm-wiz header,.bm-wiz .strip,.bm-wiz .foot,.bm-wiz #bmbg,.bm-auto header,.bm-auto .strip,.bm-auto .foot,.bm-auto #bmbg{display:none!important}.bm-wiz main{padding-top:12px}.bm-embed #langbtn,.bm-embed .nosite{display:none!important}.bm-wait main{opacity:.55;transition:opacity .2s}`;document.head.appendChild(st);
 post({ready:1});
})();
