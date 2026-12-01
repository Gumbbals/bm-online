// Testes das regras do Firestore do B&M Online no emulador. Rodar: npx firebase emulators:exec --only firestore --project demo-bm "node test.mjs"
import {initializeTestEnvironment,assertSucceeds,assertFails} from '@firebase/rules-unit-testing';
import {readFileSync} from 'fs';
import {doc,getDoc,setDoc,updateDoc,deleteDoc,collection,getDocs,query,where,addDoc,deleteField} from 'firebase/firestore';
const env=await initializeTestEnvironment({projectId:'demo-bm',firestore:{rules:readFileSync('firestore.rules','utf8'),host:'127.0.0.1',port:8080}});
const db=u=>u?env.authenticatedContext(u).firestore():env.unauthenticatedContext().firestore();
const A=db('alice'),Bo=db('bob'),G=db('gm'),N=db(null);
let pass=0,fail=0;const t=async(name,p)=>{try{await p;pass++;console.log('PASS',name)}catch(e){fail++;console.log('FAIL',name,'—',e.message.split('\n')[0])}};
await env.withSecurityRulesDisabled(async c=>{const d=c.firestore();
 await setDoc(doc(d,'campaigns/c1'),{name:'C',gm:'gm',code:'ABC123',members:{bob:true}});
 await setDoc(doc(d,'sheets/s_gm'),{owner:'alice',gm:'gm',campaign:'c1',data:{}});
 await setDoc(doc(d,'sheets/s_pub'),{owner:'alice',pub:true,data:{}});
 await setDoc(doc(d,'sheets/s_priv'),{owner:'alice',data:{}});
 await setDoc(doc(d,'campaigns/c1/rolls/r1'),{uid:'bob',text:'x',rx:{}});
 await setDoc(doc(d,'showcase/s_pub'),{owner:'alice',likes:{}});
 await setDoc(doc(d,'codes/ABC123'),{c:'c1',gm:'gm'});});
// Fichas
await t('dono cria a própria ficha',assertSucceeds(setDoc(doc(A,'sheets/n1'),{owner:'alice',data:{},rev:0})));
await t('ninguém cria ficha em nome de outro',assertFails(setDoc(doc(Bo,'sheets/n2'),{owner:'alice',data:{}})));
await t('dono lê a própria ficha',assertSucceeds(getDoc(doc(A,'sheets/s_priv'))));
await t('outro usuário não lê ficha privada',assertFails(getDoc(doc(Bo,'sheets/s_priv'))));
await t('anônimo não lê ficha privada',assertFails(getDoc(doc(N,'sheets/s_priv'))));
await t('dono grava (rev, lixeira)',assertSucceeds(updateDoc(doc(A,'sheets/s_priv'),{rev:1,trashed:Date.now()})));
await t('dono restaura da lixeira',assertSucceeds(updateDoc(doc(A,'sheets/s_priv'),{trashed:deleteField()})));
await t('outro usuário não grava',assertFails(updateDoc(doc(Bo,'sheets/s_priv'),{rev:9})));
await t('dono não pode passar a ficha para outro',assertFails(updateDoc(doc(A,'sheets/s_priv'),{owner:'bob'})));
await t('ficha pública: qualquer um lê pelo endereço',assertSucceeds(getDoc(doc(N,'sheets/s_pub'))));
await t('ficha pública não pode ser listada por estranhos',assertFails(getDocs(query(collection(Bo,'sheets'),where('pub','==',true)))));
await t('Mestre da campanha lê a ficha ligada',assertSucceeds(getDoc(doc(G,'sheets/s_gm'))));
await t('Mestre não grava a ficha do jogador',assertFails(updateDoc(doc(G,'sheets/s_gm'),{rev:5})));
await t('dono lista as próprias fichas',assertSucceeds(getDocs(query(collection(A,'sheets'),where('owner','==','alice')))));
await t('outro não exclui',assertFails(deleteDoc(doc(Bo,'sheets/s_priv'))));
await t('dono exclui de vez',assertSucceeds(deleteDoc(doc(A,'sheets/n1'))));
// Campanhas
await t('membro lê a campanha',assertSucceeds(getDoc(doc(Bo,'campaigns/c1'))));
await t('estranho não lê a campanha',assertFails(getDoc(doc(A,'campaigns/c1'))));
await t('jogador entra (só a própria chave)',assertSucceeds(updateDoc(doc(A,'campaigns/c1'),{'members.alice':true})));
await t('jogador não mexe no nome',assertFails(updateDoc(doc(Bo,'campaigns/c1'),{name:'X'})));
await t('jogador não adiciona outro',assertFails(updateDoc(doc(Bo,'campaigns/c1'),{'members.mallory':true})));
await t('Mestre muda o nome',assertSucceeds(updateDoc(doc(G,'campaigns/c1'),{name:'Nova'})));
await t('Mestre não troca o código',assertFails(updateDoc(doc(G,'campaigns/c1'),{code:'ZZZ999'})));
await t('criar campanha com membros prontos é recusado',assertFails(setDoc(doc(A,'campaigns/c2'),{name:'C',gm:'alice',code:'Q',members:{bob:true}})));
await t('jogador não apaga a campanha',assertFails(deleteDoc(doc(Bo,'campaigns/c1'))));
// Rolagens
await t('membro registra rolagem própria',assertSucceeds(addDoc(collection(Bo,'campaigns/c1/rolls'),{uid:'bob',text:'2 sucessos'})));
await t('rolagem em nome de outro é recusada',assertFails(addDoc(collection(Bo,'campaigns/c1/rolls'),{uid:'gm',text:'x'})));
await t('rolagem acima de 600 caracteres é recusada',assertFails(addDoc(collection(Bo,'campaigns/c1/rolls'),{uid:'bob',text:'x'.repeat(601)})));
await t('estranho não registra rolagem',assertFails(addDoc(collection(db('mallory'),'campaigns/c1/rolls'),{uid:'mallory',text:'x'})));
await t('reação só na própria chave',assertSucceeds(updateDoc(doc(Bo,'campaigns/c1/rolls/r1'),{'rx.bob':'fire'})));
await t('reação com valor inválido é recusada',assertFails(updateDoc(doc(Bo,'campaigns/c1/rolls/r1'),{'rx.bob':'hack'})));
await t('Mestre apaga rolagem',assertSucceeds(deleteDoc(doc(G,'campaigns/c1/rolls/r1'))));
// Notas do Mestre
await t('Mestre escreve notas',assertSucceeds(setDoc(doc(G,'campaigns/c1/gm/notes'),{text:'x'})));
await t('jogador não lê notas do Mestre',assertFails(getDoc(doc(Bo,'campaigns/c1/gm/notes'))));
// Vitrine, perfis, códigos, meta
await t('curtir só a própria chave',assertSucceeds(updateDoc(doc(Bo,'showcase/s_pub'),{'likes.bob':true})));
await t('não curte em nome de outro',assertFails(updateDoc(doc(Bo,'showcase/s_pub'),{'likes.gm':true})));
await t('perfil público: qualquer um lê',assertSucceeds(getDoc(doc(N,'profiles/alice'))));
await t('perfil só do próprio dono',assertFails(setDoc(doc(Bo,'profiles/alice'),{uid:'alice',name:'x'})));
await t('código de convite: logado lê',assertSucceeds(getDoc(doc(Bo,'codes/ABC123'))));
await t('código de convite: anônimo não lê',assertFails(getDoc(doc(N,'codes/ABC123'))));
await t('meta do usuário: só o dono',assertFails(getDoc(doc(Bo,'users/alice/meta/profile'))));
console.log(`RESULT ${pass} passed, ${fail} failed`);await env.cleanup();process.exit(fail?1:0);
