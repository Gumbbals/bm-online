// Item 235: aviso quando o Caminho da ficha foi revisado depois da última edição dela. O texto das habilidades já
// vem atualizado; o aviso só diz que houve revisão e leva ao histórico de mudanças daquele Caminho (588).
import {esc,L,core,caminhosIdx} from './util.js';
export async function mount(box,o){if(!box||!o||!o.path)return;try{const [{S},D]=await Promise.all([core(),caminhosIdx()]);const i=S.P.findIndex(p=>p[0]===o.path);const p=D[i];if(!p||!p.rev)return;
 const up=o.updated&&o.updated.toMillis?o.updated.toMillis():+o.updated||0;const rv=new Date(p.rev+'T23:59:59').getTime();if(!up||up>=rv)return;
 const k='bm-rvseen-'+(o.id||'')+'-'+p.rev;try{if(localStorage.getItem(k))return}catch(e){}
 const d=document.createElement('p');d.className='notice rvn sm';const dd=new Date(p.rev+'T12:00').toLocaleDateString(L==='pt'?'pt-BR':'en',{day:'numeric',month:'long'});
 d.innerHTML=`${esc(L==='pt'?`O ${p.pt} foi revisado em ${dd}, depois da última edição desta ficha. O texto das habilidades já está atualizado.`:`The ${p.en} was revised on ${dd}, after this sheet was last edited. Ability text is already up to date.`)} <a href="#/compendio/caminhos/${encodeURIComponent(o.path)}/${o.seq??9}">${esc(L==='pt'?'Ver o que mudou':'See what changed')}</a> <button type="button" class="link sm">${esc(L==='pt'?'Entendi':'Got it')}</button>`;
 d.querySelector('button').onclick=()=>{try{localStorage.setItem(k,'1')}catch(e){}d.remove()};box.prepend(d)}catch(e){}}
