// Item 752: preferências da conta valem em qualquer aparelho. Ficam em users/{uid}/meta/prefs (a regra já deixa só o dono ler e
// escrever). Ao entrar, o mais recente ganha: se a conta tem preferências mais novas que as do aparelho, elas são aplicadas aqui;
// depois, cada mudança feita neste aparelho sobe sozinha (conferido a cada poucos segundos, sem gravar nada se não mudou).
import {L,setLang} from './util.js';
const K=['bm-lang','bm-theme','bm-snd','bm-ennames','bm-notips','bm-wm','bm-rdet','bm-vib','bm-adv'];
const rd=()=>{const o={};K.forEach(k=>{try{const v=localStorage.getItem(k);if(v!==null)o[k]=v}catch(e){}});return o};
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const theme=()=>{let k='system';try{k=localStorage.getItem('bm-theme')||'system'}catch(e){}document.documentElement.classList.toggle('paper',k==='paper'||(k==='system'&&matchMedia('(prefers-color-scheme: light)').matches))};
let on=false;
export async function sync(store){if(on)return;on=true;const FB=await store.fb();if(!FB)return;const u=store.user();if(!u)return;
 let at=0;try{at=+localStorage.getItem('bm-prefs-at')||0}catch(e){}
 let cloud=null;try{cloud=await store.getPrefs()}catch(e){console.warn(e)}
 if(cloud&&cloud.v&&(+cloud.at||0)>at){const cur=rd();Object.entries(cloud.v).forEach(([k,v])=>{if(K.includes(k)&&typeof v==='string'){try{localStorage.setItem(k,v)}catch(e){}}});
  try{localStorage.setItem('bm-prefs-at',String(cloud.at))}catch(e){}
  if(cloud.v['bm-lang']&&cloud.v['bm-lang']!==cur['bm-lang']&&cloud.v['bm-lang']!==L)setLang(cloud.v['bm-lang']);
  if(cloud.v['bm-theme']!==cur['bm-theme'])theme()}
 let last=rd();if(!cloud)up();
 async function up(){const v=rd(),t=Date.now();try{await store.setPrefs({v,at:t});localStorage.setItem('bm-prefs-at',String(t));last=v}catch(e){console.warn(e)}}
 setInterval(()=>{if(!store.user())return;const v=rd();if(!same(v,last)){last=v;up()}},5000)}
