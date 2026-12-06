// Servidor local que imita o Firebase Hosting: gzip/brotli e os mesmos Cache-Control.
const http=require('http'),fs=require('fs'),path=require('path'),zlib=require('zlib');
const root=path.resolve(process.argv[2]||'../../www'),port=+process.argv[3]||8790;
const T={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.json':'application/json','.svg':'image/svg+xml','.png':'image/png','.webp':'image/webp','.jpg':'image/jpeg','.woff2':'font/woff2','.woff':'font/woff','.webmanifest':'application/manifest+json','.txt':'text/plain','.xml':'application/xml'};
let SEC={};try{const fb=JSON.parse(fs.readFileSync(path.join(root,'firebase.json')));(fb.hosting[0].headers.find(x=>x.source==='**')||{headers:[]}).headers.forEach(x=>SEC[x.key]=x.value)}catch(e){}
// Compressão rápida (qualidade 5) e guardada em memória por arquivo+mtime: o brotli 11 levava ~10 s no caminhos.json e atrasava os testes.
const ZC=new Map();const zc=(f,k,b,fn)=>{const m=fs.statSync(f).mtimeMs,key=k+f,c=ZC.get(key);if(c&&c.m===m)return c.z;const z=fn(b);ZC.set(key,{m,z});return z};
http.createServer((q,s)=>{let u=decodeURIComponent(q.url.split('?')[0]);if(u==='/__test/fakefb.js'){s.writeHead(200,{'Content-Type':'text/javascript; charset=utf-8','Cache-Control':'no-cache'});return s.end(fs.readFileSync(path.join(__dirname,'fakefb.js')))}if(u.endsWith('/'))u+='index.html';const f=path.join(root,u);
 if(!f.startsWith(root)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){s.writeHead(404);return s.end('nf')}
 const ext=path.extname(f),b=fs.readFileSync(f),h={...SEC,'Content-Type':T[ext]||'application/octet-stream','Cache-Control':/\.(js|css|json|html)$/.test(ext)?'no-cache':'max-age=604800'};
 const ae=q.headers['accept-encoding']||'';if(/\.(html|js|css|json|svg|webmanifest|txt|xml)$/.test(ext)&&/br/.test(ae)){h['Content-Encoding']='br';s.writeHead(200,h);return s.end(zc(f,'br',b,x=>zlib.brotliCompressSync(x,{params:{[zlib.constants.BROTLI_PARAM_QUALITY]:5}})))}
 if(/\.(html|js|css|json|svg|webmanifest|txt|xml)$/.test(ext)&&/gzip/.test(ae)){h['Content-Encoding']='gzip';s.writeHead(200,h);return s.end(zc(f,'gz',b,x=>zlib.gzipSync(x,{level:6})))}
 s.writeHead(200,h);s.end(b)}).listen(port,()=>console.log('on',port));
