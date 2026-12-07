// Firebase falso, só para os testes locais: Firestore e Auth em memória, guardados no localStorage
// (assim duas abas veem os mesmos dados). Implementa só o que js/store.js usa. Não aplica as regras do Firestore.
const KEY='FAKEFB',AKEY='FAKEAUTH';
const load=()=>{try{return JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){return {}}};
const save=o=>localStorage.setItem(KEY,JSON.stringify(o));
const clone=o=>o==null?o:JSON.parse(JSON.stringify(o));
const ST={__st:1},DF={__df:1};
let seq=0;const rid=()=>Date.now().toString(36)+(seq++).toString(36)+Math.random().toString(36).slice(2,8);
const resolve=(v,old)=>{if(v&&v.__st)return Date.now();if(Array.isArray(v))return v.map(x=>resolve(x));if(v&&typeof v==='object'&&!v.__df){const o={};for(const [k,x] of Object.entries(v)){if(x&&x.__df)continue;o[k]=resolve(x)}return o}return v};
export const initializeApp=c=>({c});
export const initializeFirestore=()=>({fake:true});
export const persistentLocalCache=()=>({});export const persistentMultipleTabManager=()=>({});
export const connectAuthEmulator=()=>{};export const connectFirestoreEmulator=()=>{};
export const serverTimestamp=()=>ST;export const deleteField=()=>DF;
export function collection(db,...segs){if(db&&db.path)segs=[db.path,...segs];return {type:'coll',path:segs.join('/')}}
export function doc(a,...segs){if(a&&a.type==='coll'){const id=segs.length?segs.join('/'):rid();return mk(a.path+'/'+id)}return mk(segs.join('/'))}
const mk=p=>({type:'doc',path:p,id:p.split('/').pop()});
const snapDoc=(path,data)=>({id:path.split('/').pop(),ref:mk(path),exists:()=>data!=null,data:()=>clone(data)});
export async function getDoc(r){return snapDoc(r.path,load()[r.path])}
export function where(f,op,v){return {k:'where',f,op,v}}export function orderBy(f,d){return {k:'order',f,d}}export function limit(n){return {k:'limit',n}}
export function query(c,...cs){return {type:'query',path:c.path,cs}}
const get=(o,f)=>f.split('.').reduce((a,k)=>a==null?a:a[k],o);
function run(q){const all=load(),pre=q.path+'/',depth=q.path.split('/').length+1;
 let rows=Object.entries(all).filter(([p])=>p.startsWith(pre)&&p.split('/').length===depth);
 for(const c of q.cs||[]){if(c.k==='where')rows=rows.filter(([,d])=>{const x=get(d,c.f);return c.op==='=='?x===c.v:c.op==='!='?x!==c.v:c.op==='in'?c.v.includes(x):c.op==='array-contains'?(x||[]).includes(c.v):c.op==='<'?(+x)<(+c.v):true});
  if(c.k==='order')rows.sort((a,b)=>{const x=get(a[1],c.f)??0,y=get(b[1],c.f)??0;return (x>y?1:x<y?-1:0)*(c.d==='desc'?-1:1)});if(c.k==='limit')rows=rows.slice(0,c.n)}
 const docs=rows.map(([p,d])=>snapDoc(p,d));return {docs,empty:!docs.length,size:docs.length,forEach:f=>docs.forEach(f)}}
export async function getDocs(q){return run(q.type==='coll'?{path:q.path,cs:[]}:q)}
function applyUpdate(cur,obj){const o=clone(cur)||{};for(const [k,v] of Object.entries(obj)){const ks=k.split('.');let t=o;for(let i=0;i<ks.length-1;i++){t[ks[i]]=t[ks[i]]&&typeof t[ks[i]]==='object'?t[ks[i]]:{};t=t[ks[i]]}const last=ks[ks.length-1];if(v&&v.__df)delete t[last];else t[last]=resolve(v)}return o}
export async function setDoc(r,data,opt){const all=load();all[r.path]=opt&&opt.merge?applyUpdate(all[r.path],data):resolve(data);save(all);ping()}
export async function updateDoc(r,data){const all=load();if(!all[r.path])throw Object.assign(new Error('not-found'),{code:'not-found'});all[r.path]=applyUpdate(all[r.path],data);save(all);ping()}
export async function deleteDoc(r){const all=load();delete all[r.path];save(all);ping()}
export async function addDoc(c,data){const r=doc(c);await setDoc(r,data);return r}
export function writeBatch(){const ops=[];return {set:(r,d,o)=>ops.push(()=>setDoc(r,d,o)),update:(r,d)=>ops.push(()=>updateDoc(r,d)),delete:r=>ops.push(()=>deleteDoc(r)),commit:async()=>{for(const f of ops)await f()}}}
export async function runTransaction(db,fn){if(!navigator.onLine||window.FAKE_DOWN)throw Object.assign(new Error('unavailable'),{code:'unavailable'});const ops=[];const tx={get:async r=>getDoc(r),update:(r,d)=>{ops.push(()=>updateDoc(r,d));return tx},set:(r,d,o)=>{ops.push(()=>setDoc(r,d,o));return tx},delete:r=>{ops.push(()=>deleteDoc(r));return tx}};
 const res=await fn(tx);for(const f of ops)await f();return res}
const subs=new Set();function ping(){subs.forEach(f=>f())}
addEventListener('storage',e=>{if(e.key===KEY)ping()});
export function onSnapshot(t,cb,err){let last='';const f=async()=>{try{const v=t.type==='doc'?await getDoc(t):await getDocs(t);const sig=JSON.stringify(t.type==='doc'?v.data():v.docs.map(d=>[d.id,d.data()]));if(sig!==last){last=sig;cb(v)}}catch(e){err&&err(e)}};subs.add(f);f();return ()=>subs.delete(f)}
// Auth
export class GoogleAuthProvider{}
const authSubs=new Set();const curU=()=>{try{return JSON.parse(localStorage.getItem(AKEY)||'null')}catch(e){return null}};
const setU=u=>{if(u)localStorage.setItem(AKEY,JSON.stringify(u));else localStorage.removeItem(AKEY);const a=wrap(u);authSubs.forEach(f=>f(a))};
const wrap=u=>u?{...u,providerData:[{providerId:/@test$/.test(u.email||'')?'google.com':'password'}]}:null;
export function getAuth(){return {get currentUser(){return wrap(curU())}}}
export function onAuthStateChanged(a,cb){authSubs.add(cb);setTimeout(()=>cb(wrap(curU())),0);return ()=>authSubs.delete(cb)}
export async function signInWithPopup(){const uid=window.FAKE_UID||'u_test1';setU({uid,displayName:window.FAKE_NAME||'Tester',email:uid+'@test'});return {user:curU()}}
export const signInWithRedirect=signInWithPopup;
export async function signInWithEmailAndPassword(a,e){setU({uid:'u_'+e.split('@')[0],displayName:e.split('@')[0],email:e});return {user:curU()}}
export async function createUserWithEmailAndPassword(a,e){return signInWithEmailAndPassword(a,e)}
export async function updateProfile(u,p){const c=curU();setU({...c,...p})}
export async function sendPasswordResetEmail(){}
export async function signOut(){setU(null)}
// Excluir a conta (item 749): apaga o usuário falso; quem testa pode exigir login recente com window.FAKE_RECENT=false
export async function deleteUser(){if(window.FAKE_RECENT===false)throw Object.assign(new Error('recent'),{code:'auth/requires-recent-login'});localStorage.setItem('FAKEDELETED',(curU()||{}).uid||'');setU(null)}
export async function reauthenticateWithPopup(){window.FAKE_RECENT=true;return {user:curU()}}
export async function reauthenticateWithCredential(u,c){if(c&&c.p==='errada')throw Object.assign(new Error('pw'),{code:'auth/wrong-password'});window.FAKE_RECENT=true;return {user:curU()}}
export const EmailAuthProvider={credential:(e,p)=>({e,p})};
