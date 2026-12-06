/* ---- EN / PT-BR: the sheet is built in English; Portuguese is applied on top of what is rendered ---- */
(function(){
const PT=window.BM_PT;if(!PT)return;
let L='en';try{const s=localStorage.getItem('bm-sheet-lang');if(s==='pt'||s==='en')L=s}catch(e){}
const N=PT.N,T=PT.T,B=PT.B,A=PT.A;
const keys=Object.keys(N).sort((a,b)=>b.length-a.length);
const RX=new RegExp('(?<![A-Za-z])('+keys.map(k=>k.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('|')+')(?![A-Za-z])','g');
const ONLYPH=/^[{}sn\s\d+\-−/→·,.()%×:\[\]🎲]*$/;
const fnv=t=>{t=t.replace(/\s+/g,' ').trim();let h=0x811c9dc5;for(let i=0;i<t.length;i++){h^=t.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0}return h.toString(16).padStart(8,'0')};
function tmpl(s){const pos=[];s.replace(RX,(m,_,i)=>{pos.push([i,'s',m]);return m});
 const tmp=s.replace(RX,m=>'\u0001'.repeat(m.length));tmp.replace(/\d+/g,(m,i)=>{pos.push([i,'n',m]);return m});pos.sort((a,b)=>a[0]-b[0]);
 const key=s.replace(RX,'{s}').replace(/\d+/g,'{n}');let pt=T[key]??B[key],onlyN=false;
 if(pt===undefined){const k2=s.replace(/\d+/g,'{n}');if(B[k2]!==undefined||T[k2]!==undefined){pt=T[k2]??B[k2];onlyN=true}}
 if(pt===undefined&&/[-−]\d/.test(s)){const s2=s.replace(/[-−](\d)/g,'$1');const r=tmpl(s2);if(r!=null){const signs=[...s.matchAll(/([-−]?)\d+/g)].map(x=>x[1]);let i=0;return r.replace(/\d+/g,d=>(signs[i++]||'')+d)}}
 if(pt===undefined){if(ONLYPH.test(key))pt=key;else return null}
 const ss=pos.filter(p=>p[1]==='s').map(p=>N[p[2]]||p[2]),nn=pos.filter(p=>p[1]==='n').map(p=>p[2]);let a=0,b=0;
 return pt.replace(/\{s\}|\{n\}/g,m=>m==='{s}'?(onlyN?m:(ss[a++]??'')):(nn[b++]??''))}
const DICE=/^(.*?):? ?(🎲 )?\[?(-?\d+(?:,? -?\d+)*|no dice)\]? vs (\d+) → (-?\d+)(.*)$/;
function tr(s){if(!s||!/[A-Za-z]/.test(s))return s;
 const a=A[fnv(s)];if(a)return a;
 if(N[s.trim()])return s.replace(s.trim(),N[s.trim()]);
 let lead=s.match(/^\s*/)[0],trail=s.match(/\s*$/)[0],core=s.trim();
 const bul=core.match(/^([•·\-–]\s+)(.*)$/);if(bul){lead+=bul[1];core=bul[2];const a2=A[fnv(core)];if(a2)return lead+a2+trail}
 const r=seg(core);return r==null?s:lead+r+trail}
function seg(s){const ab=A[fnv(s)];if(ab)return ab;
 const AP='Applied automatically when they fit the roll: ';if(s.startsWith(AP)){const items=s.slice(AP.length).replace(/\.$/,'').split(', ');return T[AP.trim()]+' '+items.map(x=>seg(x)??x).join(', ')+(s.endsWith('.')?'.':'')}
 let m=s.match(/^(\*\*.+?\*\* · )(.*)$/);if(m){const r=seg(m[2]);return r==null?null:m[1]+r}
 m=s.match(DICE);if(m){const lab=m[1].trim();const lt=lab?(seg(lab)??lab):'';const mid=s.slice(m[1].length,s.length-m[6].length).replace('no dice','nenhum dado');return (lab?s.slice(0,s.indexOf(lab))+lt:m[1])+mid+(m[6]?segTail(m[6]):'')}
 let t=tmpl(s);if(t!=null)return t;
 if(s.includes(' · ')){const ps=s.split(' · ');const out=ps.map(p=>p.trim()?(seg(p.trim())??p):p);return out.join(' · ')}
 let c=s.match(/^([A-Z][A-Za-z ]{1,30}): (.+)$/);if(c){const l=A[fnv(c[1])]||N[c[1]],r=seg(c[2]);if(l&&r!=null)return l+': '+r}
 if(s.includes(', ')){const ps=s.split(', ');const out=ps.map(p=>p.trim()?(A[fnv(p.trim())]||N[p.trim()]||tmpl(p.trim())):p);if(out.every(x=>x!=null)&&out.some((x,i)=>x!==ps[i]))return out.join(', ')}
 // “Força (Exaustão 2 −3d, Mítico +2d)”: traduz o rótulo e cada modificador entre parênteses separadamente
 m=s.match(/^(.+?) \(([^()]+)\)$/);if(m){const a=seg(m[1]),b=m[2].split(', ').map(x=>seg(x));if(a!=null&&b.every(x=>x!=null))return a+' ('+b.join(', ')+')'}
 const sents=s.split(/(?<=[.!?])\s+(?=[A-Z“"(])/);if(sents.length>1)return sents.map(x=>seg(x)??x).join(' ');
 return null}
function segTail(t){const m=t.match(/^(\W*)(.*?)(\W*)$/);if(!m||!m[2])return t;const r=seg(m[2]);return m[1]+(r??m[2])+m[3]}
window.BM_tr=tr;
const ORIG=new WeakMap(),AORIG=new WeakMap(),LAST=new WeakMap();
function apply(root){root=root||document.body;
 const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;const list=[];
 while(n=w.nextNode()){const p=n.parentElement;if(!p||p.closest('script,style,textarea,[contenteditable],#bmbg,[data-noi18n]'))continue;list.push(n)}
 for(const n of list){if(!ORIG.has(n)||(LAST.has(n)&&n.data!==LAST.get(n)))ORIG.set(n,n.data);const o=ORIG.get(n);const v=L==='pt'?tr(o):o;if(n.data!==v)n.data=v;LAST.set(n,v)}
 root.querySelectorAll('option').forEach(o=>{if(!o.hasAttribute('value'))o.setAttribute('value',ORIG.get(o.firstChild)??o.textContent)});
 root.querySelectorAll('[placeholder],[title],[aria-label],optgroup[label]').forEach(e=>{let m=AORIG.get(e);if(!m){m={};['placeholder','title','aria-label','label'].forEach(k=>{if(e.hasAttribute(k))m[k]=e.getAttribute(k)});AORIG.set(e,m)}
  for(const k in m){const v=L==='pt'?tr(m[k]):m[k];if(e.getAttribute(k)!==v)e.setAttribute(k,v)}})}
let busy=false;
const mo=new MutationObserver(recs=>{if(busy)return;busy=true;try{const roots=new Set();recs.forEach(r=>{if(r.type==='characterData'){const p=r.target.parentElement;if(p)roots.add(p)}else roots.add(r.target)});
 if(L==='pt')roots.forEach(r=>{if(r.isConnected)apply(r.nodeType===1?r:r.parentElement)});mo.takeRecords()}finally{busy=false}});
function btn(){let b=document.getElementById('langbtn');if(!b){b=document.createElement('button');b.id='langbtn';b.type='button';b.setAttribute('data-noi18n','');b.className='langbtn';
  const r=document.querySelector('.strip button[data-act=rules]');(r?r.parentNode:document.querySelector('.strip .wrap')).insertBefore(b,r?r.nextSibling:null);
  b.addEventListener('click',()=>set(L==='en'?'pt':'en'))}
 b.innerHTML=`<span class="${L==='en'?'on':''}">EN</span><span class="${L==='pt'?'on':''}">PT-BR</span>`;b.setAttribute('aria-label',L==='en'?'Mudar para português':'Switch to English');b.title=b.getAttribute('aria-label')}
function set(l){L=l;try{localStorage.setItem('bm-sheet-lang',l)}catch(e){}document.documentElement.lang=l==='pt'?'pt-BR':'en';btn();busy=true;try{apply(document.body);mo.takeRecords()}finally{busy=false}}
window.BM_setLang=set;
addEventListener('message',e=>{const d=e.data;if(d&&d.bmLang&&(d.bmLang==='pt'||d.bmLang==='en'))set(d.bmLang)});
function start(){btn();set(L);mo.observe(document.body,{childList:true,subtree:true,characterData:true})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
