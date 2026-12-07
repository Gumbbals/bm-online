// Itens 985 e 879: diagnóstico anônimo, desligado por padrão. Só com “Enviar relatórios anônimos” ligado em Conta:
// erros do navegador (mensagem curta, arquivo e linha, sem endereço completo nem texto da ficha) e três medidas de desempenho
// (LCP, CLS, INP) por visita. Vai para o Firestore do próprio site (coleção diag, sem uid, ninguém lê pelo site); nada de terceiros.
const K='bm-diag';
export const on=()=>{try{return localStorage.getItem(K)==='1'}catch(e){return false}};
export function set(v){try{localStorage.setItem(K,v?'1':'0')}catch(e){}}
let st=null,n=0,seen=new Set(),started=false;
let VER='';const ver=()=>VER;
const route=()=>(location.hash.replace(/^#\/?/,'').split('/')[0]||'inicio').slice(0,30);
// tira o que pode identificar alguém: e-mails, endereços completos, números longos e trechos entre aspas
const clean=m=>String(m||'').replace(/\S+@\S+/g,'[email]').replace(/https?:\/\/\S+/g,u=>{try{return new URL(u).pathname.split('/').pop()}catch(e){return '[url]'}}).replace(/\d{6,}/g,'[n]').replace(/(["“'])[^"”']{3,}(["”'])/g,'$1…$2').slice(0,200);
function send(o){if(!st||!on()||n>=6)return;n++;st.addDiag({...o,v:ver(),r:route(),d:matchMedia('(max-width:600px)').matches?'m':'d'}).catch(()=>{})}
function err(m,s,l){const k=m+'|'+s+'|'+l;if(seen.has(k))return;seen.add(k);send({k:'err',m:clean(m),s:String(s||'').split('/').pop().split('?')[0].slice(0,60),l:+l||0})}
export function init(store){st=store;if(started)return;started=true;try{caches.keys().then(k=>{VER=k.find(x=>/^bm-v\d+$/.test(x))||''}).catch(()=>{})}catch(e){}
 addEventListener('error',e=>{if(e.message)err(e.message,e.filename,e.lineno)});
 addEventListener('unhandledrejection',e=>{const r=e.reason;err(r&&(r.message||r.code)||String(r),(r&&r.stack||'').match(/\/([\w.-]+\.js)/)?.[1]||'',0)});
 // desempenho: uma amostra por visita, mandada quando a página sai de vista
 if(!('PerformanceObserver' in self))return;const V={lcp:0,cls:0,inp:0};
 try{new PerformanceObserver(l=>{const e=l.getEntries().pop();if(e)V.lcp=Math.round(e.startTime)}).observe({type:'largest-contentful-paint',buffered:true})}catch(e){}
 try{new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)V.cls+=e.value}).observe({type:'layout-shift',buffered:true})}catch(e){}
 try{new PerformanceObserver(l=>{for(const e of l.getEntries())V.inp=Math.max(V.inp,Math.round(e.duration))}).observe({type:'event',buffered:true,durationThreshold:40})}catch(e){}
 let sent=false;addEventListener('visibilitychange',()=>{if(document.visibilityState==='hidden'&&!sent&&V.lcp){sent=true;send({k:'vit',lcp:V.lcp,cls:Math.round(V.cls*1000)/1000,inp:V.inp})}})}
