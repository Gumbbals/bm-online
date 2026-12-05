// Tradutor EN→PT dos textos gerados pela ficha (mesmo motor da ficha)
let ready=null;
// Mesmos arquivos da ficha (i18n-ui + i18n-long), que ficam no pré-cache e funcionam sem internet
const getJ=u=>fetch(u).then(r=>{if(!r.ok)throw new Error(u+' '+r.status);return r.json()});
export function loadTr(){if(!ready)ready=Promise.all([getJ('data/i18n-ui.json'),getJ('data/i18n-long.json')]).then(([U,Lg])=>{const PT={...U,A:{...U.A,...Lg.A}};return PT}).then(PT=>{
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
const DICE=/^(.*?):? ?(🎲 )?\[?(-?\d+(?:,? -?\d+)*)\]? vs (\d+) → (-?\d+)(.*)$/;
function tr(s){if(!s||!/[A-Za-z]/.test(s))return s;
 const a=A[fnv(s)];if(a)return a;
 if(N[s.trim()])return s.replace(s.trim(),N[s.trim()]);
 let lead=s.match(/^\s*/)[0],trail=s.match(/\s*$/)[0],core=s.trim();
 const bul=core.match(/^([•·\-–]\s+)(.*)$/);if(bul){lead+=bul[1];core=bul[2];const a2=A[fnv(core)];if(a2)return lead+a2+trail}
 const r=seg(core);return r==null?s:lead+r+trail}
function seg(s){const ab=A[fnv(s)];if(ab)return ab;
 const AP='Applied automatically when they fit the roll: ';if(s.startsWith(AP)){const items=s.slice(AP.length).replace(/\.$/,'').split(', ');return T[AP.trim()]+' '+items.map(x=>seg(x)??x).join(', ')+(s.endsWith('.')?'.':'')}
 let m=s.match(/^(\*\*.+?\*\* · )(.*)$/);if(m){const r=seg(m[2]);return r==null?null:m[1]+r}
 m=s.match(DICE);if(m){const lab=m[1].trim();const lt=lab?(seg(lab)??lab):'';const mid=s.slice(m[1].length,s.length-m[6].length);return (lab?s.slice(0,s.indexOf(lab))+lt:m[1])+mid+(m[6]?segTail(m[6]):'')}
 let t=tmpl(s);if(t!=null)return t;
 if(s.includes(' · ')){const ps=s.split(' · ');const out=ps.map(p=>p.trim()?(seg(p.trim())??p):p);return out.join(' · ')}
 const sents=s.split(/(?<=[.!?])\s+(?=[A-Z“"(])/);if(sents.length>1)return sents.map(x=>seg(x)??x).join(' ');
 return null}
function segTail(t){const m=t.match(/^(\W*)(.*?)(\W*)$/);if(!m||!m[2])return t;const r=seg(m[2]);return m[1]+(r??m[2])+m[3]}

return tr});ready.catch(()=>{ready=null});return ready}
