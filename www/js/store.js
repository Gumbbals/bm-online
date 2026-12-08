// Camada de dados: fichas locais (navegador) sempre disponíveis; nuvem (Firebase) quando há configuração e login.
const LKEY='bm-site-sheets';
const rid=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,8);
const now=()=>Date.now();
const lread=()=>{try{return JSON.parse(localStorage.getItem(LKEY)||'{}')}catch(e){return {}}};
const lwrite=o=>{try{localStorage.setItem(LKEY,JSON.stringify(o));return true}catch(e){return false}};
const strip=o=>{const {data,...m}=o;return m};

let FB=null,app=null,auth=null,db=null,U=null;const subs=new Set();
export const cloud=()=>!!db;
export const user=()=>U;
export function onUser(f){subs.add(f);f(U)}
const emit=()=>subs.forEach(f=>{try{f(U)}catch(e){console.error(e)}});

export async function init(){
 const cfg=window.BM_FIREBASE;
 if(!cfg||!cfg.apiKey){emit();return 'local'}
 try{
  FB=await import(window.BM_FIREBASE_MODULE||'../vendor/firebase.js');
  app=FB.initializeApp(cfg);auth=FB.getAuth(app);
  try{db=FB.initializeFirestore(app,{localCache:FB.persistentLocalCache({tabManager:FB.persistentMultipleTabManager()})})}catch(e){db=FB.initializeFirestore(app,{})}
  if(window.BM_EMULATOR){FB.connectAuthEmulator(auth,'http://127.0.0.1:9099');FB.connectFirestoreEmulator(db,'127.0.0.1',8080)}
  await new Promise(res=>{setTimeout(res,8000);let first=true;FB.onAuthStateChanged(auth,u=>{try{u?localStorage.setItem('bm-authed','1'):localStorage.removeItem('bm-authed')}catch(e){}U=u?{uid:u.uid,name:u.displayName||(u.email||'').split('@')[0]||'Beyonder',email:u.email||'',photo:u.photoURL||''}:null;emit();if(first){first=false;res()}})});
  return 'cloud'
 }catch(e){console.error('Firebase',e);db=null;emit();return 'local'}
}

// ---------- autenticação ----------
const need=()=>{if(!auth)throw Object.assign(new Error('no-cloud'),{code:'no-cloud'})};
export const signIn={
 async google(){need();const p=new FB.GoogleAuthProvider();try{await FB.signInWithPopup(auth,p)}catch(e){if(e.code==='auth/popup-blocked'||e.code==='auth/operation-not-supported-in-this-environment')return FB.signInWithRedirect(auth,p);throw e}},
 async email(e,p){need();await FB.signInWithEmailAndPassword(auth,e,p)},
 async create(e,p,name){need();const c=await FB.createUserWithEmailAndPassword(auth,e,p);if(name){await FB.updateProfile(c.user,{displayName:name});U={...U,name};emit()}},
 // item 790: o e-mail de recuperação sai no idioma do site (modelos padrão do Firebase em pt-BR ou en)
 async reset(e){need();try{auth.languageCode=localStorage.getItem('bm-lang')==='en'?'en':'pt-BR'}catch(_){}await FB.sendPasswordResetEmail(auth,e)},
 async out(){if(auth)await FB.signOut(auth)}
};
// Item 749: excluir a conta. Confirma a identidade primeiro (Google: janela; e-mail: senha digitada pela pessoa), apaga fichas,
// campanhas que a pessoa mestra, entradas como jogador, perfil público, vitrine e dados do perfil, e por fim o usuário.
// As fichas só deste aparelho continuam no aparelho (não são da conta). Devolve o número de fichas apagadas.
export function isPw(){const cu=auth&&auth.currentUser;const pr=((cu||{}).providerData||[]).map(x=>x.providerId);return pr.includes('password')&&!pr.includes('google.com')}
export async function deleteAccount(pw,onStep){need();const cu=auth.currentUser;if(!cu)throw new Error('no-user');const uid=cu.uid,st=k=>{try{onStep&&onStep(k)}catch(e){}};
 const pr=(cu.providerData||[]).map(x=>x.providerId);
 st('auth');if(pr.includes('password')&&!pr.includes('google.com')){if(!pw)throw Object.assign(new Error('pw'),{code:'need-pw'});await FB.reauthenticateWithCredential(cu,FB.EmailAuthProvider.credential(cu.email,pw))}
 else await FB.reauthenticateWithPopup(cu,new FB.GoogleAuthProvider());
 st('sheets');const sh=await FB.getDocs(FB.query(FB.collection(db,'sheets'),FB.where('owner','==',uid)));
 for(const d of sh.docs){try{await FB.deleteDoc(FB.doc(db,'showcase',d.id))}catch(e){}await FB.deleteDoc(d.ref)}
 st('camps');const ix=await FB.getDocs(FB.collection(db,'users',uid,'camps'));
 for(const d of ix.docs){const id=d.id,role=d.data().role;try{
   if(role==='gm'){const c=await FB.getDoc(FB.doc(db,'campaigns',id));if(c.exists()){try{await FB.deleteDoc(FB.doc(db,'recruit',id))}catch(e){}if(c.data().code)try{await FB.deleteDoc(FB.doc(db,'codes',c.data().code))}catch(e){}await FB.deleteDoc(c.ref)}}
   else if(role==='pending'){try{await FB.deleteDoc(FB.doc(db,'campaigns',id,'req',uid))}catch(e){}}
   else{try{await FB.updateDoc(FB.doc(db,'campaigns',id),{['members.'+uid]:FB.deleteField()})}catch(e){}}}catch(e){console.warn(e)}
  await FB.deleteDoc(d.ref)}
 st('profile');try{await FB.deleteDoc(FB.doc(db,'profiles',uid))}catch(e){}
 try{const m=await FB.getDocs(FB.collection(db,'users',uid,'meta'));for(const d of m.docs)await FB.deleteDoc(d.ref)}catch(e){}
 st('user');await FB.deleteUser(cu);return sh.size}
export async function rename(name){need();await FB.updateProfile(auth.currentUser,{displayName:name});U={...U,name};emit()}

// ---------- fichas ----------
const isLocal=id=>String(id).startsWith('L');
// Versão do registro da ficha (campo v). Subir quando o formato mudar e acrescentar o passo em migrateRec.
export const SV=1;
export function migrateRec(o){if(!o||typeof o!=='object')return o;const r={...o};if(!r.v){r.v=1;if(r.rev==null)r.rev=0}return r}
const TRASH_DAYS=30,TRASH_MS=TRASH_DAYS*864e5;
const isTrash=o=>!!(o&&o.trashed);
const lpurge=all=>{let ch=false;for(const [id,o] of Object.entries(all))if(isTrash(o)&&now()-o.trashed>TRASH_MS){delete all[id];ch=true}return ch};
export const local={
 list(){const all=lread();if(lpurge(all))lwrite(all);return Object.entries(all).filter(([,o])=>!isTrash(o)).map(([id,o])=>({id,local:true,...strip(migrateRec(o))})).sort((a,b)=>(b.updated||0)-(a.updated||0))},
 count(){return Object.values(lread()).filter(o=>!isTrash(o)).length}
};
export async function listSheets(){
 if(!U||!db)return local.list();
 const s=await FB.getDocs(FB.query(FB.collection(db,'sheets'),FB.where('owner','==',U.uid)));
 return s.docs.filter(d=>!isTrash(d.data())).map(d=>({id:d.id,...strip(migrateRec(d.data())),updated:tms(d.data().updated)})).sort((a,b)=>(b.updated||0)-(a.updated||0));
}
// Lixeira: fichas excluídas ficam 30 dias, local e na nuvem, e podem ser restauradas.
export async function listTrash(){
 const out=[];const all=lread();if(lpurge(all))lwrite(all);
 for(const [id,o] of Object.entries(all))if(isTrash(o))out.push({id,local:true,...strip(o)});
 if(U&&db){const s=await FB.getDocs(FB.query(FB.collection(db,'sheets'),FB.where('owner','==',U.uid)));
  for(const d of s.docs){const x=d.data();if(!isTrash(x))continue;if(now()-x.trashed>TRASH_MS){try{await FB.deleteDoc(d.ref)}catch(e){}continue}out.push({id:d.id,...strip(x),updated:tms(x.updated)})}}
 return out.sort((a,b)=>(b.trashed||0)-(a.trashed||0));
}
export const trashLeft=o=>Math.max(0,Math.ceil((TRASH_MS-(now()-(o.trashed||0)))/864e5));
const tms=t=>t&&t.toMillis?t.toMillis():(t||0);
export async function getSheet(id){
 if(isLocal(id)){const o=lread()[id];return o?{id,local:true,...migrateRec(o)}:null}
 need();const d=await FB.getDoc(FB.doc(db,'sheets',id));return d.exists()?{id,...migrateRec(d.data()),updated:tms(d.data().updated)}:null;
}
export async function createSheet(meta,data,where){
 const toCloud=where!=='local'&&U&&db;
 if(!toCloud){const all=lread();const id='L'+rid();all[id]={...meta,data,v:SV,rev:0,created:now(),updated:now()};if(!lwrite(all))throw new Error('quota');return id}
 const r=await FB.addDoc(FB.collection(db,'sheets'),{...meta,data,v:SV,rev:0,owner:U.uid,ownerName:U.name,campaign:null,gm:null,created:FB.serverTimestamp(),updated:FB.serverTimestamp()});
 return r.id;
}
// Gravação com controle de versão: rev é o número da revisão que o editor carregou.
// Se outra aba ou aparelho gravou depois, lança {code:'conflict', theirs} em vez de apagar a outra gravação.
// opt.force grava por cima de propósito. Devolve a nova revisão.
const same=(a,b)=>{try{return JSON.stringify(a)===JSON.stringify(b)}catch(e){return false}};
const conflict=theirs=>Object.assign(new Error('conflict'),{code:'conflict',theirs});
// Item 851: aviso de nuvem fora do ar (aparece quando uma gravação falha com a internet ligada; some na primeira gravação que der certo)
const cloudUp=()=>{if(document.getElementById('cdown'))dispatchEvent(new Event('bm-cloud-up'))};
export async function saveSheet(id,meta,data,opt={}){
 if(isLocal(id)){const all=lread();const cur=all[id];if(!cur)return;const r=cur.rev||0;
  if(opt.rev!=null&&r!==opt.rev&&!opt.force){if(same(cur.data,data))return r;throw conflict({id,local:true,...cur})}
  all[id]={...cur,...meta,data,v:SV,rev:r+1,updated:now()};if(!lwrite(all))throw new Error('quota');return r+1}
 need();const ref=FB.doc(db,'sheets',id);
 if(FB.runTransaction){return FB.runTransaction(db,async tx=>{const snap=await tx.get(ref);const x=snap.exists()?snap.data():{};const r=x.rev||0;
  if(opt.rev!=null&&r!==opt.rev&&!opt.force){if(same(x.data,data))return r;throw conflict({id,...x,updated:tms(x.updated)})}
  tx.update(ref,{...meta,data,v:SV,rev:r+1,ownerName:U.name,updated:FB.serverTimestamp()});return r+1}).then(v=>{cloudUp();backup(id,meta,data).catch(()=>{});return v})}
 await FB.updateDoc(ref,{...meta,data,v:SV,ownerName:U.name,updated:FB.serverTimestamp()});backup(id,meta,data).catch(()=>{});return opt.rev!=null?opt.rev+1:null;
}
// Itens 762 e 763: cópias na nuvem das 10 últimas versões de cada ficha (uma a cada 30 min de edição, no máximo),
// em users/{uid}/meta/bk-<ficha>. Ficam só com o dono; restaurar cria uma ficha nova, sem apagar a atual.
const BKT={};
async function backup(id,meta,data){if(!U||!db)return;const k='bk-'+id;if(BKT[k]&&Date.now()-BKT[k]<18e5)return;
 const r=FB.doc(db,'users',U.uid,'meta',k);let h=[];try{const d=await FB.getDoc(r);if(d.exists())h=d.data().h||[]}catch(e){}
 const last=h[h.length-1];if(last&&Date.now()-last.at<18e5){BKT[k]=last.at;return}
 h.push({at:Date.now(),m:{name:meta.name||'',path:meta.path||'',seq:meta.seq??null,seqName:meta.seqName||'',tier:meta.tier||''},d:data});h=h.slice(-10);
 while(h.length>1&&JSON.stringify(h).length>9e5)h.shift();BKT[k]=Date.now();await FB.setDoc(r,{h})}
export async function listBackups(id){need();const d=await FB.getDoc(FB.doc(db,'users',U.uid,'meta','bk-'+id));return d.exists()?(d.data().h||[]):[]}
export async function deleteSheet(id){
 if(isLocal(id)){const all=lread();if(all[id]){all[id]={...all[id],trashed:now()};lwrite(all)}return}
 need();try{await FB.deleteDoc(FB.doc(db,'showcase',id))}catch(e){}
 await FB.updateDoc(FB.doc(db,'sheets',id),{trashed:now(),pub:false,show:false});
}
// Etiquetas livres da ficha (até 6, 24 caracteres cada); não mexem em rev nem nos dados.
export async function setTags(id,tags){const tg=[...new Set((tags||[]).map(x=>String(x).trim().slice(0,24)).filter(Boolean))].slice(0,6);
 if(isLocal(id)){const all=lread();if(!all[id])return tg;all[id]={...all[id],tags:tg};lwrite(all);return tg}
 need();await FB.updateDoc(FB.doc(db,'sheets',id),{tags:tg});return tg}
// Arquivar: some da lista principal, fica em "Arquivadas"; não mexe em rev nem nos dados.
export async function archiveSheet(id,on){
 if(isLocal(id)){const all=lread();if(!all[id])return;if(on)all[id]={...all[id],archived:now()};else{const {archived,...o}=all[id];all[id]=o}lwrite(all);return}
 need();await FB.updateDoc(FB.doc(db,'sheets',id),{archived:on?now():FB.deleteField()});
}
export async function restoreSheet(id){
 if(isLocal(id)){const all=lread();if(all[id]){const {trashed,...o}=all[id];all[id]=o;lwrite(all)}return}
 need();await FB.updateDoc(FB.doc(db,'sheets',id),{trashed:FB.deleteField()});
}
export async function purgeSheet(id){
 if(isLocal(id)){const all=lread();delete all[id];lwrite(all);return}
 need();try{await FB.deleteDoc(FB.doc(db,'showcase',id))}catch(e){}await FB.deleteDoc(FB.doc(db,'sheets',id));
}
export function watchSheet(id,cb){if(isLocal(id)||!db)return ()=>{};return FB.onSnapshot(FB.doc(db,'sheets',id),d=>cb(d.exists()?{id,...d.data()}:null),e=>console.warn(e))}
export async function importLocal(ids){
 const all=lread();let n=0;
 for(const id of ids){const o=all[id];if(!o||isTrash(o))continue;const {data,created,updated,v,rev,...meta}=o;await createSheet(meta,data,'cloud');delete all[id];n++}
 lwrite(all);return n;
}

// ---------- campanhas (somente nuvem) ----------
const ABC='ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
const mkCode=()=>Array.from({length:6},()=>ABC[Math.floor(Math.random()*ABC.length)]).join('');
export async function myCampaigns(){
 need();if(!U)return [];
 const idx=await FB.getDocs(FB.collection(db,'users',U.uid,'camps'));
 const out=[],gone=[];
 // Item 833: campanha que sumiu (o Mestre excluiu ou tirou o jogador) fica marcada até o jogador ver o aviso
 const goneMark=async d=>{if(d.data().role==='player'){gone.push({id:d.id,name:d.data().cn||''});try{await FB.setDoc(d.ref,{gone:true},{merge:true})}catch(_){}}else{try{await FB.deleteDoc(d.ref)}catch(_){}}};
 for(const d of idx.docs){
  if(d.data().gone){gone.push({id:d.id,name:d.data().cn||''});continue}
  // pedido esperando o Mestre: aprovado vira jogador; recusado (sem pedido e sem acesso) sai da lista
  if(d.data().role==='pending'){try{const c=await FB.getDoc(FB.doc(db,'campaigns',d.id));if(c.exists()&&(c.data().members||{})[U.uid]){await FB.setDoc(d.ref,{role:'player',at:FB.serverTimestamp()});out.push({id:d.id,...c.data(),role:'player'});continue}}catch(e){}
   try{const r=await FB.getDoc(FB.doc(db,'campaigns',d.id,'req',U.uid));if(r.exists()){out.push({id:d.id,name:d.data().cn||r.data().cn||'',role:'pending',created:d.data().at});continue}}catch(e){}
   try{await FB.deleteDoc(d.ref)}catch(_){}continue}
  try{const c=await FB.getDoc(FB.doc(db,'campaigns',d.id));if(c.exists()){const v=c.data();out.push({id:d.id,...v,role:v.gm===U.uid?'gm':'player'});if(v.gm!==U.uid&&v.name&&d.data().cn!==v.name)FB.setDoc(d.ref,{cn:String(v.name).slice(0,80)},{merge:true}).catch(()=>{})}else await goneMark(d)}catch(e){/* sem acesso: o Mestre excluiu ou tirou o jogador */await goneMark(d)}}
 out.sort((a,b)=>tms(b.created)-tms(a.created));out.gone=gone;return out;
}
export async function createCampaign(name,desc){
 need();let code='',tries=0;
 while(tries++<8){code=mkCode();const c=await FB.getDoc(FB.doc(db,'codes',code));if(!c.exists())break}
 const ref=FB.doc(FB.collection(db,'campaigns'));
 const b=FB.writeBatch(db);
 b.set(ref,{name,desc:desc||'',gm:U.uid,gmName:U.name,code,members:{},created:FB.serverTimestamp()});
 b.set(FB.doc(db,'codes',code),{c:ref.id,gm:U.uid,cn:String(name||'').slice(0,80)});
 b.set(FB.doc(db,'users',U.uid,'camps',ref.id),{role:'gm',at:FB.serverTimestamp()});
 await b.commit();return ref.id;
}
export async function joinCampaign(code){
 need();code=String(code||'').toUpperCase().replace(/[^A-Z0-9]/g,'');
 const c=await FB.getDoc(FB.doc(db,'codes',code));if(!c.exists())throw Object.assign(new Error('code'),{code:'bad-code'});
 const cd=c.data(),id=cd.c;
 if(cd.gm===U.uid)return id;
 // itens 605 e 606: convite vencido, mesa cheia (as regras recusam) ou pedido de aprovação ao Mestre
 if(cd.exp&&cd.exp<Date.now())throw Object.assign(new Error('code'),{code:'expired'});
 if(cd.ap){await FB.setDoc(FB.doc(db,'campaigns',id,'req',U.uid),{uid:U.uid,name:String(U.name||'').slice(0,80),k:code,cn:String(cd.cn||'').slice(0,80),at:FB.serverTimestamp()});
  await FB.setDoc(FB.doc(db,'users',U.uid,'camps',id),{role:'pending',cn:String(cd.cn||'').slice(0,80),at:FB.serverTimestamp()});throw Object.assign(new Error('pending'),{code:'pending',id})}
 try{await FB.updateDoc(FB.doc(db,'campaigns',id),{['members.'+U.uid]:{name:U.name,at:now(),k:code}})}catch(e){if(/permission/i.test(String(e.code||e.message)))throw Object.assign(new Error('code'),{code:'closed'});throw e}
 await FB.setDoc(FB.doc(db,'users',U.uid,'camps',id),{role:'player',cn:String(cd.cn||'').slice(0,80),at:FB.serverTimestamp()});
 addLog(id,'join').catch(()=>{});
 return id;
}
// Convite: validade, limite e aprovação (só o Mestre, no documento codes/{code})
export async function getInvite(code){need();const d=await FB.getDoc(FB.doc(db,'codes',code));return d.exists()?d.data():null}
export async function setInvite(code,v){need();await FB.updateDoc(FB.doc(db,'codes',code),v)}
export function watchReqs(campId,cb){need();return FB.onSnapshot(FB.collection(db,'campaigns',campId,'req'),s=>cb(s.docs.map(d=>({id:d.id,...d.data(),at:tms(d.data().at)||now()}))),e=>console.warn(e))}
export async function answerReq(campId,r,yes){need();const b=FB.writeBatch(db);if(yes)b.update(FB.doc(db,'campaigns',campId),{['members.'+r.uid]:{name:String(r.name||'').slice(0,80),at:now()}});b.delete(FB.doc(db,'campaigns',campId,'req',r.uid));await b.commit()}
export async function cancelReq(campId){need();await FB.deleteDoc(FB.doc(db,'campaigns',campId,'req',U.uid));await FB.deleteDoc(FB.doc(db,'users',U.uid,'camps',campId))}
export function watchCampaign(id,cb,err){need();return FB.onSnapshot(FB.doc(db,'campaigns',id),d=>cb(d.exists()?{id,...d.data()}:null),e=>err&&err(e))}
export function watchCampaignSheets(id,cb){need();return FB.onSnapshot(FB.query(FB.collection(db,'sheets'),FB.where('campaign','==',id),FB.where('gm','==',U.uid)),s=>cb(s.docs.filter(d=>!isTrash(d.data())).map(d=>({id:d.id,...d.data()}))),e=>console.warn(e))}
export async function attachSheet(sheetId,camp){
 need();await FB.updateDoc(FB.doc(db,'sheets',sheetId),{campaign:camp?camp.id:null,gm:camp?camp.gm:null});
}
export async function leaveCampaign(id){
 need();const mine=await FB.getDocs(FB.query(FB.collection(db,'sheets'),FB.where('owner','==',U.uid),FB.where('campaign','==',id)));
 for(const d of mine.docs)await FB.updateDoc(d.ref,{campaign:null,gm:null});
 try{await addLog(id,'leave')}catch(_){}
 await FB.updateDoc(FB.doc(db,'campaigns',id),{['members.'+U.uid]:FB.deleteField()});
 await FB.deleteDoc(FB.doc(db,'users',U.uid,'camps',id));
}
export async function kick(id,uid){need();await FB.updateDoc(FB.doc(db,'campaigns',id),{['members.'+uid]:FB.deleteField()});addLog(id,'kick').catch(()=>{})}
// Item 729: anota no registro da campanha quais partes mudaram (sem o conteúdo); mudanças repetidas do mesmo tipo em 5 minutos contam uma vez
const LOGSKIP=/^(ord|req|give|rx|lastRoll|seen|code|advq|scene)$/,LOGT={};
function logKeys(id,patch){const ks=[...new Set(Object.keys(patch||{}).filter(k=>!/(^gmOn$|\.on$|\.act$|^valid\.)/.test(k)).map(k=>k.split('.')[0]).filter(k=>!LOGSKIP.test(k)))];if(!ks.length)return;const k=id+'|'+ks.join(',');if(LOGT[k]&&Date.now()-LOGT[k]<3e5)return;LOGT[k]=Date.now();addLog(id,ks.join(',')).catch(()=>{})}
export async function updateCampaign(id,patch){need();await FB.updateDoc(FB.doc(db,'campaigns',id),patch);logKeys(id,patch)}
export async function dismissGone(id){need();await FB.deleteDoc(FB.doc(db,'users',U.uid,'camps',id))}
export async function deleteCampaign(c){
 // Item 833: apaga também o que fica dentro da campanha (rolagens, diário, notas do Mestre, pedidos), que o documento sozinho não leva
 need();for(const sub of ['rolls','secret','journal','gm','xcard','req','asks','log']){try{const q=await FB.getDocs(FB.collection(db,'campaigns',c.id,sub));for(let i=0;i<q.docs.length;i+=400){const bb=FB.writeBatch(db);q.docs.slice(i,i+400).forEach(d=>bb.delete(d.ref));await bb.commit()}}catch(e){console.warn(sub,e)}}
 const b=FB.writeBatch(db);b.delete(FB.doc(db,'codes',c.code));b.delete(FB.doc(db,'campaigns',c.id));b.delete(FB.doc(db,'users',U.uid,'camps',c.id));await b.commit();
}
// Enquete (itens 667 e 701): um documento do registro com até 5 opções; o voto usa a chave rx do próprio membro, já permitida pela regra.
export async function addPoll(campId,q,opts){need();await FB.addDoc(FB.collection(db,'campaigns',campId,'rolls'),{uid:U.uid,name:U.name,char:'',kind:'poll',opts:opts.slice(0,5).map(x=>String(x).slice(0,80)),text:String(q).slice(0,300),at:FB.serverTimestamp()})}
// Item 666: Diário da mesa
export async function getCampaign(id){need();const d=await FB.getDoc(FB.doc(db,'campaigns',id));return d.exists()?{id,...d.data()}:null}
export async function listJournal(campId){need();const q=await FB.getDocs(FB.query(FB.collection(db,'campaigns',campId,'journal'),FB.orderBy('at','asc')));return q.docs.map(d=>({...d.data(),at:tms(d.data().at)}))}
export function watchJournal(campId,cb){need();return FB.onSnapshot(FB.query(FB.collection(db,'campaigns',campId,'journal'),FB.orderBy('at','desc'),FB.limit(40)),s=>cb(s.docs.map(d=>({id:d.id,...d.data(),at:tms(d.data().at)||now()}))),e=>console.warn(e))}
export async function addJournal(campId,text,char){need();await FB.addDoc(FB.collection(db,'campaigns',campId,'journal'),{uid:U.uid,name:U.name,char:String(char||'').slice(0,80),text:String(text).slice(0,2000),at:FB.serverTimestamp()})}
export async function delJournal(campId,jid){need();await FB.deleteDoc(FB.doc(db,'campaigns',campId,'journal',jid))}
export async function addRoll(campId,text,char){need();await FB.addDoc(FB.collection(db,'campaigns',campId,'rolls'),{uid:U.uid,name:U.name,char:char||'',text:String(text).slice(0,600),at:FB.serverTimestamp()})}
// Rolagens secretas, Cartão X e perguntas ao Mestre (bm-v94): subcoleções com regras próprias (www/firestore.rules)
export async function addSecret(campId,text,char){need();await FB.addDoc(FB.collection(db,'campaigns',campId,'secret'),{uid:U.uid,name:U.name,char:char||'',text:String(text).slice(0,600),at:FB.serverTimestamp()})}
// Itens 695 e 699: sessão zero e consentimento, privados entre o jogador e o Mestre (mesma coleção das mensagens secretas, marcados kind:'s0')
export async function addS0(campId,s0,text){need();await FB.addDoc(FB.collection(db,'campaigns',campId,'secret'),{uid:U.uid,name:U.name,char:'',kind:'s0',s0,text:String(text).slice(0,600),at:FB.serverTimestamp()})}
export function watchSecret(campId,all,cb,err){need();const col=FB.collection(db,'campaigns',campId,'secret');const q=all?FB.query(col,FB.orderBy('at','desc'),FB.limit(30)):FB.query(col,FB.where('uid','==',U.uid),FB.limit(30));
 return FB.onSnapshot(q,s=>cb(s.docs.map(d=>({id:d.id,...d.data(),at:tms(d.data().at)||now()})).sort((a,b)=>b.at-a.at)),e=>{console.warn(e);if(err)err(e)})}
export async function sendX(campId,note){need();const o={at:FB.serverTimestamp()};if(note)o.note=String(note).slice(0,200);await FB.addDoc(FB.collection(db,'campaigns',campId,'xcard'),o)}
export function watchX(campId,cb,err){need();return FB.onSnapshot(FB.query(FB.collection(db,'campaigns',campId,'xcard'),FB.orderBy('at','desc'),FB.limit(20)),s=>cb(s.docs.map(d=>({id:d.id,...d.data(),at:tms(d.data().at)||now()}))),e=>{console.warn(e);if(err)err(e)})}
export async function delSub(campId,sub,id){need();await FB.deleteDoc(FB.doc(db,'campaigns',campId,sub,id))}
export async function addAsk(campId,text,kind,char){need();await FB.addDoc(FB.collection(db,'campaigns',campId,'asks'),{uid:U.uid,name:U.name,char:char||'',kind:kind||'q',text:String(text).slice(0,1000),at:FB.serverTimestamp()})}
export function watchAsks(campId,all,cb,err){need();const col=FB.collection(db,'campaigns',campId,'asks');const q=all?FB.query(col,FB.orderBy('at','desc'),FB.limit(40)):FB.query(col,FB.where('uid','==',U.uid),FB.limit(40));
 return FB.onSnapshot(q,s=>cb(s.docs.map(d=>({id:d.id,...d.data(),at:tms(d.data().at)||now()})).sort((a,b)=>b.at-a.at)),e=>{console.warn(e);if(err)err(e)})}
export async function replyAsk(campId,id,reply,st){need();await FB.updateDoc(FB.doc(db,'campaigns',campId,'asks',id),{reply:String(reply).slice(0,1000),st:st||'ok'})}
export async function olderRolls(campId,beforeMs){need();const s=await FB.getDocs(FB.query(FB.collection(db,'campaigns',campId,'rolls'),FB.where('at','<',new Date(beforeMs)),FB.orderBy('at','desc'),FB.limit(60)));return s.docs.map(d=>({id:d.id,...d.data(),at:tms(d.data().at)||0}))}
export function watchRolls(campId,cb){need();return FB.onSnapshot(FB.query(FB.collection(db,'campaigns',campId,'rolls'),FB.orderBy('at','desc'),FB.limit(60)),s=>cb(s.docs.map(d=>({id:d.id,...d.data(),at:tms(d.data().at)||now()}))),e=>console.warn(e))}
export async function getNotes(campId){need();const d=await FB.getDoc(FB.doc(db,'campaigns',campId,'gm','notes'));return d.exists()?d.data().text||'':''}
export async function setNotes(campId,text){need();await FB.setDoc(FB.doc(db,'campaigns',campId,'gm','notes'),{text})}
export async function getPlayerSheet(id){return getSheet(id)}
export async function getPNotes(campId){need();const d=await FB.getDoc(FB.doc(db,'campaigns',campId,'gm','pnotes'));return d.exists()?(d.data().m||{}):{}}
export async function setPNotes(campId,m){need();await FB.setDoc(FB.doc(db,'campaigns',campId,'gm','pnotes'),{m})}
export async function getAtt(campId){need();const d=await FB.getDoc(FB.doc(db,'campaigns',campId,'gm','att'));return d.exists()?d.data():{list:[]}}
export async function setAtt(campId,v){need();await FB.setDoc(FB.doc(db,'campaigns',campId,'gm','att'),v)}
// Documento genérico do Mestre (campaigns/{c}/gm/{doc}), já restrito a ele pela regra gm/{doc}.
export async function getGm(campId,doc){need();const d=await FB.getDoc(FB.doc(db,'campaigns',campId,'gm',doc));return d.exists()?d.data():null}
export async function setGm(campId,doc,v){need();await FB.setDoc(FB.doc(db,'campaigns',campId,'gm',doc),v)}
export async function getThreats(campId){need();const d=await FB.getDoc(FB.doc(db,'campaigns',campId,'gm','threats'));return d.exists()?(d.data()):{list:[],turn:0,round:1}}
export async function setThreats(campId,v){need();await FB.setDoc(FB.doc(db,'campaigns',campId,'gm','threats'),v)}

// ---------- perfil do site e link público ----------
// Vitrine pública de campanhas recrutando (recruit/{campanha}); a leitura não precisa de conta.
export async function setRecruit(campId,o){need();await FB.setDoc(FB.doc(db,'recruit',campId),{...o,gm:U.uid,gmName:U.name||'',at:Date.now()})}
export async function delRecruit(campId){need();try{await FB.deleteDoc(FB.doc(db,'recruit',campId))}catch(e){}}
export async function getRecruit(campId){if(!db)return null;const d=await FB.getDoc(FB.doc(db,'recruit',campId));return d.exists()?d.data():null}
export async function listRecruit(){if(!db)return [];const s=await FB.getDocs(FB.collection(db,'recruit'));return s.docs.map(d=>({id:d.id,...d.data()})).sort((a,b)=>(b.at||0)-(a.at||0))}
export async function getMetaDoc(k){if(!U||!db)return null;const d=await FB.getDoc(FB.doc(db,'users',U.uid,'meta',k));return d.exists()?d.data():null}
export async function setMetaDoc(k,o){if(!U||!db)return;await FB.setDoc(FB.doc(db,'users',U.uid,'meta',k),o)}
export async function getPrefs(){if(!U||!db)return null;const d=await FB.getDoc(FB.doc(db,'users',U.uid,'meta','prefs'));return d.exists()?d.data():null}
export async function setPrefs(o){if(!U||!db)return;await FB.setDoc(FB.doc(db,'users',U.uid,'meta','prefs'),o)}
export async function fb(){return FB}
// Itens 985 e 879: relatório anônimo de erro ou de desempenho, só quando a pessoa liga em Conta (sem uid, sem texto da ficha)
export async function addDiag(o){if(!U||!db)return;await FB.addDoc(FB.collection(db,'diag'),{...o,at:FB.serverTimestamp()})}
// Item 729: registro de quem mudou o quê na campanha (só o Mestre lê)
export async function addLog(campId,w){if(!U||!db)return;await FB.addDoc(FB.collection(db,'campaigns',campId,'log'),{uid:U.uid,name:String(U.name||'').slice(0,80),w:String(w).slice(0,200),at:FB.serverTimestamp()})}
export function watchLog(campId,cb){need();return FB.onSnapshot(FB.query(FB.collection(db,'campaigns',campId,'log'),FB.orderBy('at','desc'),FB.limit(50)),s=>cb(s.docs.map(d=>({id:d.id,...d.data(),at:tms(d.data().at)||now()}))),e=>console.warn(e))}
export async function getMeta(){if(!U||!db)return null;const d=await FB.getDoc(FB.doc(db,'users',U.uid,'meta','profile'));return d.exists()?d.data():null}
export async function setMeta(o){if(!U||!db)return;await FB.setDoc(FB.doc(db,'users',U.uid,'meta','profile'),o)}
export async function setPublic(id,on){need();if(!on){try{await FB.deleteDoc(FB.doc(db,'showcase',id))}catch(e){}}await FB.updateDoc(FB.doc(db,'sheets',id),on?{pub:true}:{pub:false,show:false})}
export async function getPublicSheet(id){if(!db)return null;const d=await FB.getDoc(FB.doc(db,'sheets',id));return d.exists()&&d.data().pub===true?{id,...d.data()}:null}

// ---------- comunidade: vitrine, curtidas, perfil público, reações ----------
const showMeta=m=>({name:String(m.name||'').slice(0,80),path:m.path||'Fool',seq:m.seq??null,seqName:m.seqName||'',ico:m.ico||''});
export async function setShow(id,meta){need();const r=FB.doc(db,'showcase',id);
 if(!meta){try{await FB.deleteDoc(r)}catch(e){}await FB.updateDoc(FB.doc(db,'sheets',id),{show:false});return}
 await FB.updateDoc(FB.doc(db,'sheets',id),{show:true});
 await FB.setDoc(r,{...showMeta(meta),owner:U.uid,ownerName:U.name,likes:{},at:FB.serverTimestamp()})}
export async function refreshShow(id,meta){if(!U||!db)return;await FB.updateDoc(FB.doc(db,'showcase',id),{...showMeta(meta),ownerName:U.name})}
export async function listShow(uid){if(!db)return [];const c=FB.collection(db,'showcase');
 const s=await FB.getDocs(uid?FB.query(c,FB.where('owner','==',uid)):FB.query(c,FB.orderBy('at','desc'),FB.limit(60)));
 return s.docs.map(d=>({id:d.id,...d.data(),at:tms(d.data().at)})).sort((a,b)=>(b.at||0)-(a.at||0))}
export async function likeShow(id,on){need();await FB.updateDoc(FB.doc(db,'showcase',id),{['likes.'+U.uid]:on?true:FB.deleteField()})}
export async function setProfilePub(o){need();const r=FB.doc(db,'profiles',U.uid);if(!o){await FB.deleteDoc(r);return}await FB.setDoc(r,{...o,uid:U.uid,name:String(U.name||'Beyonder').slice(0,80),at:FB.serverTimestamp()})}
export async function getProfilePub(uid){if(!db)return null;const d=await FB.getDoc(FB.doc(db,'profiles',uid));return d.exists()?{...d.data(),uid}:null}
// Item 454: só o Mestre; motivo vazio desfaz a anulação
export async function voidRoll(campId,rollId,why){need();const w=String(why||'').trim().slice(0,140);await FB.updateDoc(FB.doc(db,'campaigns',campId,'rolls',rollId),{vd:w||FB.deleteField()})}
export async function reactRoll(campId,rollId,k){need();await FB.updateDoc(FB.doc(db,'campaigns',campId,'rolls',rollId),{['rx.'+U.uid]:k||FB.deleteField()})}
