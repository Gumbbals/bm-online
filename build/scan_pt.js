// Procura frases em inglês da ficha sem tradução PT (T, B, A ou N). Uso: node scan.js
const fs=require('fs');const R=require('path').join(__dirname,'..')+'/';
const PT=JSON.parse(fs.readFileSync(R+'sheet/i18n/pt_min.json','utf8'));
const src=fs.readFileSync(R+'sheet/src/ficha.shell.html','utf8');
const keys=Object.keys(PT.N).sort((a,b)=>b.length-a.length);
const RX=new RegExp('(?<![A-Za-z])('+keys.map(k=>k.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('|')+')(?![A-Za-z])','g');
const key=s=>s.replace(RX,'{s}').replace(/\d+/g,'{n}');
const fnv=t=>{t=t.replace(/\s+/g,' ').trim();let h=0x811c9dc5;for(let i=0;i<t.length;i++){h^=t.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0}return h.toString(16).padStart(8,'0')};
// texto entre tags em templates e literais simples
const cand=new Set();
for(const m of src.matchAll(/>([^<>`${}]{12,}?)</g))cand.add(m[1].trim());
for(const m of src.matchAll(/'([A-Z][^'\\]{14,})'/g))cand.add(m[1].trim());
let miss=[];
for(const c of cand){if(!/[a-z]{3,} [a-z]{2,} [a-z]{2,}/.test(c))continue;if(/[{}=;]|\$\(|=>|function/.test(c))continue;
 const has=x=>{x=x.trim().replace(/^[•·\-–]\s+/,'');const k=key(x);return PT.T[k]!==undefined||PT.B[k]!==undefined||!!PT.A[fnv(x)]||!!PT.N[x]||/^[{}sn\s\d+\-−/→·,.()%×:\[\]]*$/.test(k)};
 if(has(c))continue;const parts=c.split(/(?<=[.!?])\s+(?=[A-Z“"(])/).flatMap(x=>x.split(' · '));if(parts.length>1&&parts.every(has))continue;miss.push(c)}
console.log(miss.length);if(miss.length)console.log(miss.join('\n'));
