const fs=require('fs');const s=fs.readFileSync(process.argv[2],'utf8');
const pick=n=>{const m=s.match(new RegExp('\\n(?:const )?'+n+'=([\\s\\S]*?);\\n'));if(!m)throw n;return eval('('+m[1]+')')};
const line=n=>{const i=s.indexOf('const '+n+'=');const j=s.indexOf('\n',i);let t=s.slice(i+6+n.length+1,j);t=t.replace(/;$/,'');
 // may contain multiple consts on a line
 return t};
const out={};
for(const n of ['ATTR','ABIL','BG','TIERS','P','SEQ','ARCH','COND','PHYS','BANDS','RUNGS','EXH']){const i=s.indexOf('const '+n+'=');let j=i+('const '+n+'=').length;
 // parse balanced
 let d=0,k=j,inS=null;for(;k<s.length;k++){const c=s[k];if(inS){if(c==='\\'){k++;continue}if(c===inS)inS=null;continue}if(c==='"'||c==="'"||c==='`'){inS=c;continue}if(c==='{'||c==='['||c==='(')d++;if(c==='}'||c===']'||c===')'){d--;if(d===0){k++;break}}}
 out[n]=eval('('+s.slice(j,k)+')')}
fs.writeFileSync(process.argv[3],JSON.stringify(out));console.log(Object.keys(out).map(k=>k+':'+JSON.stringify(out[k]).length).join(' '));
