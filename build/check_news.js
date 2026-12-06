// Confere o formato das Novidades (NEWS em www/js/eng.js): [data, [título PT, EN], [[item PT, item EN], ...]], em ordem decrescente.
const s=require('fs').readFileSync(process.argv[2],'utf8');const i=s.indexOf('NEWS=[')+5;let d=0,j=i;for(;j<s.length;j++){const c=s[j];if(c==='['||c==='{'||c==='(')d++;else if(c===']'||c==='}'||c===')'){d--;if(!d)break}else if(c==="'"||c==='"'||c==='`'){const q=c;j++;while(s[j]!==q){if(s[j]==='\\')j++;j++}}}
let N=Function('return '+s.slice(i,j+1))();
// as entradas antigas ficam em www/data/news-old.json (carregadas só na página Novidades)
try{const o=require('path').join(require('path').dirname(process.argv[2]),'..','data','news-old.json');N=N.concat(JSON.parse(require('fs').readFileSync(o,'utf8')))}catch(e){}const bad=[];
N.forEach((n,k)=>{const ok=n.length===3&&/^\d{4}-\d\d-\d\d(T\d\d:\d\d)?$/.test(n[0])&&Array.isArray(n[1])&&n[1].length===2&&n[1].every(x=>typeof x==='string'&&x)&&Array.isArray(n[2])&&n[2].length>0&&n[2].every(b=>Array.isArray(b)&&b.length===2&&b.every(x=>typeof x==='string'&&x.length>3));if(!ok)bad.push(n[0]);if(k&&n[0]>=N[k-1][0])bad.push('ordem '+n[0])});
// Nenhuma novidade com data no futuro (horário de Brasília): as datas são a hora real da publicação.
const fut=N.filter(n=>new Date(n[0].length>10?n[0]+':00-03:00':n[0]+'T00:00:00-03:00').getTime()>Date.now()+36e5).map(n=>'futuro '+n[0]);bad.push(...fut);
console.log(JSON.stringify({n:N.length,bad}))
