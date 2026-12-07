// Retorno diário, perfil, conquistas, coleção, teste de Caminho, comparador, cartão de personagem e novidades.
// Tudo fica no navegador (localStorage 'bm-prof'). Nada aqui pune ausência nem pede nada em troca.
import {$,$$,esc,L,core,caminhos,caminhosIdx,caminho,sym,pathName,N,toast,copy,LINKS} from './util.js';
import {pathArt,ARTKEY} from './x.js';

const KEY='bm-prof';
const day=()=>{const d=new Date();return Math.floor((d.getTime()-d.getTimezoneOffset()*60000)/864e5)};
const blank=()=>({v:1,first:day(),last:0,streak:0,best:0,days:0,xp:0,c:{},read:{},ach:{},title:'',daily:0,rev:0,news:'',quiz:'',wk:null,pub:false,pubAt:0});
let P=null;
export function prof(){if(P)return P;try{P=Object.assign(blank(),JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(e){P=blank()}
 for(const k of ['c','read','ach'])if(!P[k]||typeof P[k]!=='object')P[k]={};return P}
let cloudSet=null,ct=null,cloudPub=null,pt=null;
const pubDoc=()=>{const p=prof();return {title:p.title||'',lv:level(),xp:p.xp||0,best:p.best||1,days:p.days||1,read:Object.keys(p.read||{}).length,ach:Object.assign({},p.ach)}};
const pushPub=()=>{if(!cloudPub||!prof().pub)return;clearTimeout(pt);pt=setTimeout(()=>{try{Promise.resolve(cloudPub(pubDoc())).catch(()=>{})}catch(x){}},5000)};
export async function setPublic(st,on){const p=prof();await st.setProfilePub(on?pubDoc():null);p.pub=!!on;p.pubAt=Date.now();save();if(on)ev('pubp')}
function save(){try{localStorage.setItem(KEY,JSON.stringify(P))}catch(e){}
 pushPub();
 if(cloudSet){clearTimeout(ct);ct=setTimeout(()=>{try{const o=JSON.parse(JSON.stringify(P));Promise.resolve(cloudSet(o)).catch(()=>{})}catch(x){}},4000)}}
// Junta o progresso deste navegador com o da conta: nada se perde, vale sempre o maior.
// Junta um progresso vindo de outro lugar (ex.: endereço antigo do site) ao daqui, sem perder nada.
export function adopt(o){if(!o||typeof o!=='object')return;P=merge(prof(),o);save()}
function merge(a,b){const o=Object.assign(blank(),a);if(!b||typeof b!=='object')return o;
 for(const k of ['xp','best','days'])o[k]=Math.max(+a[k]||0,+b[k]||0);o.first=Math.min(a.first||day(),b.first||day());
 const la=+a.last||0,lb=+b.last||0;if(lb>la){o.last=lb;o.streak=+b.streak||1}else if(lb===la){o.streak=Math.max(+a.streak||0,+b.streak||0)}
 o.c={};for(const k of new Set([...Object.keys(a.c||{}),...Object.keys(b.c||{})]))o.c[k]=Math.max(+(a.c||{})[k]||0,+(b.c||{})[k]||0);
 o.read=Object.assign({},b.read||{},a.read||{});o.ach=Object.assign({},a.ach||{},b.ach||{});for(const k in o.ach){const x=(a.ach||{})[k],y=(b.ach||{})[k];if(x&&y)o.ach[k]=Math.min(x,y)}
 o.title=a.title||b.title||'';o.daily=Math.max(+a.daily||0,+b.daily||0);o.rev=Math.max(+a.rev||0,+b.rev||0);o.news=(a.news||'')>(b.news||'')?a.news:(b.news||'');o.quiz=a.quiz||b.quiz||'';
 if((+b.pubAt||0)>(+a.pubAt||0)){o.pub=!!b.pub;o.pubAt=+b.pubAt}else{o.pub=!!a.pub;o.pubAt=+a.pubAt||0}
 const wa=a.wk,wb=b.wk;o.wk=!wb?wa||null:!wa?wb:(wb.id>wa.id?wb:wb.id<wa.id?wa:{id:wa.id,n:Math.max(+wa.n||0,+wb.n||0),done:!!(wa.done||wb.done)});return o}
export async function sync(st){const u=st.user&&st.user();if(!u||!st.cloud()){cloudSet=null;return}
 try{const r=await st.getMeta();P=merge(prof(),r);try{localStorage.setItem(KEY,JSON.stringify(P))}catch(x){}cloudSet=o=>st.setMeta(o);cloudPub=o=>st.setProfilePub(o);quiet=true;check();quiet=false;save();chip()}catch(x){console.warn('perfil',x);cloudSet=null}}

// ---------- textos ----------
const TX={pt:{
 nav:'Perfil',todayH:'Hoje acima da névoa',wkH:'Desafio da semana',wkProg:(a,b,x)=>`${a} de ${b}. Vale ${x} pontos de digestão.`,wkDone:x=>`Concluído. +${x} pontos de digestão.`,wkLeft:n=>n===1?'Troca amanhã. Se não der tempo, nada se perde.':`Troca em ${n} dias. Se não der tempo, nada se perde.`,wkGo:'Ir para lá',wkToast:x=>`Desafio da semana concluído: +${x} pontos de digestão`,
 cardH:'Carta do dia',cardP:'Uma carta por dia, a mesma para todos os jogadores. Vire para ler o presságio.',cardFlip:'Virar a carta do dia',cardRead:'Ler o Caminho',cardHook:'Gancho para a mesa',cardBack:'Volta amanhã com outra carta.',
 revH:'Revelação do dia',revOpen:'Abrir no Compêndio',revOf:(p,q,n)=>`${p}, Sequência ${q}: ${n}`,
 strH:n=>n===1?'1 dia acima da névoa':`${n} dias acima da névoa`,strP:'Conta os dias seguidos em que você passou por aqui. Se faltar um dia, a contagem só recomeça.',strBest:n=>`Maior sequência: ${n}`,toProfile:'Ver meu perfil',
 profH:'Perfil',profS:'Seu progresso no site. Fica salvo neste navegador.',profS2:'Seu progresso no site. Fica salvo na sua conta e acompanha você em qualquer aparelho.',
 lvl:n=>`Nível ${n}`,xp:(a,b)=>`${a} de ${b} pontos de digestão`,xpMax:a=>`${a} pontos de digestão. Você chegou ao último nível.`,
 digH:'Digestão',digP:'Usar o site digere a poção: criar fichas, rolar dados, ler o Compêndio e voltar no dia seguinte enchem a barra.',
 titleH:'Título',titleP:'Escolha o título que aparece no seu perfil e no cartão de personagem.',titleNone:'Sem título',
 achH:'Conquistas',achN:(a,b)=>`${a} de ${b}`,achGot:d=>`Obtida em ${d}`,achLock:'Ainda não obtida',achNew:n=>`Conquista: ${n}`,lvlUp:n=>`Novo nível: ${n}`,
 colH:'Coleção do Compêndio',colP:'Cada Sequência aberta no Compêndio fica marcada aqui.',colN:(a,b)=>`${a} de ${b} Sequências lidas`,
 statDays:'Dias de visita',statRolls:'Rolagens',statSheets:'Fichas criadas',statCards:'Cartas viradas',
 reset:'Apagar meu progresso',resetQ:'Apagar conquistas, coleção e contagem de dias deste navegador? Suas fichas não são afetadas.',resetYes:'Apagar',resetNo:'Manter',resetDone:'Progresso apagado',
 quizNav:'Qual é o seu Caminho?',quizH:'Qual é o seu Caminho?',quizS:'Dez perguntas. Nenhuma resposta é errada, e o resultado é só um ponto de partida para a sua ficha.',quizN:(a,b)=>`Pergunta ${a} de ${b}`,quizBack:'Voltar uma pergunta',
 quizR:'O seu Caminho é',quizMake:n=>`Criar um ${n}`,quizAgain:'Refazer o teste',quizShare:'Gerar cartão para compartilhar',quizAlso:'Também combinam com você',
 cmpTab:'Comparar',cmpH:'Comparar dois Caminhos',cmpP:'Escolha dois Caminhos e uma Sequência para ver os números lado a lado.',cmpSeq:'Sequência',cmpRow:{name:'Título',prof:'Perfil',prim:'Atributo primário',sec:'Atributo secundário',spi:'Espiritualidade',int:'Integridade',ab:'Habilidades nesta Sequência',tot:'Habilidades até aqui',auth:'Autoridades',ac:'Tetos elevados por habilidades'},cmpOpen:'Abrir no Compêndio',
 cardBtn:'Cartão',cardT:'Cartão de personagem',cardDl:'Baixar imagem',cardCp:'Copiar imagem',cardCpOk:'Imagem copiada',cardCpNo:'Este navegador não copia imagens. Use Baixar imagem.',cardClose:'Fechar',cardSeq:(q,n)=>`Sequência ${q} · ${n}`,cardNo:'Sem poção',cardAlt:'Prévia do cartão',
 newsH:'Novidades',newsS:'O que mudou no B&M Online, da mais recente para a mais antiga.',newsNew:'novo',
 report:'Reportar erro',reportOk:'Detalhes copiados. Cole no fórum de erros do Discord.',reportTx:(r,l,x)=>`Página: ${r}\nIdioma: ${l}\nVersão do site: ${x.v}\nNavegador: ${x.ua}\nTela: ${x.scr}${x.sh?`\nFicha: ${x.sh}`:''}${x.err?`\nÚltimos erros: ${x.err}`:''}\nO que aconteceu: `,
 attr:{Strength:'Força',Dexterity:'Destreza',Stamina:'Vigor',Presence:'Presença',Manipulation:'Manipulação',Appearance:'Aparência',Perception:'Percepção',Intelligence:'Inteligência',Wisdom:'Sabedoria'},
 levels:['Mundano','Recém-chegado à névoa','Leitor de presságios','Frequentador da Reunião','Guardião de segredos','Viajante acima da névoa','Erudito dos 22 Caminhos','Semideus da mesa','Anjo do Compêndio','Acima das Sequências'],
},en:{
 nav:'Profile',todayH:'Today above the fog',wkH:'Weekly challenge',wkProg:(a,b,x)=>`${a} of ${b}. Worth ${x} digestion points.`,wkDone:x=>`Done. +${x} digestion points.`,wkLeft:n=>n===1?'Changes tomorrow. If you run out of time, nothing is lost.':`Changes in ${n} days. If you run out of time, nothing is lost.`,wkGo:'Take me there',wkToast:x=>`Weekly challenge done: +${x} digestion points`,
 cardH:'Card of the day',cardP:'One card a day, the same for every player. Flip it to read the omen.',cardFlip:'Flip the card of the day',cardRead:'Read the Pathway',cardHook:'Hook for your table',cardBack:'Come back tomorrow for another card.',
 revH:'Revelation of the day',revOpen:'Open in the Compendium',revOf:(p,q,n)=>`${p}, Sequence ${q}: ${n}`,
 strH:n=>n===1?'1 day above the fog':`${n} days above the fog`,strP:'Counts the days in a row you stopped by. Miss a day and the count simply starts over.',strBest:n=>`Longest run: ${n}`,toProfile:'See my profile',
 profH:'Profile',profS:'Your progress on the site. It is saved in this browser.',profS2:'Your progress on the site. It is saved to your account and follows you to any device.',
 lvl:n=>`Level ${n}`,xp:(a,b)=>`${a} of ${b} digestion points`,xpMax:a=>`${a} digestion points. You reached the last level.`,
 digH:'Digestion',digP:'Using the site digests the potion: creating sheets, rolling dice, reading the Compendium and coming back the next day fill the bar.',
 titleH:'Title',titleP:'Choose the title shown on your profile and on the character card.',titleNone:'No title',
 achH:'Achievements',achN:(a,b)=>`${a} of ${b}`,achGot:d=>`Earned on ${d}`,achLock:'Not earned yet',achNew:n=>`Achievement: ${n}`,lvlUp:n=>`New level: ${n}`,
 colH:'Compendium collection',colP:'Every Sequence you open in the Compendium is marked here.',colN:(a,b)=>`${a} of ${b} Sequences read`,
 statDays:'Days visited',statRolls:'Rolls',statSheets:'Sheets created',statCards:'Cards flipped',
 reset:'Erase my progress',resetQ:'Erase achievements, collection and day count from this browser? Your sheets are not affected.',resetYes:'Erase',resetNo:'Keep',resetDone:'Progress erased',
 quizNav:'Which Pathway are you?',quizH:'Which Pathway are you?',quizS:'Ten questions. No answer is wrong, and the result is only a starting point for your sheet.',quizN:(a,b)=>`Question ${a} of ${b}`,quizBack:'Back one question',
 quizR:'Your Pathway is',quizMake:n=>`Create a ${n}`,quizAgain:'Take the test again',quizShare:'Make a card to share',quizAlso:'These also suit you',
 cmpTab:'Compare',cmpH:'Compare two Pathways',cmpP:'Pick two Pathways and a Sequence to see the numbers side by side.',cmpSeq:'Sequence',cmpRow:{name:'Title',prof:'Profile',prim:'Primary attribute',sec:'Secondary attribute',spi:'Spirituality',int:'Integrity',ab:'Abilities at this Sequence',tot:'Abilities so far',auth:'Authorities',ac:'Ceilings raised by abilities'},cmpOpen:'Open in the Compendium',
 cardBtn:'Card',cardT:'Character card',cardDl:'Download image',cardCp:'Copy image',cardCpOk:'Image copied',cardCpNo:'This browser cannot copy images. Use Download image.',cardClose:'Close',cardSeq:(q,n)=>`Sequence ${q} · ${n}`,cardNo:'No potion',cardAlt:'Card preview',
 newsH:'What\'s new',newsS:'What changed on B&M Online, newest first.',newsNew:'new',
 report:'Report a problem',reportOk:'Details copied. Paste them in the errors forum on Discord.',reportTx:(r,l,x)=>`Page: ${r}\nLanguage: ${l}\nSite version: ${x.v}\nBrowser: ${x.ua}\nScreen: ${x.scr}${x.sh?`\nSheet: ${x.sh}`:''}${x.err?`\nLast errors: ${x.err}`:''}\nWhat happened: `,
 attr:{},
 levels:['Mundane','Newcomer to the fog','Reader of omens','Gathering regular','Keeper of secrets','Traveler above the fog','Scholar of the 22 Pathways','Demigod of the table','Angel of the Compendium','Beyond the Sequences'],
}};
Object.assign(TX.pt,{galH:'Galeria',galS:'Arte promocional oficial de Lord of the Mysteries. Toque numa imagem para ampliar.',galC:'Personagens',galL:'Lugares',galUse:'Dica: na ficha, clique no círculo ao lado do nome e use "Escolher da galeria" para pôr um destes retratos no seu personagem.',galCred:'Direitos: Cuttlefish That Loves Diving e Qidian / Yuewen Group. Veja os créditos.',galClose:'Fechar',
 pubBtn:'Compartilhar',pubOn:'Link público copiado. Qualquer pessoa com o link vê a ficha, sem poder mudar nada.',pubOff:'Link público desligado',pubStop:'Parar de compartilhar',pubNote:'Ficha pública, só para leitura.',pubMake:'Criar a minha ficha',pubNo:'Esta ficha não está pública ou o link não existe mais.',pubFail:'Não foi possível mudar o compartilhamento. Tente de novo.'});
Object.assign(TX.en,{galH:'Gallery',galS:'Official promotional art of Lord of the Mysteries. Tap an image to enlarge it.',galC:'Characters',galL:'Places',galUse:'Tip: on the sheet, click the circle next to the name and use "Pick from the gallery" to give your character one of these portraits.',galCred:'Rights: Cuttlefish That Loves Diving and Qidian / Yuewen Group. See the credits.',galClose:'Close',
 pubBtn:'Share',pubOn:'Public link copied. Anyone with the link can view the sheet, without changing anything.',pubOff:'Public link turned off',pubStop:'Stop sharing',pubNote:'Public sheet, read only.',pubMake:'Create my own sheet',pubNo:'This sheet is not public or the link no longer exists.',pubFail:'Could not change sharing. Try again.'});
export const e=()=>TX[L]||TX.pt;
export const banner=(k,alt='')=>`<div class="pgban"><img src="img/gal/l_${k}-1600.webp" srcset="img/gal/l_${k}-640.webp 640w, img/gal/l_${k}-1600.webp 1600w" sizes="100vw" alt="${esc(alt)}" width="1600" height="700" fetchpriority="high" decoding="async"></div>`;
let GAL=null;const gal=async()=>GAL||(GAL=await (await fetch('img/gal/index.json')).json());
export async function gallery(el,[tab='personagens']=[]){const s=e();const G=await gal();const isC=tab!=='lugares';const list=G.filter(x=>x.t===(isC?'c':'l'));
 el.innerHTML=`${banner('tingen-city')}<div class="head"><div><h1>${esc(s.galH)}</h1><p class="sub">${esc(s.galS)}</p></div></div>
 <nav class="tabs2"><a href="#/galeria/personagens" ${isC?'aria-current="page"':''}>${esc(s.galC)}</a><a href="#/galeria/lugares" ${isC?'':'aria-current="page"'}>${esc(s.galL)}</a></nav>
 <div class="gal ${isC?'gc':'gl'}">${list.map((x,i)=>`<button type="button" class="gi" data-i="${i}"><img src="img/gal/${x.k}-${isC?200:640}.webp" alt="" loading="lazy" decoding="async" width="${isC?200:640}" height="${Math.round((isC?200:640)*x.h/x.w)}"><span>${esc(x.n)}</span></button>`).join('')}</div>
 ${isC?`<p class="notice" style="margin-top:24px">${esc(s.galUse)}</p>`:''}<p class="muted sm"><a href="#/creditos">${esc(s.galCred)}</a></p>`;
 el.addEventListener('click',x=>{const b=x.target.closest('.gi');if(!b)return;const it=list[+b.dataset.i];let d=$('#gald');if(d)d.remove();d=document.createElement('dialog');d.id='gald';d.className='gald';d.setAttribute('aria-label',it.n);
  d.innerHTML=`<img src="img/gal/${it.k}-${isC?560:1600}.webp" alt="${esc(it.n)}"><div class="row"><b>${esc(it.n)}</b><button class="btn ghost sm" type="button">${esc(s.galClose)}</button></div>`;document.body.appendChild(d);d.showModal();
  d.addEventListener('close',()=>{d.remove();b.focus()});d.addEventListener('click',y=>{if(y.target===d||y.target.closest('button'))d.close()});addEventListener('hashchange',()=>{if(d.open)d.close()},{once:true})});
 ev('gal')}

// Ganchos de aventura da carta do dia, um por Caminho (texto editorial do site, sem regra nova).
const HOOK={
 Fool:['Um vidente de feira acerta três previsões seguidas para o grupo. A quarta é sobre a morte de um de vocês, e ele cobra para dizer qual.','A fairground seer gets three predictions right for the group. The fourth is about the death of one of you, and he charges to say which.'],
 Door:['Uma porta de armazém em Backlund abre para um corredor que não existe na planta. Alguém deixou pegadas indo, e nenhuma voltando.','A warehouse door in Backlund opens onto a corridor that is not on the blueprints. Someone left footprints going in, and none coming out.'],
 Error:['O relógio de bolso de um dos personagens sumiu, e com ele a lembrança de onde foi comprado. O ladrão devolve um dos dois, à escolha da vítima.','A character\'s pocket watch is gone, and with it the memory of where it was bought. The thief will return one of the two, victim\'s choice.'],
 Visionary:['Uma plateia inteira sai do teatro chorando por uma peça que não foi encenada. O dramaturgo jura que ainda não escreveu o terceiro ato.','A whole audience leaves the theatre weeping over a play that was never staged. The playwright swears he has not written the third act yet.'],
 Sun:['Um padre novo canta tão bem que os doentes da paróquia melhoram. As plantas do cemitério ao lado começaram a secar na mesma semana.','A new priest sings so well that the sick of the parish recover. The plants in the graveyard next door started to wither that same week.'],
 Tyrant:['O capitão que trouxe o grupo ao porto recusa o pagamento e pede outra coisa: que alguém desça ao porão e diga o que está batendo no casco por dentro.','The captain who brought the group to port refuses payment and asks for something else: that someone go below and say what is knocking on the hull from inside.'],
 'Hanged Man':['Uma confraria de caridade distribui pão todas as noites. Quem come passa a sonhar com a mesma prece, numa língua que ninguém ensina.','A charity brotherhood hands out bread every night. Those who eat begin to dream of the same prayer, in a language nobody teaches.'],
 'White Tower':['Um livro da biblioteca da universidade tem anotações na margem com a letra de um dos personagens, datadas de dez anos antes de ele nascer.','A book in the university library has margin notes in one character\'s handwriting, dated ten years before they were born.'],
 Darkness:['Um bairro inteiro dorme profundamente desde ontem. Ninguém está ferido, ninguém acorda, e todos sorriem da mesma forma.','A whole district has been sound asleep since yesterday. No one is hurt, no one wakes, and everyone is smiling the same way.'],
 Death:['O coveiro pede ajuda: três túmulos estão vazios, e os mortos mandaram cartas educadas explicando que voltam antes do domingo.','The gravedigger asks for help: three graves are empty, and the dead sent polite letters explaining they will be back before Sunday.'],
 'Twilight Giant':['Um pugilista imbatível oferece cem libras a quem aguentar um assalto. Ele luta só ao pôr do sol e nunca mais de uma vez por cidade.','An unbeaten prizefighter offers a hundred pounds to anyone who lasts one round. He fights only at sunset and never more than once per city.'],
 'Red Priest':['Duas gangues rivais receberam a mesma carta anônima marcando um encontro. A letra é a de alguém do grupo, e a armadilha é boa demais.','Two rival gangs received the same anonymous letter setting a meeting. The handwriting belongs to someone in the group, and the trap is too good.'],
 Demoness:['Uma herdeira adoece toda vez que um pretendente rejeitado deixa a cidade. O próximo a partir é o empregador do grupo.','An heiress falls ill every time a rejected suitor leaves town. The next one to leave is the group\'s employer.'],
 Hermit:['Um caderno encontrado num sebo responde por escrito a qualquer pergunta, com a resposta certa e um pedido pequeno no rodapé.','A notebook found in a second-hand shop answers any question in writing, with the right answer and a small request in the footer.'],
 Paragon:['Uma oficina de relógios entrega peças que marcam a hora certa de um lugar que não consta em mapa algum. Os clientes começaram a sumir às terças.','A watch workshop delivers pieces that keep the correct time of a place on no map. Customers started vanishing on Tuesdays.'],
 'Black Emperor':['Um contrato de aluguel assinado sem ler transfere ao senhorio algo que não é dinheiro. O advogado dele é brilhante, e o prazo vence à meia-noite.','A lease signed unread hands the landlord something that is not money. His lawyer is brilliant, and the term ends at midnight.'],
 Justiciar:['Um juiz respeitado passou a condenar todos os réus, culpados ou não, e a cidade inteira concorda com cada sentença no instante em que ele a lê.','A respected judge has begun convicting every defendant, guilty or not, and the whole city agrees with each sentence the moment he reads it.'],
 Mother:['Uma horta comunitária dá frutos fora de época e do tamanho de uma cabeça. Os vizinhos que comem deles não querem mais sair de perto da terra.','A community garden bears fruit out of season, each the size of a head. Neighbors who eat it no longer want to leave the soil.'],
 Moon:['Um boticário vende um tônico que cura qualquer febre por uma noite. De manhã o paciente acorda bem, pálido e com muita sede.','An apothecary sells a tonic that cures any fever for one night. In the morning the patient wakes well, pale and very thirsty.'],
 Chained:['Um preso de boa conduta pede para ser acorrentado mais forte antes da lua cheia. O diretor do presídio acha graça e nega.','A well-behaved prisoner asks to be chained tighter before the full moon. The warden finds it funny and says no.'],
 Abyss:['Crimes pequenos e perfeitos acontecem na mesma rua, um por noite, cada um pior que o anterior. Alguém está praticando.','Small, perfect crimes happen on the same street, one a night, each worse than the last. Someone is practicing.'],
 'Wheel of Fortune':['Um jogador ganha todas as apostas há uma semana e implora ao grupo que o faça perder uma, antes que a sorte cobre a conta.','A gambler has won every bet for a week and begs the group to make him lose one, before luck sends the bill.'],
};

// ---------- pontos, níveis e conquistas ----------
const XP={flip:1,fav:2,like:1,sess:5,show:15,pubp:10,gal:3,visit:10,daily:8,rev:4,tarot:3,sheet:25,wiz:30,roll:1,read:3,cmp:5,quiz:20,search:2,gen:3,pic:15,card:10,camp:25,join:20,lang:2,news:3,credits:3,shield:3,ladder:3,arch:3};
const CAP={flip:10,fav:5,like:10,sess:1,show:1,pubp:1,gal:2,roll:40,tarot:15,search:10,gen:10,cmp:6,lang:1,news:3,credits:1,shield:3,ladder:3,arch:3,card:5,pic:2,quiz:2};
const LV=[0,50,120,220,360,540,780,1080,1450,1900];
export const level=()=>{const x=prof().xp;let n=0;for(let i=0;i<LV.length;i++)if(x>=LV[i])n=i;return n};
const nRead=()=>Object.keys(prof().read).length;
const pathsDone=()=>{const r=prof().read;const m={};for(const k in r){const p=k.split('|')[0];m[p]=(m[p]||0)+1}return m};
// [id, PT nome, PT descrição, EN nome, EN descrição, condição]
const c=k=>prof().c[k]||0;
const ACH=[
 ['first','Acima da névoa','Visitou o B&M Online pela primeira vez.','Above the fog','Visited B&M Online for the first time.',()=>c('visit')>=1],
 ['d3','Três noites seguidas','Passou por aqui três dias seguidos.','Three nights running','Stopped by three days in a row.',()=>prof().best>=3],
 ['d7','Uma semana de vigília','Sete dias seguidos acima da névoa.','A week on watch','Seven days in a row above the fog.',()=>prof().best>=7],
 ['d30','Lua inteira','Trinta dias seguidos acima da névoa.','A full moon','Thirty days in a row above the fog.',()=>prof().best>=30],
 ['v10','Rosto conhecido','Visitou o site em dez dias diferentes.','Familiar face','Visited the site on ten different days.',()=>prof().days>=10],
 ['v50','Membro da Reunião','Visitou o site em cinquenta dias diferentes.','Member of the Gathering','Visited the site on fifty different days.',()=>prof().days>=50],
 ['daily1','Primeiro presságio','Virou a carta do dia.','First omen','Flipped the card of the day.',()=>c('daily')>=1],
 ['daily7','Sete presságios','Virou a carta do dia em sete dias.','Seven omens','Flipped the card of the day on seven days.',()=>c('daily')>=7],
 ['daily22','O baralho inteiro','Virou a carta do dia em vinte e dois dias.','The whole deck','Flipped the card of the day on twenty-two days.',()=>c('daily')>=22],
 ['tarot1','Mão do destino','Tirou uma carta na página inicial.','Hand of fate','Drew a card on the home page.',()=>c('tarot')>=1],
 ['tarot22','Arcanos completos','Viu os 22 Caminhos nas cartas da página inicial.','Complete arcana','Saw all 22 Pathways in the home page cards.',()=>{try{return JSON.parse(localStorage.getItem('bm-tarot-seen')||'[]').length>=22}catch(x){return false}}],
 ['sheet1','Primeira poção','Criou a primeira ficha.','First potion','Created your first sheet.',()=>c('sheet')>=1],
 ['sheet3','Três vidas','Criou três fichas.','Three lives','Created three sheets.',()=>c('sheet')>=3],
 ['sheet10','Fábrica de Beyonders','Criou dez fichas.','Beyonder factory','Created ten sheets.',()=>c('sheet')>=10],
 ['wiz1','Passo a passo','Concluiu a criação guiada.','Step by step','Finished the guided creation.',()=>c('wiz')>=1],
 ['pic1','Rosto na névoa','Colocou um retrato numa ficha.','A face in the fog','Added a portrait to a sheet.',()=>c('pic')>=1],
 ['card1','Cartão de visita','Gerou um cartão de personagem.','Calling card','Made a character card.',()=>c('card')>=1],
 ['roll1','Os dados falam','Fez a primeira rolagem no Rolador.','The dice speak','Made your first roll in the Dice Roller.',()=>c('roll')>=1],
 ['roll50','Mão calejada','Fez cinquenta rolagens.','Calloused hand','Made fifty rolls.',()=>c('rollAll')>=50],
 ['roll300','Devoto do acaso','Fez trezentas rolagens.','Devotee of chance','Made three hundred rolls.',()=>c('rollAll')>=300],
 ['cata','Falha catastrófica','Sobreviveu a uma falha catastrófica no Rolador.','Catastrophic failure','Survived a catastrophic failure in the Dice Roller.',()=>c('cata')>=1],
 ['big','Mão cheia','Tirou cinco sucessos ou mais numa rolagem.','A full hand','Rolled five or more successes at once.',()=>c('big')>=1],
 ['read1','Primeira página','Abriu uma Sequência no Compêndio.','First page','Opened a Sequence in the Compendium.',()=>nRead()>=1],
 ['read22','Estudante aplicado','Leu vinte e duas Sequências.','Diligent student','Read twenty-two Sequences.',()=>nRead()>=22],
 ['read110','Meio caminho','Leu metade das 220 Sequências.','Halfway there','Read half of the 220 Sequences.',()=>nRead()>=110],
 ['read220','Bibliotecário da névoa','Leu as 220 Sequências.','Librarian of the fog','Read all 220 Sequences.',()=>nRead()>=220],
 ['path1','Do aprendiz ao deus','Leu as dez Sequências de um Caminho.','From apprentice to god','Read all ten Sequences of one Pathway.',()=>Object.values(pathsDone()).some(n=>n>=10)],
 ['path5','Cinco estradas','Leu cinco Caminhos completos.','Five roads','Read five complete Pathways.',()=>Object.values(pathsDone()).filter(n=>n>=10).length>=5],
 ['allp','Vinte e duas portas','Abriu pelo menos uma Sequência de cada Caminho.','Twenty-two doors','Opened at least one Sequence of every Pathway.',()=>Object.keys(pathsDone()).length>=22],
 ['seq0','Olhar para o trono','Leu uma Sequência 0.','A glance at the throne','Read a Sequence 0.',()=>Object.keys(prof().read).some(k=>k.endsWith('|0'))],
 ['cmp1','Dois pesos','Comparou dois Caminhos.','Two weights','Compared two Pathways.',()=>c('cmp')>=1],
 ['quiz1','Conhece a ti mesmo','Fez o teste de Caminho.','Know thyself','Took the Pathway test.',()=>c('quiz')>=1],
 ['search1','Quem procura','Usou a busca do site.','Seek and find','Used the site search.',()=>c('search')>=1],
 ['gen1','Achado perigoso','Gerou um Artefato Selado.','Dangerous find','Generated a Sealed Artifact.',()=>c('gen')>=1],
 ['gen10','Curador de artefatos','Gerou dez Artefatos Selados.','Artifact curator','Generated ten Sealed Artifacts.',()=>c('genAll')>=10],
 ['shield','Atrás do escudo','Abriu o Escudo do Narrador.','Behind the screen','Opened the Narrator\'s Screen.',()=>c('shield')>=1],
 ['ladder','Degrau por degrau','Abriu a Escada de poder.','Rung by rung','Opened the power Ladder.',()=>c('ladder')>=1],
 ['arch','Quem você é','Leu os Arquétipos.','Who you are','Read the Archetypes.',()=>c('arch')>=1],
 ['camp1','Narrador de mesa','Criou uma campanha.','Table Narrator','Created a campaign.',()=>c('camp')>=1],
 ['join1','Convite aceito','Entrou numa campanha.','Invitation accepted','Joined a campaign.',()=>c('join')>=1],
 ['lang','Duas línguas','Trocou o idioma do site.','Two tongues','Switched the site language.',()=>c('lang')>=1],
 ['credits','Dar o crédito','Leu os créditos das imagens.','Credit where due','Read the image credits.',()=>c('credits')>=1],
 ['news','Bem informado','Leu as novidades.','Well informed','Read what\'s new.',()=>c('news')>=1],
 ['lv5','Guardião de segredos','Chegou ao nível 5.','Keeper of secrets','Reached level 5.',()=>level()>=4],
 ['wk1','Desafio aceito','Concluiu um desafio da semana.','Challenge accepted','Completed a weekly challenge.',()=>c('wk')>=1],
 ['wk4','Um mês de desafios','Concluiu quatro desafios da semana.','A month of challenges','Completed four weekly challenges.',()=>c('wk')>=4],
 ['show','Na vitrine','Colocou uma ficha na vitrine da Comunidade.','On display','Put a sheet in the Community showcase.',()=>c('show')>=1],
 ['lv10','Acima das Sequências','Chegou ao último nível.','Beyond the Sequences','Reached the last level.',()=>level()>=9],
];
const achName=a=>L==='pt'?a[1]:a[3],achDesc=a=>L==='pt'?a[2]:a[4];
export const achList=()=>ACH.map(a=>({id:a[0],name:achName(a),desc:achDesc(a)}));
// ---------- desafio da semana ----------
// Um por semana, o mesmo para todos, escolhido pela data. Não concluir não tira nada: na segunda vem outro.
const WK=[['roll',20,'Role os dados 20 vezes','Roll the dice 20 times','compendio/rolador'],['read',5,'Abra 5 Sequências novas no Compêndio','Open 5 new Sequences in the Compendium','compendio/caminhos'],['flip',6,'Vire 6 cartas dos Caminhos','Flip 6 Pathway cards','compendio/cartas'],
 ['daily',3,'Vire a carta do dia em 3 dias','Flip the card of the day on 3 days',''],['cmp',3,'Compare Caminhos 3 vezes','Compare Pathways 3 times','compendio/comparar'],['gen',3,'Gere 3 artefatos','Generate 3 artifacts','compendio/gerador'],
 ['fav',3,'Favorite 3 habilidades','Add 3 abilities to your favorites','compendio/caminhos'],['tarot',5,'Tire o tarô 5 vezes','Draw the tarot 5 times',''],['quiz',1,'Faça o teste de Caminho','Take the Pathway quiz','teste'],['sheet',1,'Crie uma ficha','Create a sheet','criar']];
const WKXP=40;const wkId=()=>Math.floor((day()+3)/7);
export function week(){const p=prof();const id=wkId();if(!p.wk||p.wk.id!==id)p.wk={id,n:0,done:false};const ch=WK[id%WK.length];return {id,key:ch[0],goal:ch[1],text:ch[L==='pt'?2:3],href:ch[4],n:Math.min(p.wk.n,ch[1]),done:!!p.wk.done,left:7-((day()+3)%7)}}
export function weekly(){const w=week(),s=e();const pct=Math.round(w.n/w.goal*100);
 return `<div class="panel wkp"><h3>${esc(s.wkH)}</h3><p class="wkt">${esc(w.text)}</p><div class="xpbar big" role="progressbar" aria-valuemin="0" aria-valuemax="${w.goal}" aria-valuenow="${w.n}" aria-label="${esc(s.wkH)}"><u style="width:${pct}%"></u></div><p class="muted sm">${esc(w.done?s.wkDone(WKXP):s.wkProg(w.n,w.goal,WKXP))}</p><p class="muted sm">${esc(s.wkLeft(w.left))}</p>${!w.done&&w.href?`<a class="btn ghost sm" href="#/${w.href}">${esc(s.wkGo)}</a>`:''}</div>`}
let quiet=false;
function check(){const p=prof();const got=[];for(const a of ACH){if(!p.ach[a[0]]){let ok=false;try{ok=a[5]()}catch(x){}if(ok){p.ach[a[0]]=Date.now();got.push(a)}}}
 if(got.length&&!quiet){toast(e().achNew(got.map(achName).join(', ')))}return got.length}
// Registra um evento. 'n' permite contar várias unidades de uma vez; os limites diários evitam que a barra vire um clicador.
export function ev(k,o={}){const p=prof();const lv0=level();const d=day();
 if(p.capDay!==d){p.capDay=d;p.cap={}}p.cap=p.cap||{};
 p.c[k]=(p.c[k]||0)+1;
 {const w=week();if(!w.done&&k===w.key){p.wk.n++;if(p.wk.n>=w.goal){p.wk.done=true;p.xp+=WKXP;p.c.wk=(p.c.wk||0)+1;if(!quiet)setTimeout(()=>toast(e().wkToast(WKXP)),50)}}}
 if(k==='roll'){p.c.rollAll=(p.c.rollAll||0)+1;if(o.cata)p.c.cata=(p.c.cata||0)+1;if(o.succ>=5)p.c.big=(p.c.big||0)+1}
 if(k==='gen')p.c.genAll=(p.c.genAll||0)+1;
 const used=p.cap[k]||0,lim=CAP[k]??Infinity;if(used<lim){p.cap[k]=used+1;p.xp+=XP[k]||0}
 const n=check();save();const lv1=level();if(lv1>lv0&&!quiet&&!n)toast(e().lvlUp(e().levels[lv1]));chip()}
// Marca a visita do dia. Faltar um dia apenas recomeça a contagem.
export function visit(){const p=prof();const d=day();if(p.last===d)return;quiet=!p.last;p.streak=(p.last===d-1)?p.streak+1:1;p.best=Math.max(p.best,p.streak);p.days++;p.last=d;ev('visit');quiet=false;save()}
export function read(path,seq){const p=prof();const k=path+'|'+seq;if(p.read[k])return;p.read[k]=day();ev('read')}

// ---------- chip do cabeçalho ----------
export function chip(){const el=$('#strk');if(!el)return;const p=prof();el.href='#/perfil';el.title=e().strH(p.streak||1);el.setAttribute('aria-label',e().strH(p.streak||1)+'. '+e().toProfile);
 el.innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M3 15c2.2-1.6 4.3-1.6 6.5 0s4.300 1.600 6.500 0 3.300-1.600 5 0"/><path d="M5 19c1.800-1.200 3.500-1.200 5.300 0s3.500 1.200 5.300 0"/><circle cx="12" cy="7.500" r="3.300"/></svg><b>${p.streak||1}</b>`}

// ---------- página inicial: hoje ----------
const rng=s=>{let x=(s*2654435761)>>>0;return()=>{x^=x<<13;x>>>=0;x^=x>>17;x^=x<<5;x>>>=0;return x/4294967296}};
export async function today(el){const s=e();const {S}=await core();const p=prof();const d=day();
 const paths=S.P.map(x=>x[0]);const r=rng(d);const path=paths[Math.floor(r()*paths.length)];const hook=(HOOK[path]||['',''])[L==='pt'?0:1];
 const flipped=p.daily===d;const lv=level(),nx=LV[lv+1];const pct=nx?Math.round((p.xp-LV[lv])/(nx-LV[lv])*100):100;
 el.innerHTML=`<h2 id="today-h">${esc(s.todayH)}</h2><div class="tdgrid">
  <div class="td-card"><button class="tcard ${flipped?'up':''}" type="button" id="dcard" style="--i:0" aria-label="${esc(flipped?pathName(path):s.cardFlip)}" ${flipped?'aria-disabled="true"':''}>
    <span class="tc-in"><span class="tc-back" aria-hidden="true"><span class="tc-orn">${sym('Fool','tc-sym')}</span></span>
    <span class="tc-front">${pathArt(path,{cls:'tc-art'})||`<span class="tc-noart">${sym(path)}</span>`}<span class="tc-name">${esc(pathName(path))}</span></span></span></button>
   <div class="td-tx"><h3>${esc(s.cardH)}</h3><div id="dtx" aria-live="polite">${flipped?dailyText(path,hook,s):`<p class="sub">${esc(s.cardP)}</p>`}</div></div></div>
  <div class="td-side"><div class="panel td-rev" id="drev"><h3>${esc(s.revH)}</h3><p class="muted">…</p></div>
   ${weekly()}<a class="panel td-str" href="#/perfil"><span class="td-n">${p.streak||1}</span><span class="td-l"><b>${esc(s.strH(p.streak||1).replace(/^\d+\s*/,''))}</b><span class="muted sm">${esc(e().levels[lv])}</span><i class="xpbar" aria-hidden="true"><u style="width:${pct}%"></u></i></span></a></div></div>`;
 const dc=$('#dcard',el);dc.addEventListener('click',()=>{if(dc.classList.contains('up'))return;dc.classList.add('up');dc.setAttribute('aria-label',pathName(path));dc.setAttribute('aria-disabled','true');p.daily=d;save();ev('daily');$('#dtx',el).innerHTML=dailyText(path,hook,s)});
 // revelação do dia: uma habilidade escolhida pela data
 try{const I=await caminhosIdx();if(!el.isConnected)return;const r2=rng(d*7+3);const pi=Math.floor(r2()*I.length),si=Math.floor(r2()*I[pi].seqs.length);const pw=await caminho(pi);if(!el.isConnected)return;const sq=pw.seqs[si],h=sq.h[Math.floor(r2()*sq.h.length)];
  const key=S.P[pi][0];const tx=String(L==='pt'?h[2]:h[4]);const cut=tx.length>300?tx.slice(0,tx.lastIndexOf(' ',300))+'…':tx;
  $('#drev',el).innerHTML=`<h3>${esc(s.revH)}</h3><p class="td-rn">${esc(L==='pt'?h[1]:h[3])}</p><p class="muted sm">${esc(s.revOf(pathName(key),sq.n,N(S.SEQ[key][sq.n])))}</p><p>${esc(cut)}</p><a class="btn ghost sm" href="#/compendio/caminhos/${encodeURIComponent(key)}">${esc(s.revOpen)}</a>`;
  if(p.rev!==d){p.rev=d;save();ev('rev')}}catch(x){}
}
const dailyText=(path,hook,s)=>`<p class="td-pn">${esc(pathName(path))}</p><p class="muted sm">${esc(s.cardHook)}</p><p>${esc(hook)}</p><div class="row"><a class="btn sm" href="#/compendio/caminhos/${encodeURIComponent(path)}">${esc(s.cardRead)}</a></div><p class="muted sm">${esc(s.cardBack)}</p>`;

// ---------- perfil ----------
export async function profile(el){const s=e();const {S}=await core();const p=prof();const lv=level(),nx=LV[lv+1];const pct=nx?Math.round((p.xp-LV[lv])/(nx-LV[lv])*100):100;
 const got=ACH.filter(a=>p.ach[a[0]]);const done=pathsDone();const fmt=ts=>new Date(ts).toLocaleDateString(L==='pt'?'pt-BR':'en');
 const titles=[...e().levels.slice(0,lv+1),...got.map(achName)];if(p.title&&!titles.includes(p.title)){/* idioma trocado: mantém o texto salvo */titles.push(p.title)}
 el.innerHTML=`${banner('sefirah-castle')}<div class="head"><div><h1>${esc(s.profH)}</h1><p class="sub">${esc(cloudSet?s.profS2:s.profS)}</p></div></div>
 <section class="pf-top"><div class="panel pf-lv"><div class="pf-n">${p.streak||1}</div><div><h2>${esc(s.strH(p.streak||1).replace(/^\d+\s*/,''))}</h2><p class="muted">${esc(s.strBest(p.best||1))}</p><p class="sub sm">${esc(s.strP)}</p></div></div>
  <div class="panel"><h2>${esc(s.digH)} · ${esc(s.lvl(lv+1))}</h2><p class="pf-t">${esc(p.title||e().levels[lv])}</p><div class="xpbar big" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${pct}" aria-label="${esc(s.digH)}"><u style="width:${pct}%"></u></div>
   <p class="muted sm">${esc(nx?s.xp(p.xp,nx):s.xpMax(p.xp))}</p><p class="sub sm">${esc(s.digP)}</p>
   <label for="ptitle">${esc(s.titleH)}</label><select id="ptitle"><option value="">${esc(s.titleNone)}</option>${titles.map(x=>`<option ${x===p.title?'selected':''}>${esc(x)}</option>`).join('')}</select><p class="muted sm">${esc(s.titleP)}</p></div></section>
 <section class="pf-top">${weekly()}<div id="ppub"></div></section>
 <dl class="pf-stats"><div><dt>${esc(s.statDays)}</dt><dd>${p.days||1}</dd></div><div><dt>${esc(s.statSheets)}</dt><dd>${c('sheet')}</dd></div><div><dt>${esc(s.statRolls)}</dt><dd>${c('rollAll')}</dd></div><div><dt>${esc(s.statCards)}</dt><dd>${c('daily')+c('tarot')}</dd></div></dl>
 <section><div class="pf-h"><h2>${esc(s.achH)}</h2><span class="muted">${esc(s.achN(got.length,ACH.length))}</span></div>
  <ul class="achs">${ACH.map(a=>{const g=p.ach[a[0]];return `<li class="${g?'got':''}"><span class="am" aria-hidden="true">${g?'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.500 4.500L19 7.500"/></svg>':''}</span><span><b>${esc(achName(a))}</b><span class="muted sm">${esc(achDesc(a))}</span><span class="faint sm">${esc(g?s.achGot(fmt(g)):s.achLock)}</span></span></li>`}).join('')}</ul></section>
 <section><div class="pf-h"><h2>${esc(s.colH)}</h2><span class="muted">${esc(s.colN(nRead(),S.P.length*10))}</span></div><p class="sub sm">${esc(s.colP)}</p>
  <div class="col">${S.P.map(x=>{const k=x[0],n=done[k]||0;return `<a href="#/compendio/caminhos/${encodeURIComponent(k)}" class="${n>=10?'full':''}" style="--acc:var(--p-${ARTKEY[k]||'paragon'},var(--gold))" aria-label="${esc(pathName(k))}: ${n}/10"><span class="cs">${sym(k)}</span><b>${esc(pathName(k).replace(/^Caminho d[aeo]s? /,'').replace(/ Pathway$/,''))}</b><i class="pips" aria-hidden="true">${Array.from({length:10},(_,i)=>`<u class="${p.read[k+'|'+(9-i)]?'on':''}"></u>`).join('')}</i></a>`}).join('')}</div></section>
 <p style="margin-top:36px"><button class="btn ghost sm" type="button" id="prst">${esc(s.reset)}</button></p><div id="prq"></div>`;
 $('#ptitle',el).addEventListener('change',x=>{p.title=x.target.value;save();$('.pf-t',el).textContent=p.title||e().levels[lv]});
 $('#prst',el).addEventListener('click',()=>{$('#prq',el).innerHTML=`<div class="notice" role="alertdialog" aria-label="${esc(s.reset)}"><p>${esc(s.resetQ)}</p><div class="row"><button class="btn bad sm" type="button" id="pry">${esc(s.resetYes)}</button><button class="btn ghost sm" type="button" id="prn">${esc(s.resetNo)}</button></div></div>`;
  $('#prn',el).onclick=()=>{$('#prq',el).innerHTML='';$('#prst',el).focus()};$('#pry',el).onclick=()=>{P=blank();P.last=day();P.streak=1;P.best=1;P.days=1;save();toast(s.resetDone);chip();profile(el)};$('#pry',el).focus()});
}

// ---------- teste de Caminho ----------
// Cada resposta soma um ponto aos Caminhos listados. Texto editorial do site.
const QZ=[
 [['A porta está trancada. O que você faz?','The door is locked. What do you do?'],[
  ['Acho outro jeito de entrar, de preferência um que ninguém imaginou.','I find another way in, ideally one nobody thought of.',['Fool','Error','Door']],
  ['Derrubo a porta.','I break it down.',['Tyrant','Twilight Giant','Red Priest']],
  ['Estudo a fechadura até entender como ela funciona.','I study the lock until I understand how it works.',['White Tower','Paragon','Hermit']],
  ['Convenço alguém a abrir para mim.','I talk someone into opening it for me.',['Visionary','Demoness','Black Emperor']]]],
 [['O que mais assusta você?','What scares you the most?'],[
  ['Perder o controle de mim mesmo.','Losing control of myself.',['Chained','Abyss','Hanged Man']],
  ['Ser esquecido.','Being forgotten.',['Death','Darkness','Wheel of Fortune']],
  ['Ver a injustiça vencer.','Seeing injustice win.',['Justiciar','Sun','Black Emperor']],
  ['Um mundo sem nada mais para descobrir.','A world with nothing left to discover.',['Mother','Moon','Hermit']]]],
 [['Na mesa de jogo, você costuma ser…','At the game table, you are usually…'],[
  ['quem faz o plano.','the one with the plan.',['White Tower','Red Priest','Visionary']],
  ['quem fala pelo grupo.','the one who speaks for the group.',['Demoness','Black Emperor','Error']],
  ['quem fica na frente para proteger os outros.','the one standing in front to protect the others.',['Twilight Giant','Sun','Justiciar']],
  ['o estranho que sabe de coisas que não devia.','the odd one who knows things they should not.',['Hermit','Fool','Hanged Man']]]],
 [['É madrugada. Onde você está?','It is the small hours. Where are you?'],[
  ['Acordado. Dormir é para os outros.','Awake. Sleep is for other people.',['Darkness','Moon','Death']],
  ['Na oficina, terminando alguma coisa.','In the workshop, finishing something.',['Paragon','White Tower','Mother']],
  ['Na rua, onde os problemas estão.','On the street, where the trouble is.',['Abyss','Error','Chained']],
  ['Olhando o mar ou as estrelas.','Watching the sea or the stars.',['Door','Tyrant','Wheel of Fortune']]]],
 [['Para você, um segredo é…','To you, a secret is…'],[
  ['uma arma.','a weapon.',['Hermit','Demoness','Abyss']],
  ['um peso que alguém precisa guardar.','a burden someone has to keep.',['Darkness','Justiciar','Death']],
  ['um brinquedo.','a toy.',['Error','Fool','Wheel of Fortune']],
  ['algo que a luz deveria revelar.','something the light should reveal.',['Sun','Visionary','Paragon']]]],
 [['Qual poder você escolheria?','Which power would you pick?'],[
  ['Ir a qualquer lugar.','To go anywhere.',['Door','Fool','Error']],
  ['Comandar a tempestade.','To command the storm.',['Tyrant','Red Priest','Twilight Giant']],
  ['Curar e fazer crescer.','To heal and make things grow.',['Mother','Moon','Sun']],
  ['Mexer na sorte e no destino.','To tamper with luck and fate.',['Wheel of Fortune','Hanged Man','Chained']]]],
 [['Sobre regras, você pensa que…','About rules, you think that…'],[
  ['lei é lei.','the law is the law.',['Justiciar','Sun','Twilight Giant']],
  ['toda regra tem uma brecha.','every rule has a loophole.',['Black Emperor','Error','Fool']],
  ['só as da natureza valem.','only nature\'s rules count.',['Mother','Moon','Chained']],
  ['regras são para quem não pode quebrá-las.','rules are for those who cannot break them.',['Abyss','Demoness','Tyrant']]]],
 [['Antes de uma briga, você…','Before a fight, you…'],[
  ['prepara uma armadilha.','set a trap.',['Red Priest','Demoness','Paragon']],
  ['faz uma prece.','say a prayer.',['Sun','Hanged Man','Darkness']],
  ['simplesmente vai.','simply go.',['Twilight Giant','Tyrant','Chained']],
  ['dá um jeito de não estar lá.','make sure you are somewhere else.',['Door','Visionary','Wheel of Fortune']]]],
 [['Escolha um lugar.','Pick a place.'],[
  ['Uma biblioteca.','A library.',['White Tower','Hermit','Paragon']],
  ['Um cemitério em silêncio.','A silent graveyard.',['Death','Darkness','Hanged Man']],
  ['Um teatro.','A theatre.',['Fool','Visionary','Error']],
  ['Uma sala do trono.','A throne room.',['Black Emperor','Justiciar','Red Priest']]]],
 [['Que preço você pagaria pelo poder?','What price would you pay for power?'],[
  ['Nunca mais dormir em paz.','Never sleeping easy again.',['Darkness','Abyss','Death']],
  ['Ver meu corpo mudar.','Watching my body change.',['Moon','Chained','Mother']],
  ['Ficar sozinho com o que sei.','Being alone with what I know.',['Hermit','White Tower','Door']],
  ['Viver um papel para sempre.','Living a role forever.',['Fool','Demoness','Wheel of Fortune']]]],
];
export async function quiz(el){const s=e();const {S}=await core();let ans=[];const i18=x=>x[L==='pt'?0:1];
 function ask(){const n=ans.length;if(n>=QZ.length)return result();const [q,opts]=QZ[n];
  el.innerHTML=`${banner('divination-club')}<div class="head"><div><h1>${esc(s.quizH)}</h1><p class="sub">${esc(s.quizS)}</p></div></div>
   <div class="qz"><div class="qz-p" role="progressbar" aria-valuemin="0" aria-valuemax="${QZ.length}" aria-valuenow="${n}" aria-label="${esc(s.quizN(n+1,QZ.length))}"><u style="width:${n/QZ.length*100}%"></u></div>
   <p class="muted">${esc(s.quizN(n+1,QZ.length))}</p><h2 id="qzq" tabindex="-1">${esc(i18(q))}</h2>
   <div class="qz-o">${opts.map((o,i)=>`<button type="button" class="qzb" data-i="${i}">${esc(i18(o))}</button>`).join('')}</div>
   ${n?`<button type="button" class="btn ghost sm" id="qzbk">${esc(s.quizBack)}</button>`:''}</div>`;
  $$('.qzb',el).forEach(b=>b.addEventListener('click',()=>{ans.push(+b.dataset.i);ask();const h=$('#qzq',el)||$('h1',el);if(h)h.focus()}));
  const bk=$('#qzbk',el);if(bk)bk.onclick=()=>{ans.pop();ask()};}
 function result(){const sc={};ans.forEach((a,qi)=>QZ[qi][1][a][2].forEach(p=>sc[p]=(sc[p]||0)+1));
  const order=S.P.map(x=>x[0]);const seed=ans.reduce((a,b,i)=>a+b*(i+3),0);
  const rank=Object.entries(sc).sort((a,b)=>b[1]-a[1]||((order.indexOf(a[0])+seed)%22)-((order.indexOf(b[0])+seed)%22));
  const top=rank[0][0],also=rank.slice(1,3).map(x=>x[0]);const p=prof();p.quiz=top;save();ev('quiz');
  const auth=((S.AUTH||{})[top]||{})[L==='pt'?'pt':'en']||'';const s9=N(S.SEQ[top][9]);
  el.innerHTML=`<div class="qz-r" style="--acc:var(--p-${ARTKEY[top]||'paragon'},var(--gold))"><div class="qz-art">${pathArt(top,{cls:'',sizes:'(max-width:700px) 60vw, 320px',desc:true})||`<span class="tc-noart">${sym(top)}</span>`}</div>
   <div><p class="muted">${esc(s.quizR)}</p><h1 tabindex="-1">${esc(pathName(top))}</h1>${auth?`<p class="lead">${esc(auth)}</p>`:''}
   <div class="row"><a class="btn" href="#/criar/${encodeURIComponent(top)}">${esc(s.quizMake(s9))}</a><a class="btn ghost" href="#/compendio/caminhos/${encodeURIComponent(top)}">${esc(s.cardRead)}</a></div>
   <div class="row"><button class="btn ghost sm" type="button" id="qzs">${esc(s.quizShare)}</button><button class="btn ghost sm" type="button" id="qza">${esc(s.quizAgain)}</button></div>
   <p class="muted sm" style="margin-top:22px">${esc(s.quizAlso)}</p><div class="row">${also.map(k=>`<a class="chip" href="#/compendio/caminhos/${encodeURIComponent(k)}">${esc(pathName(k))}</a>`).join('')}</div></div></div>`;
  $('h1',el).focus();$('#qza',el).onclick=()=>{ans=[];ask()};
  $('#qzs',el).onclick=()=>cardDialog({kind:'quiz',path:top,name:pathName(top),line:s.quizR,sub:auth})}
 ask()}

// ---------- comparador ----------
export async function compare(box,arg){const s=e();const D=await caminhos();const {S}=await core();
 let a=Math.max(0,S.P.findIndex(p=>p[0]===arg)),b=(a+1)%S.P.length,seq=9;
 const opt=i=>S.P.map((p,j)=>`<option value="${j}" ${j===i?'selected':''}>${esc(pathName(p[0]))}</option>`).join('');
 box.innerHTML=`<h2>${esc(s.cmpH)}</h2><p class="sub">${esc(s.cmpP)}</p><div class="cmp-c"><label class="sr" for="ca">A</label><select id="ca"></select><label class="sr" for="cb2">B</label><select id="cb2"></select>
  <div class="chips" id="csq" role="group" aria-label="${esc(s.cmpSeq)}"></div></div><div id="cmpt"></div>`;
 const tot=(p,n)=>p.seqs.filter(q=>q.n>=n).reduce((x,q)=>x+q.h.length,0);
 const ac=q=>Object.entries(q.ac||{}).map(([k,v])=>`${(e().attr[k])||k} ${v}`).join(', ')||'—';
 function draw(){$('#ca',box).innerHTML=opt(a);$('#cb2',box).innerHTML=opt(b);
  $('#csq',box).innerHTML=Array.from({length:10},(_,i)=>9-i).map(n=>`<button class="chip" type="button" data-s="${n}" aria-pressed="${n===seq}" title="${esc(s.cmpSeq)} ${n}">${n}</button>`).join('');
  const P=[D[a],D[b]],K=[S.P[a][0],S.P[b][0]],Q=P.map(p=>p.seqs.find(x=>x.n===seq));const r=s.cmpRow;const au=k=>((S.AUTH||{})[k]||{})[L==='pt'?'pt':'en']||'—';
  const num=(x,y)=>[x>y?'hi':'',y>x?'hi':''];
  const rows=[[r.name,Q.map(q=>esc(L==='pt'?q.pt:q.en)),['','']],[r.prof,P.map(p=>esc(L==='pt'?p.perfil:p.perfil_en)),['','']],[r.prim,P.map(p=>esc(L==='pt'?p.prim:p.prim_en)),['','']],[r.sec,P.map(p=>esc(L==='pt'?p.sec:p.sec_en)),['','']],
   [r.spi,Q.map(q=>q.esp),num(Q[0].esp,Q[1].esp)],[r.int,Q.map(q=>q.int),num(Q[0].int,Q[1].int)],[r.ab,Q.map(q=>q.h.length),num(Q[0].h.length,Q[1].h.length)],[r.tot,P.map(p=>tot(p,seq)),num(tot(P[0],seq),tot(P[1],seq))],[r.ac,Q.map(q=>esc(ac(q))),['','']],[r.auth,K.map(k=>esc(au(k))),['','']]];
  $('#cmpt',box).innerHTML=`<div class="tblw" tabindex="0" role="region" aria-label="${L==='pt'?'Tabela (role para os lados)':'Table (scroll sideways)'}"><table class="cmp"><thead><tr><td></td>${K.map(k=>`<th scope="col" style="--acc:var(--p-${ARTKEY[k]||'paragon'},var(--gold))"><span class="cs">${sym(k)}</span>${esc(pathName(k))}</th>`).join('')}</tr></thead>
   <tbody>${rows.map(([l,v,c2])=>`<tr><th scope="row">${esc(l)}</th><td class="${c2[0]}">${v[0]}</td><td class="${c2[1]}">${v[1]}</td></tr>`).join('')}</tbody>
   <tfoot><tr><td></td>${K.map(k=>`<td><a class="btn ghost sm" href="#/compendio/caminhos/${encodeURIComponent(k)}">${esc(s.cmpOpen)}</a></td>`).join('')}</tr></tfoot></table></div>`}
 draw();ev('cmp');
 box.addEventListener('change',x=>{if(x.target.id==='ca')a=+x.target.value;else if(x.target.id==='cb2')b=+x.target.value;else return;draw()});
 box.addEventListener('click',x=>{const c2=x.target.closest('[data-s]');if(c2){seq=+c2.dataset.s;draw();const f=box.querySelector(`[data-s="${seq}"]`);if(f)f.focus()}});
}

// ---------- cartão de personagem (imagem) ----------
const loadImg=src=>new Promise((res,rej)=>{const i=new Image();i.onload=()=>res(i);i.onerror=rej;i.src=src});
const symImg=(path,color)=>{const tmp=document.createElement('div');tmp.innerHTML=sym(path);const sv=tmp.querySelector('svg');if(!sv)return Promise.reject();sv.setAttribute('xmlns','http://www.w3.org/2000/svg');sv.setAttribute('width','600');sv.setAttribute('height','600');
 const str=new XMLSerializer().serializeToString(sv).replace(/currentColor/g,color);return loadImg('data:image/svg+xml;charset=utf-8,'+encodeURIComponent(str))};
function wrap(g,text,x,y,maxW,lh,maxLines){const words=String(text).split(/\s+/);let line='',n=0;for(let i=0;i<words.length;i++){const t2=line?line+' '+words[i]:words[i];if(g.measureText(t2).width>maxW&&line){n++;if(n===maxLines){g.fillText(line.replace(/[.,;:]?$/,'…'),x,y);return y+lh}g.fillText(line,x,y);y+=lh;line=words[i]}else line=t2}if(line){g.fillText(line,x,y);y+=lh}return y}
function fit(g,text,maxW,size,font){let s=size;do{g.font=font(s);if(g.measureText(text).width<=maxW)break;s-=2}while(s>22);return s}
async function drawCard(cv,o){const W=1200,H=630;cv.width=W;cv.height=H;const g=cv.getContext('2d');try{await document.fonts.ready}catch(x){}
 const acc=getComputedStyle(document.documentElement).getPropertyValue('--p-'+(ARTKEY[o.path]||'paragon')).trim()||'#cfa95e';
 const bg=g.createLinearGradient(0,0,W,H);bg.addColorStop(0,'#1d1e2e');bg.addColorStop(1,'#090a10');g.fillStyle=bg;g.fillRect(0,0,W,H);
 const gl=g.createRadialGradient(300,300,40,300,300,520);gl.addColorStop(0,acc+'55');gl.addColorStop(1,'transparent');g.fillStyle=gl;g.fillRect(0,0,W,H);
 g.strokeStyle='#cfa95e';g.lineWidth=2;g.strokeRect(22,22,W-44,H-44);g.globalAlpha=.4;g.lineWidth=1;g.strokeRect(32,32,W-64,H-64);g.globalAlpha=1;
 const cx=300,cy=305,R=190;
 try{if(o.kind==='quiz'&&ARTKEY[o.path]){const im=await loadImg(`img/art/pw_${ARTKEY[o.path]}-640.webp`);const w=330,h=w*im.height/im.width,x0=cx-w/2,y0=(H-h)/2;g.save();g.beginPath();g.roundRect(x0,y0,w,h,14);g.clip();g.drawImage(im,x0,y0,w,h);g.restore();g.strokeStyle='#cfa95e';g.lineWidth=2;g.beginPath();g.roundRect(x0,y0,w,h,14);g.stroke()}
  else if(o.ico){const im=await loadImg(o.ico);g.save();g.beginPath();g.arc(cx,cy,R,0,Math.PI*2);g.clip();g.drawImage(im,cx-R,cy-R,R*2,R*2);g.restore();g.strokeStyle='#cfa95e';g.lineWidth=4;g.beginPath();g.arc(cx,cy,R,0,Math.PI*2);g.stroke();g.globalAlpha=.5;g.lineWidth=1;g.beginPath();g.arc(cx,cy,R+12,0,Math.PI*2);g.stroke();g.globalAlpha=1;
   const sm=await symImg(o.path,'#e6c88a');g.fillStyle='#161724';g.beginPath();g.arc(cx+140,cy+140,48,0,Math.PI*2);g.fill();g.strokeStyle='#cfa95e';g.lineWidth=2;g.stroke();g.drawImage(sm,cx+140-32,cy+140-32,64,64)}
  else{const sm=await symImg(o.path,'#e6c88a');g.strokeStyle='#cfa95e';g.lineWidth=2;g.beginPath();g.arc(cx,cy,R,0,Math.PI*2);g.stroke();g.globalAlpha=.5;g.lineWidth=1;g.beginPath();g.arc(cx,cy,R+12,0,Math.PI*2);g.stroke();g.globalAlpha=1;g.drawImage(sm,cx-135,cy-135,270,270)}}catch(x){}
 const X=560,MW=W-X-70;g.textBaseline='alphabetic';let y=190;
 if(o.line){g.fillStyle='#b3acc2';g.font='400 30px "EB Garamond",Georgia,serif';g.fillText(o.line,X,y-70)}
 const disp=s=>`700 ${s}px Cinzel,"Times New Roman",serif`;const sz=fit(g,o.name,MW,o.name.length>18?64:78,disp);g.fillStyle='#ebe5d6';g.font=disp(sz);
 if(g.measureText(o.name).width>MW){y=wrap(g,o.name,X,y,MW,sz*1.1,2)}else{g.fillText(o.name,X,y);y+=sz*.9}
 g.fillStyle=acc;g.fillRect(X,y-18,90,3);y+=34;
 if(o.kind!=='quiz'){g.fillStyle='#e6c88a';g.font='600 34px Cinzel,serif';g.fillText(pathName(o.path),X,y);y+=50;g.fillStyle='#ebe5d6';g.font='400 34px "EB Garamond",Georgia,serif';g.fillText(o.seqLine||'',X,y);y+=48}
 if(o.sub){g.fillStyle='#b3acc2';g.font='italic 400 30px "EB Garamond",Georgia,serif';y=wrap(g,o.sub,X,y,MW,40,3)}
 if(o.title){g.fillStyle='#b3acc2';g.font='400 28px "EB Garamond",Georgia,serif';g.fillText('“'+o.title+'”',X,Math.min(y+14,H-130))}
 g.fillStyle='#8d88a4';g.font='600 22px Cinzel,serif';g.fillText('Beyonders & Mysteries',X,H-88);g.fillStyle='#b3acc2';g.font='400 24px "EB Garamond",Georgia,serif';g.fillText('beyonders-mysteries.web.app',X,H-56)}
export function cardDialog(o){const s=e();let d=$('#cardd');if(d)d.remove();d=document.createElement('dialog');d.id='cardd';d.className='cardd';d.setAttribute('aria-label',s.cardT);
 d.innerHTML=`<h2>${esc(s.cardT)}</h2><canvas id="cardc" role="img" aria-label="${esc(s.cardAlt)}: ${esc(o.name)}"></canvas><div class="row"><button class="btn sm" type="button" id="cdl">${esc(s.cardDl)}</button><button class="btn ghost sm" type="button" id="ccp">${esc(s.cardCp)}</button><button class="btn ghost sm" type="button" id="ccl">${esc(s.cardClose)}</button></div>`;
 document.body.appendChild(d);const cv=$('#cardc',d);const ready=drawCard(cv,o);d.showModal();d.addEventListener('close',()=>d.remove());d.addEventListener('click',x=>{if(x.target===d)d.close()});
 const hc=()=>{if(d.open)d.close()};addEventListener('hashchange',hc,{once:true});
 $('#ccl',d).onclick=()=>d.close();
 const fname=(o.name||'beyonder').toLowerCase().normalize('NFD').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')||'beyonder';
 $('#cdl',d).onclick=async()=>{await ready;cv.toBlob(b=>{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=`bm-${fname}.png`;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),4000)},'image/png');ev('card')};
 $('#ccp',d).onclick=async()=>{await ready;try{const b=await new Promise(r=>cv.toBlob(r,'image/png'));await navigator.clipboard.write([new ClipboardItem({'image/png':b})]);toast(s.cardCpOk);ev('card')}catch(x){toast(s.cardCpNo)}};
 return ready}
export function sheetCardDialog(m){const s=e();const has=m.seq!==null&&m.seq!==undefined;const ok=m.ico&&/^data:image\/(webp|jpeg|png);base64,/.test(m.ico);
 return cardDialog({kind:'sheet',path:m.path||'Fool',name:m.name||'Beyonder',ico:ok?m.ico:'',seqLine:has?s.cardSeq(m.seq,N(m.seqName||'')):s.cardNo,title:prof().title||''})}

// ---------- novidades ----------
// As 20 novidades mais recentes ficam aqui; as mais antigas estão em data/news-old.json e só carregam na página Novidades (orçamento de peso do eng.js).
const NEWS=[
 ['2026-12-07T02:10',['Orçamento do encontro e ações declaradas','Encounter budget and declared actions'],[['Marque a Sequência de cada ameaça e o painel mostra se o encontro é Fácil, Padrão ou Mortal para o grupo, pela regra do Livro de Regras (cap. 10).','Mark each threat’s Sequence and the panel shows whether the encounter is Easy, Standard or Deadly for the group, by the Rulebook rule (ch. 10).'],['Com a ordem de iniciativa à mostra, cada jogador declara a ação da rodada; o Mestre vê a fila na ordem e limpa ao virar a rodada.','With the initiative order shown, each player declares their action for the round; the GM sees the queue in order and clears it each round.']]],
 ['2026-12-07T02:00',['Registro da campanha e exclusão completa','Campaign log and full deletion'],[['O Mestre tem um registro de quem mudou o quê na campanha (sem o conteúdo), e vê quando alguém entra ou sai.','GMs get a log of who changed what in the campaign (without the content), including who joined or left.'],['Excluir uma campanha agora apaga também rolagens, diário e notas, e os jogadores recebem um aviso.','Deleting a campaign now also deletes its rolls, journal and notes, and players get a notice.'],['Em Conta, você pode ligar o envio de relatórios anônimos de erro e desempenho. Vem desligado.','In Account you can turn on anonymous error and performance reports. They start off.']]],
 ['2026-12-07T01:50',['Abas no rodapé e filtro de Caminhos','Bottom tabs and Pathway filter'],[['No celular, a ficha aberta sozinha mostra as abas numa barra no rodapé, ao alcance do polegar.','On phones, a sheet opened on its own shows its tabs in a bar at the bottom, within thumb reach.'],['Compêndio → Cartas filtra os Caminhos pelo perfil e pelo atributo primário.','Compendium → Cards filters the Pathways by profile and primary attribute.']]],
 ['2026-12-07T01:40',['Início mais leve','Lighter home page'],[['A primeira visita baixa cerca de um terço a menos: as imagens de destaque só carregam quando você chega perto delas, e os símbolos dos Caminhos ficaram menores sem mudar o desenho.','The first visit downloads about a third less: highlight images only load when you get near them, and the Pathway symbols got smaller without changing how they look.']]],
 ['2026-12-07T01:30',['Uso offline e ordem para o OBS','Offline use and OBS order'],[['Em Conta e em Versão: veja quanto o site ocupa guardado no aparelho, escolha quais Caminhos ler sem internet e limpe essa cópia sem perder fichas.','In Account and Version: see how much the site keeps on this device, pick which Pathways to read offline and clear that copy without losing sheets.'],['Quem transmite a sessão tem a ordem de iniciativa com fundo transparente para o OBS (link ao lado de “Mostrar a ordem”).','Streamers get the initiative order with a transparent background for OBS (link next to “Show the order”).'],['Endereços curtos para os Caminhos, como #/caminhos/tolo/sequencia-7.','Short addresses for Pathways, like #/caminhos/fool/sequence-7.']]],
 ['2026-12-07T01:20',['Imagem da cena para a mesa','Scene image for the table'],[['O Mestre pode mostrar uma imagem da cena atual para todos, com o crédito do autor.','The GM can show an image of the current scene to everyone, with the artist’s credit.']]],
 ['2026-12-07T01:15',['Tour da ficha','Sheet tour'],[['Na primeira vez numa ficha, um convite discreto oferece um tour de 5 passos. Ele só começa se você quiser.','The first time you open a sheet, a quiet invite offers a 5-step tour. It only starts if you want it.']]],
 ['2026-12-07T01:10',['Aprenda a rolar um teste','Learn to make a roll'],[['O Treino de regras começa com um teste passo a passo: monte a parada, escolha a dificuldade e veja o que cada dado vale.','Rules practice now opens with a step-by-step roll: build the pool, pick the difficulty and see what each die is worth.'],['Compêndio → Livros mostra por onde começar a ler, para jogador, Mestre e quem cria homebrew.','Compendium → Books shows where to start reading, for players, GMs and homebrew creators.']]],
 ['2026-12-07T01:05',['Preferências em qualquer aparelho','Preferences on any device'],[['Com conta, idioma, tema, som e outras escolhas seguem você no celular e no computador.','With an account, language, theme, sound and other choices follow you on phone and computer.'],['O Mestre pode imprimir as fichas da campanha de uma vez, uma por página.','The GM can print the campaign’s sheets at once, one per page.']]],
 ['2026-12-07T00:52',['Fichas lado a lado','Sheets side by side'],[['No painel da campanha, o Mestre marca duas fichas e abre uma ao lado da outra para comparar.','In the campaign panel, the GM ticks two sheets and opens them side by side to compare.'],['Se a nuvem do site parar de responder, uma linha no topo avisa que nada se perde.','If the site’s cloud stops responding, a line at the top says nothing is lost.']]],
 ['2026-12-07T00:45',['Glossário na criação','Glossary in creation'],[['Na criação guiada, os termos do livro aparecem sublinhados: toque para ler a definição do Glossário essencial.','In guided creation, the book’s terms are underlined: tap to read the definition from the Essential Glossary.'],['Quem monta um personagem com mais de um Caminho vê o custo de trocar de Caminho em jogo.','Building a character with more than one Pathway now shows the cost of switching Pathways in play.']]],
 ['2026-12-07T00:40',['Excluir a conta pelo site','Delete your account on the site'],[['Na página Conta, dá para excluir a conta com tudo o que ela guarda. Antes, o site sugere baixar todas as fichas.','On the Account page you can delete your account and everything it keeps. First, the site suggests downloading all your sheets.']]],
 ['2026-12-07T00:22',['Cânone e adaptação separados','Canon and adaptation apart'],[['Quando um Volume marca uma habilidade como adaptação para o jogo, essa parte aparece num bloco à parte, com selo, no compêndio e na ficha.','When a Volume marks part of an ability as adapted for the game, that part shows in its own block, with a badge, in the compendium and on the sheet.']]],
 ['2026-12-07T00:16',['Inventário: arrastar e dar itens','Inventory: drag and give items'],[['Arraste itens entre “com o personagem” e “guardado em outro lugar”.','Drag items between “carried” and “stored elsewhere”.'],['Na campanha, dê um item a outro personagem: ele aceita ou recusa, e os dois registros guardam a troca.','In a campaign, give an item to another character: they accept or decline, and both logs keep the exchange.']]],
 ['2026-12-06T23:58',['Retrato da Forma Mítica e fórmulas conhecidas','Mythic Form portrait and known formulas'],[['A Forma de Criatura Mítica pode ter um retrato próprio, que aparece enquanto a forma está ativa.','The Mythical Creature Form can have its own portrait, shown while the form is active.'],['Na aba Misticismo, anote as fórmulas de poção que o personagem conhece e veja quais poções ele carrega.','In the Mysticism tab, note the potion formulas your character knows and see which potions they carry.']]],
 ['2026-12-06T23:53',['Campanha de exemplo e one-shot','Example campaign and one-shots'],[['Mestres podem criar uma campanha de exemplo para treinar o painel sem mexer numa mesa de verdade.','GMs can create an example campaign to practise the panel without touching a real table.'],['Para one-shots, o Mestre escolhe personagens prontos e cada jogador pega um ao entrar.','For one-shots, the GM picks ready-made characters and each player takes one when they join.']]],
 ['2026-12-06T23:50',['Criar seguindo as regras da mesa','Create following the table’s rules'],[['O Mestre pode definir o Nível de partida e os Caminhos liberados da mesa.','The GM can set the table’s starting tier and allowed Pathways.'],['Na criação guiada, cole o código da campanha e as escolhas seguem essas regras.','In guided creation, paste the campaign code and your choices follow those rules.']]],
 ['2026-12-06T23:41',['Convites com validade e aprovação','Invites with expiry and approval'],[['O Mestre escolhe por quanto tempo o convite vale e quantos jogadores cabem na mesa.','The GM chooses how long the invite lasts and how many players fit at the table.'],['Se quiser, cada entrada passa pela aprovação do Mestre antes de a pessoa ver a campanha.','If they want, each person waits for the GM’s approval before seeing the campaign.']]],
 ['2026-12-06T23:33',['Diário da mesa e segredos da wiki','Table journal and wiki secrets'],[['A campanha ganhou um Diário da mesa onde qualquer jogador escreve. Do Diário da ficha, dá para compartilhar uma entrada com a mesa.','Campaigns have a table journal anyone can write in. From your sheet’s Journal, you can share an entry with the table.'],['O Mestre pode deixar uma página da wiki só para ele e revelar quando quiser.','The GM can keep a wiki page to themselves and reveal it whenever they want.']]],
 ['2026-12-06T23:22',['Resultado da rolagem em destaque','Roll result up front'],[['Na ficha, o resultado aparece grande no centro. Os dados e o cálculo ficam logo abaixo e dá para recolher.','On the sheet, the result shows large in the centre. The dice and the maths sit just below and can be collapsed.'],['Rolagens de habilidade levam o símbolo do seu Caminho.','Ability rolls carry your Pathway’s symbol.']]],
 ['2026-12-06T23:15',['Mestre pode anular uma rolagem','The GM can void a roll'],[['No registro da campanha, o Mestre anula uma rolagem com um motivo curto. Ela continua lá, riscada, e todos veem o porquê.','In the campaign log, the GM can void a roll with a short reason. It stays there, struck through, and everyone sees why.'],['O registro agora carrega as rolagens mais antigas quando você pede.','The log now loads older rolls when you ask.']]],
 ['2026-12-06T23:10',['Desfazer na criação e página sem conexão','Undo in creation and an offline page'],[['O passo de Atributos do criador guiado ganhou Desfazer. Cada Caminho no compêndio mostra a data da última revisão.','The Attributes step of guided creation now has Undo. Each Pathway in the compendium shows when it was last revised.'],['Sem internet, uma página que ainda não está no aparelho mostra um aviso e volta sozinha quando a conexão voltar.','Offline, a page that is not on your device yet shows a notice and comes back on its own when you reconnect.']]],
 ['2026-12-06T23:08',['Notificações das campanhas','Campaign notifications'],[['O sino no topo avisa quando o Mestre marca sessão, escreve um aviso ou um resumo, ou manda algo para a sua ficha.','The bell at the top tells you when the GM schedules a session, writes a notice or a recap, or sends something to your sheet.'],['Nada de e-mail. Dá para silenciar uma campanha e, se quiser, receber aviso do navegador, nunca de madrugada.','No email. You can mute a campaign and, if you want, get browser notifications, never late at night.']]],
 ['2026-12-06T23:01',['Criar Artefatos Selados pelo Volume III','Create Sealed Artifacts with Volume III'],[['O Gerador de Artefato agora segue o Volume III: o Grau vem da Sequência da Característica e a Limpeza da Selagem muda Defeitos e cláusulas. O resultado vai direto para a ficha.','The Artifact Generator now follows Volume III: the Grade comes from the Characteristic’s Sequence and Sealing Cleanliness changes Flaws and clauses. The result goes straight to a sheet.'],['Os capítulos de regras do Volume III (criação, uso e contenção) também estão no compêndio.','Volume III’s rules chapters (creation, use and containment) are in the compendium too.']]],
 ['2026-12-06T22:56',['Campanhas recrutando','Campaigns recruiting'],[['Nova página pública com as mesas que procuram jogadores: idioma, horário, vagas, Caminhos que faltam e o Discord da mesa.','New public page with tables looking for players: language, schedule, seats, pathways the group lacks and the table’s Discord.'],['Mestres publicam a campanha pelo painel da campanha e tiram da lista quando fecharem as vagas.','GMs publish their campaign from the campaign panel and take it off the list when the seats are filled.']]],
 ['2026-12-06T22:52',['Ficha validada e fichas de NPC','Validated sheets and NPC cards'],[['O Mestre pode marcar cada ficha como validada; o selo mostra a data e avisa se a ficha mudou depois.','GMs can mark each sheet as validated; the badge shows the date and warns if the sheet changed later.'],['No rastreador, as fichas de NPC saem para imprimir em meio A4, duas por folha.','In the tracker, NPC cards print on half an A4 page, two per sheet.']]],
 ['2026-12-06T22:47',['Versões da ficha a cada poção','Sheet versions at every potion'],[['Antes de cada avanço de Sequência, a ficha guarda uma versão. Em “Versões” você vê o que mudou desde então e pode restaurar.','Before each Sequence advancement, the sheet saves a version. In “Versions” you can see what changed since and restore it.']]],
 ['2026-12-06T22:45',['Sua ordem na aba Jogo','Your own order on the Play tab'],[['Escolha a ordem dos cartões da aba Jogo em “Ordem dos cartões”; cada ficha guarda a sua.','Choose the order of the Play tab cards in “Order of the cards”; each sheet keeps its own.'],['No celular, deslize para os lados para trocar de aba na ficha.','On phones, swipe sideways to switch tabs on the sheet.']]],
 ['2026-12-06T22:41',['Barra inferior no celular','Bottom bar on phones'],[['No celular, Fichas, Criar, Campanhas e Compêndio ficam numa barra no rodapé, ao alcance do polegar.','On phones, Sheets, Create, Campaigns and Compendium sit in a bar at the bottom, within thumb reach.']]],
 ['2026-12-06T22:35',['Ingredientes da poção no inventário','Potion ingredients in the inventory'],[['Na próxima poção, cada ingrediente vai ao inventário com um clique, e a ficha avisa quando todos estão lá.','For your next potion, each ingredient goes to the inventory with one click, and the sheet tells you when they are all there.'],['Os selos de bônus e de Defeito ao lado dos números agora mandam o bônus para o rolador com um clique, e o inventário ganhou ícones por tipo.','The bonus and Flaw badges next to the numbers now send the bonus to the roller with one click, and the inventory got icons by type.']]],
 ['2026-12-06T22:30',['Efeitos por rodada e automação desligável','Effects by round and switchable automation'],[['Marque efeitos com duração na aba Jogo: a cada nova rodada eles descontam sozinhos e avisam quando acabam.','Track effects with a duration on the Play tab: each new round counts them down and tells you when they end.'],['Quem prefere fazer as contas na mão pode escolher “só cálculos” ou “nenhuma” automação de regras.','If you prefer to do the math yourself, choose “calculations only” or “none” for rule automation.']]],
 ['2026-12-06T22:26',['Diário com negrito e @menções','Journal with bold and @mentions'],[['No Diário da ficha, use **negrito**, *itálico*, listas com “- ” e @Nome para ligar a alguém em Pessoas ou a um item; a prévia aparece logo abaixo.','In the sheet journal, use **bold**, *italic*, lists with “- ” and @Name to link someone in People or an item; the preview shows right below.']]],
 ['2026-12-06T22:23',['O Livro de Regras inteiro no compêndio','The whole Rulebook in the compendium'],[['Nova aba Livro de Regras: todos os capítulos, com sumário de seções, link para cada seção e busca dentro do capítulo.','New Rulebook tab: every chapter, with a section list, a link to each section and search within the chapter.'],['Os exemplos de mesa vêm recolhidos, e a busca do site (Ctrl K) já acha as seções do livro.','Table examples come collapsed, and the site search (Ctrl K) now finds the book’s sections.']]],
 ['2026-12-06T22:18',['Ajuste manual com motivo','Manual adjustment with a reason'],[['Precisa de mais caixas de Integridade ou de Espiritualidade por causa de um artefato ou regra da casa? Ajuste na aba Construção com o motivo; o valor fica marcado em amarelo para o Mestre.','Need more Integrity boxes or Spirituality because of an artifact or house rule? Adjust it on the Build tab with a reason; the value is marked in yellow for the GM.']]],
 ['2026-12-06T22:15',['Quem está online e combate automático','Who is online and automatic combat'],[['A campanha mostra um ponto verde ao lado de quem está com ela aberta agora.','The campaign shows a green dot next to whoever has it open right now.'],['Quando o Mestre mostra a ordem de iniciativa, a ficha dos jogadores entra no modo Combate sozinha.','When the GM shows the initiative order, players’ sheets switch to Combat mode by themselves.']]],
 ['2026-12-06T22:09',['Degrau secreto para mesas de horror','A secret rung for horror tables'],[['O Mestre pode esconder dos jogadores o degrau da Escada da Perda de Controle; a ficha continua contando tudo.','GMs can hide the Loss of Control rung from players; the sheet still keeps count.'],['A Dádiva Não Padrão lembra as Linhas e Véus do Volume IV quando toca em temas sensíveis.','The Non-Standard Boon reminds you of the Volume IV Lines and Veils when it touches sensitive themes.']]],
 ['2026-12-06T22:05',['Ameaças do Volume IV e ficha com o símbolo do Caminho','Volume IV threats and a sheet with your Pathway symbol'],[['O Mestre põe as ameaças prontas do Volume IV na iniciativa com um clique (com Conteúdo avançado ligado).','GMs can put the ready Volume IV threats into initiative with one click (with Advanced content on).'],['A ficha mostra o símbolo do Caminho como marca d’água leve (dá para desligar) e no canto do retrato.','The sheet shows your Pathway symbol as a light watermark (you can turn it off) and on the corner of the portrait.']]],
 ['2026-12-06T22:01',['Campanha como modelo e erros mais claros','Campaign templates and clearer errors'],[['O Mestre pode copiar uma campanha como modelo: a wiki, as Linhas e Véus, as regras da casa e as notas vão junto, sem os jogadores.','GMs can copy a campaign as a template: the wiki, Lines and Veils, house rules and notes come along, without the players.'],['Ao entrar ou criar conta, o erro aparece embaixo do campo certo e o e-mail digitado não se perde.','When signing in or creating an account, the error shows under the right field and the email you typed is kept.']]],
 ['2026-12-06T21:56',['Compêndio por livro','Compendium by book'],[['Nova aba “Por livro” no compêndio: veja o que está no Livro de Regras e em cada Volume, com os Caminhos divididos como nos PDFs.','New “By book” tab in the compendium: see what is in the Rulebook and in each Volume, with the pathways split as in the PDFs.'],['Perfil e Conta agora são duas abas da mesma página.','Profile and Account are now two tabs of the same page.']]],
 ['2026-12-06T21:53',['Distúrbios do livro e conflito de Autoridades','Rulebook derangements and Authority conflicts'],[['Na aba Jogo, escolha Distúrbios da lista do Livro de Regras: cada um mostra o efeito e a cura, e a ficha cuida do limite de três.','On the Play tab, pick derangements from the Rulebook list: each shows its effect and cure, and the sheet keeps the limit of three.'],['Quem tem Autoridade agora suprime alvos do próprio Caminho e rola o conflito contra outra Autoridade com a dificuldade certa.','Characters with an Authority can now suppress targets of their own pathway and roll a conflict against another Authority at the right difficulty.']]],
 ['2026-12-06T21:48',['Fabricar itens místicos e Forma Mítica mais completa','Craft mystical items and a fuller Mythical Form'],[['Na aba Equipamento, fabrique talismãs, amuletos e receptáculos: a ficha rola cada intervalo, cobra a Espiritualidade em parcelas e põe o item pronto no inventário.','On the Gear tab, craft talismans, amulets and receptacles: the sheet rolls each interval, charges Spirituality in installments and puts the finished item in the inventory.'],['Na Forma de Criatura Mítica, as Habilidades-assinatura do perfil ficam mais fáceis e, com o Atributo em 10, os Dados Míticos explodem.','In Mythical Creature Form, the profile’s signature Abilities get easier and, with the Attribute at 10, Mythic dice explode.']]],
 ['2026-12-06T21:44',['Efeitos conjuntivos e Sequências Vantajosas','Conjunctive effects and Advantageous Sequences'],[['O rolador ajuda com dois efeitos de uma vez: no múltiplo mostra quantos dados cada efeito pede; no conjuntivo põe a dificuldade certa, gasta a Espiritualidade e conta as conjunções do turno.','The roller helps with two effects at once: for multiple effects it shows how many dice each needs; for conjunctive ones it sets the right difficulty, spends the Spirituality and counts the turn’s conjunctions.'],['Escolha a Sequência do oponente e a ficha soma os sucessos automáticos das Sequências Vantajosas, ou avisa quando é o oponente quem ganha.','Pick the opponent’s Sequence and the sheet adds the Advantageous Sequences automatic successes, or warns when the opponent gets them.'],['Novo cartão do olhar das Divindades Exteriores, com o dano mental diário até ser ocultado.','New Gaze of the Outer Deities card, with the daily mental damage until you are concealed.']]],
 ['2026-12-06T21:36',['Dádiva Não Padrão na ficha','Non-Standard Boon on the sheet'],[['Com Conteúdo avançado ligado, a Vantagem Dádiva Não Padrão do Volume IV entra na ficha: o custo de 2 pontos por Sequência, a Semelhança inicial e a trava de Determinação aparecem sozinhos.','With Advanced content on, the Volume IV Non-Standard Boon Advantage goes on the sheet: the 2-points-per-Sequence cost, the starting Resemblance and the Determination lock show up by themselves.'],['A trilha de Semelhança fica ao lado da Perda de Controle, com o que acontece nos degraus 3, 6, 8 e 10.','The Resemblance track sits beside Loss of Control, with what happens at 3, 6, 8 and 10.'],['No compêndio, uma calculadora do ritual de Dádiva diz o teste, os sucessos e o sacrifício mínimo para cada Sequência.','In the compendium, a Boon ritual calculator gives the roll, successes and minimum sacrifice for each Sequence.'],['Artefatos Selados do compêndio vão direto para o cartão de Artefatos da ficha, com o Defeito em destaque.','Sealed Artifacts from the compendium go straight to the sheet’s Artifacts card, with the Flaw highlighted.']]],
 ['2026-12-06T21:26',['Busca com Artefatos e suas fichas; Parceiros','Search with Artifacts and your sheets; Partners'],[
  ['A busca (Ctrl K) agora também acha Artefatos Selados e as suas fichas pelo nome. Nova página Parceiros, no rodapé.','Search (Ctrl K) now also finds Sealed Artifacts and your sheets by name. New Partners page, in the footer.']]],
 ['2026-12-06T21:24',['Volume IV no compêndio','Volume IV in the compendium'],[
  ['A aba Não padrão traz o Volume IV inteiro: os dez Caminhos das Divindades Exteriores, a Dádiva, a Quimera, os cultos e o guia do Narrador. Fica atrás de “Conteúdo avançado” porque trata de horror cósmico.','The Non-standard tab has all of Volume IV: the ten Pathways of the Outer Deities, the Boon, the Chimera, the cults and the Narrator’s guide. It sits behind “Advanced content” because it deals with cosmic horror.']]],
 ['2026-12-06T21:12',['Artefatos Selados no compêndio','Sealed Artifacts in the compendium'],[
  ['O compêndio ganhou a aba Artefatos: os 246 Artefatos Selados e itens místicos do Volume III, de Lord of the Mysteries e de Circle of Inevitability, com Efeito Principal, Defeito e Protocolo de Selagem.','The compendium has a new Artifacts tab: the 246 Sealed Artifacts and mystical items from Volume III, from Lord of the Mysteries and Circle of Inevitability, with Main Effect, Flaw and Sealing Protocol.'],
  ['Filtre por Grau, obra, tipo e Caminho, busque pelo efeito, leve um artefato direto para o inventário de uma ficha ou imprima o cartão. Cuidado com spoilers.','Filter by Grade, work, type and Pathway, search by effect, send an artifact straight to a sheet’s inventory or print its card. Spoilers ahead.']]],
 ['2026-12-06T21:07',['Modo turno e lápide','Turn mode and memorial'],[
  ['No modo Combate, marque o que já usou no turno: ação principal, movimento e reação. A rodada nova libera tudo.','In Combat mode, mark what you have used this turn: main action, movement and reaction. A new round frees everything.'],
  ['Se o personagem morrer, “O personagem morreu” guarda a data e a causa e mostra uma lembrança com a última entrada do Diário. Os guias agora dizem quanto tempo levam para ler.','If the character dies, “The character died” keeps the date and cause and shows a memorial with the last Journal entry. Guides now say how long they take to read.']]],
 ['2026-12-06T21:04',['Ficha em branco para imprimir','Blank sheet to print'],[
  ['Na aba Imprimir, marque “Ficha em branco” para imprimir a ficha vazia, com bolinhas e linhas, para quem joga no papel.','On the Print tab, tick “Blank sheet” to print an empty sheet, with dots and lines, for paper play.']]],
 ['2026-12-06T20:59',['Rolagem secreta, Cartão X e perguntas ao Mestre','Secret rolls, X-card and questions to the GM'],[
  ['Na ficha, marque “Rolagem secreta” para que só o Mestre veja o resultado. O Mestre também pode rolar em segredo na página da campanha.','On the sheet, tick “Secret roll” so only the GM sees the result. The GM can also roll in secret on the campaign page.'],
  ['Na campanha, o jogador pode mandar perguntas e ações de interlúdio ao Mestre, que responde ali mesmo, e tocar no Cartão X: o Mestre recebe o aviso sem saber quem foi.','In a campaign, players can send questions and interlude actions to the GM, who answers right there, and tap the X-card: the GM gets the alert without knowing who it was.']]],
 ['2026-12-06T20:50',['Tema Papel','Paper theme'],[
  ['No rodapé, o botão Tema alterna entre Noite (o de sempre), Papel (claro, para ler de dia) e Sistema, que segue o tema do aparelho.','In the footer, the Theme button switches between Night (the usual), Paper (light, for daytime reading) and System, which follows your device.'],
  ['Novas páginas: Termos de uso, ao lado da Privacidade. O e-mail de recuperação de senha agora chega no idioma do site.','New page: Terms of use, next to Privacy. The password recovery e-mail now arrives in the site’s language.']]],
 ['2026-12-06T20:45',['Detalhes da ficha','Sheet details'],[
  ['Misticismo, Ocultismo e Cosmologia mostram o máximo permitido agora e, ao passar o mouse, o motivo. No Avanço, “O que você bebeu” lembra os ingredientes da poção atual.','Mysticism, Occult and Cosmology show the current maximum and, on hover, the reason. In Advancement, “What you drank” lists the current potion’s ingredients.'],
  ['Na lista de Vantagens e Defeitos, cada opção mostra a descrição ao passar o mouse.','In the Advantages and Flaws list, each option shows its description on hover.']]],
 ['2026-12-06T20:39',['O Mestre manda, o jogador aceita','The GM sends, the player accepts'],[
  ['Na campanha, o Mestre pode mandar a um jogador ou a todos: experiência, digestão por uma Atuação aprovada, um item, uma pista, dano ou um degrau na Escada da Perda de Controle.','In a campaign, the GM can send one player or everyone: experience, digestion for an approved Acting, an item, a clue, damage or a rung down the Loss of Control Ladder.'],
  ['A ficha mostra o que chegou do Mestre com Aceitar e Recusar; o que for aceito entra na ficha e aparece no registro da mesa. O Mestre também monta o resumo da sessão pelo registro, com os momentos marcados com 🔥.','The sheet shows what came from the GM with Accept and Decline; what is accepted goes into the sheet and shows up in the table log. The GM can also build the session recap from the log, with the moments marked with 🔥.']]],
 ['2026-12-06T20:29',['Rolar de novo, regra do 1 e respostas lado a lado','Reroll, the 1s house rule and answers side by side'],[
  ['Depois de rolar, “Rolar de novo” refaz a mesma parada quando um poder permite, e o registro marca a rolagem como refeita. Mesas que não anulam sucesso com o 1 podem ligar essa regra de casa no rolador.','After a roll, “Reroll” rolls the same pool again when a power allows it, and the log marks it. Tables where 1s do not cancel successes can turn that house rule on in the roller.'],
  ['Quando o Mestre pede uma rolagem, ele vê a resposta de cada jogador lado a lado. O Mestre também pode travar a aba Construção das fichas durante a sessão.','When the GM asks for a roll, they see each player’s answer side by side. The GM can also lock the sheets’ Build tab during the session.']]],
 ['2026-12-06T20:24',['Antes de beber, veja o que muda','See what changes before you drink'],[
  ['O diálogo de beber a próxima poção mostra a nova Integridade, a nova Espiritualidade e as habilidades da Sequência antes de você confirmar.','The drink-the-next-potion dialog shows the new Integrity, the new Spirituality and the Sequence abilities before you confirm.'],
  ['Da Sequência 3 em diante, a aba Construção ganha um campo para o nome honorífico, com o lembrete do que acontece quando ele é dito.','From Sequence 3 on, the Build tab has a field for the honorific name, with a reminder of what happens when it is spoken.']]],
 ['2026-12-06T20:17',['Criação guiada mais clara','Clearer guided creation'],[
  ['O botão Próximo só segura você quando há um erro de regra no passo atual, e diz qual é. Vantagens e Defeitos aparecem como opcionais.','The Next button only holds you back when the current step has a rule error, and says which. Advantages and Flaws are marked as optional.'],
  ['No passo do Caminho, conte por que escolheu esse Caminho: o texto vira a primeira entrada do Diário. Na ficha, as paradas mais comuns já aparecem somadas enquanto você distribui os pontos.','On the Pathway step, write why you chose it: the text becomes the first Journal entry. On the sheet, the most common pools appear already added up while you spend points.']]],
 ['2026-12-06T20:07',['Condições que valem na rolagem e Vantagens à vista','Conditions that count in the roll and Advantages at a glance'],[
  ['Caído, Imobilizado e Cego agora entram sozinhos na parada certa, como diz o capítulo 8; Paralisado impede a rolagem e diz por quê.','Prone, Immobilized and Blinded now apply to the right pool on their own, as Chapter 8 says; Paralyzed stops the roll and says why.'],
  ['Vantagens e Defeitos que dão ou tiram dados em certas situações mostram “+2d” ou “−2d” ao lado do atributo ou da habilidade, com a explicação ao passar o mouse.','Advantages and Flaws that add or remove dice in certain situations show “+2d” or “−2d” next to the attribute or ability, with the explanation on hover.'],
  ['Beber a próxima poção antes de digerir a atual agora pede que você marque que o Mestre permitiu. Dano Agravado lembra como se cura no descanso.','Drinking the next potion before digesting the current one now asks you to confirm the GM allowed it. Aggravated damage reminds you how rest heals it.']]],
 ['2026-12-06T19:57',['Modos de cena, ações em combate e cobertura','Scene modes, combat actions and cover'],[
  ['Na aba Jogo, escolha Combate, Exploração ou Social: as rolagens mais usadas naquele tipo de cena ficam a um toque, e o Combate esconde o que não se usa na luta.','On the Play tab, pick Combat, Exploration or Social: the rolls that scene uses most are one tap away, and Combat hides what you do not use in a fight.'],
  ['As ações em combate do Livro de Regras (agarrar, derrubar, desarmar, fintar…) aparecem com o teste e o resultado. No rolador, marque a cobertura ou camuflagem do alvo e se você mirou.','The Rulebook combat actions (grapple, trip, disarm, feint…) show their roll and result. In the roller, mark the target\'s cover or concealment and whether you aimed.'],
  ['A rolagem de Sequência deixa escolher de que Sequência é o efeito, com a dificuldade do capítulo 5; a ficha na nuvem mostra quando e em que aparelho foi salva por último.','The Sequence roll lets you pick which Sequence the effect is from, with the Chapter 5 difficulty; cloud sheets show when and on which device they were last saved.']]],
 ['2026-12-06T17:57',['Bônus de dados à vista, enquetes e pedido de rolagem','Bonus dice at a glance, polls and roll requests'],[
  ['Na ficha, os atributos agora vão até 10 pontos na barra, com o bônus da Sequência e o teto marcados.','On the sheet, attributes now show up to 10 dots on the bar, with the Sequence bonus and the ceiling marked.'],
  ['Quando uma habilidade dá dados extras em certas situações (“+1d em testes de Atletismo”), aparece um “+1d” ao lado do atributo ou da habilidade. Passe o mouse ou toque para ver de onde vem e quando vale. Funciona em todos os Caminhos.','When an ability grants extra dice in certain situations (“+1d on Athletics rolls”), a “+1d” appears next to the attribute or ability. Hover or tap it to see where it comes from and when it applies. Works on every pathway.'],
  ['Na campanha, o Mestre pode abrir enquetes (data da próxima sessão, próximo destino) e pedir uma rolagem a todos; cada jogador rola direto pela própria ficha.','In campaigns, the GM can open polls (next session date, next destination) and ask everyone for a roll; each player rolls straight from their own sheet.']]],
 ['2026-12-06T17:17',['Cartões de habilidade para imprimir','Printable ability cards'],[
  ['Na aba Imprimir, “Cartões de habilidade” acrescenta um cartão por habilidade da Sequência atual, no tamanho de uma carta de baralho, para recortar e levar à mesa. “Só os cartões” imprime apenas eles.','On the Print tab, “Ability cards” adds one card per ability of the current Sequence, the size of a playing card, to cut out and bring to the table. “Only the cards” prints just those.']]],
 ['2026-12-06T17:03',['O que vem nas próximas Sequências','What comes in the next Sequences'],[
  ['Na lista de habilidades da ficha, “O que vem neste Caminho” mostra os nomes das habilidades das duas próximas Sequências, novas e aprimoradas, sem adiantar o texto completo.','In the sheet’s ability list, “Coming next on this Pathway” shows the names of the abilities in the next two Sequences, new and enhanced, without giving away the full text.']]],
 ['2026-12-06T17:01',['Diário anota avanços e a Escada','The Journal records advancement and the Ladder'],[
  ['Ao beber a poção, o Diário ganha uma entrada com a nova Sequência e o que aconteceu; ao descer na Escada da Perda de Controle, também. As entradas saem no idioma da ficha e podem ser editadas.','When you drink a potion, the Journal gets an entry with the new Sequence and what happened; the same when you go down the Loss of Control Ladder. Entries use the sheet’s language and can be edited.']]],
 ['2026-12-06T16:58',['Alto contraste e fonte de leitura fácil','High contrast and easy-reading font'],[
  ['No rodapé: “Alto contraste” clareia o texto e reforça bordas e foco; “Fonte de leitura fácil” troca a letra do site pela Atkinson Hyperlegible. As duas ficam guardadas no aparelho.','In the footer: “High contrast” brightens text and strengthens borders and focus; “Easy-reading font” switches the site to Atkinson Hyperlegible. Both are saved on this device.'],
  ['A tecla G abre o glossário de qualquer página.','The G key opens the glossary from any page.']]],
 ['2026-12-06T16:54',['Ficha mais segura: desfazer, travar e salvo','A safer sheet: undo, lock and saved status'],[
  ['Ctrl+Z desfaz e Ctrl+Y refaz as últimas 20 mudanças da ficha; também há um botão Desfazer em “Opções”.','Ctrl+Z undoes and Ctrl+Y redoes the last 20 changes to the sheet; there is also an Undo button under “Options”.'],
  ['“Travar construção” impede mudar atributos e habilidades sem querer durante o jogo, e um indicador discreto mostra há quanto tempo a ficha foi salva.','“Lock build” prevents changing attributes and abilities by accident during play, and a quiet indicator shows how long ago the sheet was saved.'],
  ['Se algo falhar ao calcular uma aba, só aquela aba mostra um aviso; fichas com dados corrompidos abrem normalmente. Na impressão, dá para escolher o idioma sem trocar o da tela.','If something fails while calculating a tab, only that tab shows a notice; sheets with corrupted data open normally. When printing you can pick the language without changing the screen’s.']]],
 ['2026-12-06T16:42',['Rastreador do Mestre mais rápido','A faster GM tracker'],[
  ['Marque várias ameaças e aplique dano ou cura em todas de uma vez.','Select several threats and apply damage or healing to all of them at once.'],
  ['Cada ameaça pode ter um efeito com rodadas; ele conta sozinho a cada rodada nova e some ao acabar, com aviso.','Each threat can carry an effect with a number of rounds; it counts down on each new round and disappears with a notice when it ends.'],
  ['Botão Desfazer e atalhos de teclado: N para o próximo turno, P para pausar e Ctrl+Z para desfazer. O rastreador também ficou legível no celular.','An Undo button and keyboard shortcuts: N for next turn, P to pause and Ctrl+Z to undo. The tracker is also readable on phones now.']]],
 ['2026-12-06T16:36',['Planejamento do Mestre','GM planning'],[
  ['Nova área só do Mestre na campanha: cenas planejadas (pronta, jogada, pulada), pistas e quem sabe cada uma, fios soltos, NPCs com tags e aparições, lugares, organizações, artefatos e com quem estão, dívidas e favores, linha do tempo e Pontos de Transgressão somados por jogador.','A new GM-only area in the campaign: planned scenes (ready, played, skipped), clues and who knows each, loose threads, NPCs with tags and appearances, places, organizations, artifacts and who holds them, debts and favors, a timeline and Transgression Points totalled per player.'],
  ['Uma busca procura em todas as listas, e tudo salva sozinho.','One search looks through every list, and everything saves by itself.']]],
 ['2026-12-06T16:33',['Sessão nº, pausa e “é a sua vez”','Session number, pause and “your turn”'],[
  ['Os jogadores veem o número da sessão, contado pela presença que o Mestre registra.','Players see the session number, counted from the attendance the GM records.'],
  ['Na ordem de iniciativa, o Mestre pode ocultar um NPC e pausar a mesa; quem está com a ficha da vez vê “É a sua vez”.','In the initiative order the GM can hide an NPC and pause the table; whoever owns the sheet whose turn it is sees “It is your turn”.'],
  ['Na campanha, o botão “Estou pronto para a sessão” avisa a mesa pelo registro.','In the campaign, the “I am ready for the session” button lets the table know through the log.']]],
 ['2026-12-06T16:16',['Mesa ao vivo nas campanhas','Live table in campaigns'],[
  ['O Mestre pode mostrar a cena atual, as regras da casa (com selo) e um link de música do YouTube ou do Spotify, que só abre quando o jogador clica.','The GM can show the current scene, house rules (with a seal) and a YouTube or Spotify music link that only opens when a player clicks it.'],
  ['Documentos para os jogadores (carta, recorte, bilhete) ficam guardados até o Mestre marcar “Revelar” e aparecem em papel envelhecido na campanha e na ficha.','Handouts for the players (letter, clipping, note) stay hidden until the GM ticks “Reveal”, then show on aged paper in the campaign and on the sheet.'],
  ['O Mestre pode mostrar a ordem de iniciativa aos jogadores: só nomes e iniciativa, com a rodada e de quem é a vez; dano e notas continuam só com ele.','The GM can show the initiative order to the players: names and initiative only, with the round and whose turn it is; damage and notes stay with the GM.']]],
 ['2026-12-06T16:11',['B&M nas redes sociais','B&M on social media'],[
  ['O rodapé de todas as páginas e o painel da comunidade na página inicial ganharam um botão para cada rede oficial: YouTube, Instagram, TikTok, X, Bluesky, Threads e Tumblr.','The footer of every page and the community panel on the home page now have a button for each official network: YouTube, Instagram, TikTok, X, Bluesky, Threads and Tumblr.']]],
 ['2026-12-06T16:00',['Correções nas Novidades e na ficha em português','Fixes to News and to the Portuguese sheet'],[
  ['As cinco últimas Novidades apareciam como letras soltas; agora mostram o texto inteiro, e as datas passam a ser as da publicação real.','The last five News entries showed as stray letters; they now show the full text, and dates are the real publication dates.'],
  ['Ficha no celular: a faixa fixa do topo ficou mais baixa; Números grandes, Botões grandes, Regras e idioma ficam em “Opções”.','Sheet on phones: the sticky top bar is shorter; Big numbers, Large buttons, Rules and language sit under “Options”.'],
  ['Ficha em português: armas, Forma Mítica, combate social, modificadores da rolagem e rolagens sem dados estavam em inglês e foram traduzidos.','Portuguese sheet: weapons, Mythic Form, social combat, roll modifiers and rolls with no dice were still in English and are now translated.']]],
 ['2026-12-06T06:05',['Dados Míticos e nome oficial em inglês','Mythic dice and official English names'],[
  ['Ficha, rolador: com a Forma de Criatura Mítica ativa, os dados que ela soma aparecem com cor própria.','Sheet, roller: with the Mythic Creature Form active, the dice it adds show in their own color.'],
  ['Ficha e compêndio em português: a opção “Nome em inglês” mostra o nome oficial em inglês ao lado de cada habilidade.','Sheet and compendium in Portuguese: the “English name” option shows the official English name next to each ability.']]],
 ['2026-12-06T05:57',['Munição no Combate','Ammunition in Combat'],[
  ['Ficha, Combate: com uma arma de fogo, marque “Contar munição”; cada Ataque gasta um tiro, há o botão Recarregar e a capacidade fica no próprio item.','Sheet, Combat: with a firearm, tick “Count ammunition”; each Attack spends a round, there is a Reload button and the capacity is kept on the item.'],
  ['Ao terminar a criação, a ficha nova traz atalhos para compartilhar e para entrar na campanha do Mestre.','When you finish creating a character, the new sheet offers shortcuts to share it and to join your GM’s campaign.']]],
 ['2026-12-06T05:52',['Habilidades em Novas e Aprimoramentos, com visão curta','Abilities split into New and Enhancements, with a short view'],[
  ['Ficha: as habilidades de cada Sequência aparecem separadas em novas e aprimoramentos, como nos Volumes.','Sheet: each Sequence’s abilities are split into new abilities and enhancements, as in the Volumes.'],
  ['O botão “Visão curta” mostra só as primeiras linhas de cada habilidade; clique no texto para ler inteiro.','The “Short view” button shows only the first lines of each ability; click a text to read it all.']]],
 ['2026-12-06T05:50',['Condições no topo, botões grandes e papel Carta','Conditions on top, large buttons and Letter paper'],[
  ['Ficha: a faixa fixa do topo mostra as condições ativas.','Sheet: the sticky top bar shows active conditions.'],
  ['O botão “Botões grandes” facilita jogar num tablet na mesa.','The “Large buttons” toggle makes playing on a tablet at the table easier.'],
  ['Aba Imprimir: escolha entre A4 e Carta. Cada ficha também pode ter uma cor própria nos detalhes.','Print tab: choose A4 or Letter. Each sheet can also have its own accent color.']]],
 ['2026-12-06T05:45',['Rolador com fórmula, teste oposto e estendido','Roller with formula, opposed and extended rolls'],[
  ['Ficha, rolador: o resultado mostra a conta da parada (atributo, habilidade, bônus, ferimentos e condições).','Sheet, roller: the result shows how the pool adds up (attribute, ability, bonus, wounds and conditions).'],
  ['Teste oposto com os sucessos do oponente e teste estendido somando rolagens até uma meta.','Opposed rolls against the opponent’s successes, and extended rolls adding up toward a goal.'],
  ['Combate: marcador “Reação gasta nesta rodada”. A ficha também avisa quando o navegador não consegue salvar.','Combat: a “Reaction used this round” marker. The sheet also warns when the browser cannot save.']]],
 ['2026-12-06T05:34',['Visão Espiritual com botão próprio','Spirit Vision with its own button'],[
  ['Ficha, aba Jogo: botão de Visão Espiritual que marca quando ela está ativa, também na faixa fixa do topo.','Sheet, Play tab: a Spirit Vision button that shows when it is active, also on the pinned top strip.']]],
 ['2026-12-06T05:33',['Sequências sempre à mão no compêndio','Sequences always at hand in the compendium'],[
  ['No computador, a linha do Caminho e das Sequências fica fixa sob o topo enquanto você lê as habilidades.','On a computer, the Pathway and Sequence row stays pinned under the top bar while you read the abilities.']]],
 ['2026-12-06T05:22',['A conta dos pontos na Construção','The points math on the Build tab'],[
  ['Ficha, Construção: uma linha mostra onde foram os pontos de customização (Determinação, Antecedentes, Atributos, Habilidades, Sequência, Vantagens) e quanto os Defeitos devolveram.','Sheet, Build: one line shows where the customization points went (Determination, Backgrounds, Attributes, Abilities, Sequence, Advantages) and how much Flaws gave back.']]],
 ['2026-12-06T05:10',['Estatística da sessão e vibração ao rolar','Session stats and vibration on roll'],[
  ['Ficha, aba Jogo: estatística da sessão (rolagens, média de sucessos, Falhas Catastróficas), escondida até você abrir; zera no Interlúdio.','Sheet, Play tab: session stats (rolls, average successes, Catastrophic Failures), hidden until you open it; resets at the Interlude.'],
  ['Vibração curta ao rolar, no celular, desligada por padrão.','A short vibration on roll, on phones, off by default.']]],
 ['2026-12-06T05:00',['Versão dos livros no rodapé','Book version in the footer'],[
  ['Rodapé: "Livros versão 1.2 · Erratas" mostra qual versão o site segue e leva ao que mudou.','Footer: "Books version 1.2 · Errata" shows which version the site follows and leads to what changed.']]],
 ['2026-12-06T04:50',['Cada jogador com sua cor','Each player with their own colour'],[
  ['Campanha: cada jogador tem uma cor fixa no registro de rolagens, na lista de membros e nas fichas do painel do Mestre.','Campaign: each player has a fixed colour in the roll log, the member list and the sheets on the GM panel.'],
  ['Início: a carta do dia só carrega quando você chega até ela.','Home: the card of the day only loads when you scroll to it.']]],
 ['2026-12-06T04:43',['O que mudou desde a sua última visita','What changed since your last visit'],[
  ['Início: quem volta vê numa linha quantas novidades saíram e qual é a mais recente.','Home: returning visitors see in one line how many updates came out and which is the latest.'],
  ['Transições da interface em até 200 ms.','Interface transitions run in 200 ms or less.']]],
 ['2026-12-06T04:40',['Origem do personagem e títulos em ordem','Character origin and headings in order'],[
  ['Construção: de onde o personagem vem (Loen, Intis, Feysac e outros) e exemplos de conceito tirados da obra.','Build: where the character comes from (Loen, Intis, Feysac and others) and concept examples from the novels.'],
  ['Leitores de tela: títulos em ordem em todas as páginas e um título principal na ficha.','Screen readers: headings in order on every page and a main heading on the sheet.']]],
 ['2026-12-06T04:35',['Fé do personagem e crédito no retrato','Character faith and portrait credit'],[
  ['Construção: campo de fé com as sete igrejas ortodoxas.','Build: a faith field with the seven orthodox churches.'],
  ['Retrato: lembrete de creditar o artista quando a imagem for de outra pessoa.','Portrait: a reminder to credit the artist when the image is someone else\'s.']]],
 ['2026-12-06T04:24',['Menu e dicas mais à mão','Menu and tips closer at hand'],[
  ['O menu do celular fecha ao tocar fora ou com Esc.','The phone menu closes when you tap outside or press Esc.'],
  ['Botões só de ícone mostram o que fazem ao passar o mouse.','Icon-only buttons show what they do on hover.'],
  ['Diário: contagem de palavras escondida num recolhível.','Journal: word count tucked away in a collapsible.']]],
 ['2026-12-06T04:23',['Números grandes, guia de avanço e dicas sob controle','Big numbers, an advancement guide and tips under control'],[
  ['Ficha: botão "Números grandes" deixa Integridade, Espiritualidade e Determinação legíveis do outro lado da mesa.','Sheet: a "Big numbers" button makes Integrity, Spirituality and Determination readable across the table.'],
  ['Novo guia "Como avançar de Sequência", em cinco passos.','New guide "How to advance a Sequence", in five steps.'],
  ['Rodapé: "Desligar as dicas" esconde ajudas e apresentações de uma vez.','Footer: "Turn tips off" hides help and introductions at once.'],
  ['Interlúdio: lembra de anotar a Atuação da sessão.','Interlude: reminds you to log the session\'s Acting.']]],
 ['2026-12-06T04:00',['Apresentação, acessibilidade e roteiro','Introduction, accessibility and roadmap'],[
  ['Início: uma frase sobre o jogo para quem nunca leu Lord of the Mysteries, com "O que é um Beyonder?".','Home: one sentence about the game for anyone who never read Lord of the Mysteries, with "What is a Beyonder?".'],
  ['Livros em PDF com pasta própria para cada idioma.','PDF books with a folder for each language.'],
  ['Novas páginas: Acessibilidade (o que já funciona, o que falta e como relatar) e Roteiro (o que já foi feito e o que falta).','New pages: Accessibility (what works, what is missing and how to report) and Roadmap (what is done and what is left).'],
  ['Compêndio: leitura em sépia, cabeçalho fixo em tabelas longas e, no Gerador, clima e hora do dia em Backlund.','Compendium: sepia reading, sticky headers on long tables and, in the Generator, weather and time of day in Backlund.'],
  ['Datas com o mês por extenso.','Dates with the month spelled out.']]]
];
// Até o bm-v72 as Novidades tinham datas adiantadas (até 10/12/2026). Quem guardou uma delas como “vista” volta para a mais nova real,
// senão as próximas novidades ficariam marcadas como vistas até essa data.
try{const p0=prof();if(p0.news&&p0.news>NEWS[0][0]){p0.news=NEWS[0][0];save()}}catch(e){}
export const newsUnseen=()=>prof().news<NEWS[0][0];
// Novidades desde a última visita (só para quem já viu alguma; quem chega pela primeira vez não recebe a lista toda).
export const newsSince=()=>{const v=prof().news;return v?NEWS.filter(n=>n[0]>v):[]};
export async function news(el){const s=e();const p=prof();let OLD=[];try{OLD=await fetch('data/news-old.json').then(r=>r.json())}catch(x){}const ALL=NEWS.concat(OLD);const seen=p.news;const i=L==='pt'?0:1;const fmt=d=>new Date(String(d).slice(0,10)+'T12:00:00').toLocaleDateString(L==='pt'?'pt-BR':'en',{day:'numeric',month:'long',year:'numeric'});
 el.innerHTML=`${banner('spirit-world')}<article class="prose"><h1>${esc(s.newsH)}</h1><p class="sub">${esc(s.newsS)}</p>${ALL.map(([d,t2,items])=>`<section class="nw"><h2>${esc(t2[i])}${d>seen?` <span class="badge">${esc(s.newsNew)}</span>`:''}</h2><p class="muted sm"><time datetime="${d}">${esc(fmt(d))}</time></p><ul>${items.map(x=>`<li>${esc(x[i])}</li>`).join('')}</ul></section>`).join('')}</article>`;
 p.news=NEWS[0][0];save();ev('news')}

// ---------- reportar erro ----------
// Detalhes técnicos para o relatório: nada de nome, notas ou conta; só o que ajuda a reproduzir.
async function reportInfo(r){let v='?';try{v=((await fetch('sw.js',{cache:'no-store'}).then(x=>x.text())).match(/bm-v\d+/)||['?'])[0]}catch(x){}
 const ua=navigator.userAgent,br=(ua.match(/(Firefox|Edg|OPR|Chrome|Safari)\/[\d.]+/)||[ua.slice(0,40)])[0].replace('Edg','Edge'),os=/Android/.test(ua)?'Android':/iPhone|iPad/.test(ua)?'iOS':/Windows/.test(ua)?'Windows':/Mac OS/.test(ua)?'macOS':/Linux/.test(ua)?'Linux':'';
 let sh='';if(/^#\/ficha\//.test(r)){try{const rc=(JSON.parse(localStorage.getItem('bm-recent')||'[]')||[])[0];if(rc&&rc.path)sh=`${rc.path}${rc.seq!=null?' · Seq. '+rc.seq:''}`}catch(x){}}
 const err=(self.__bmErr||[]).slice(-3).join(' | ');
 return {v,ua:`${br}${os?' · '+os:''}`,scr:`${innerWidth}×${innerHeight} @${devicePixelRatio||1}x`,sh,err}}
export async function report(){const s=e();const r=location.hash||'#/';await copy(s.reportTx(r,L==='pt'?'PT-BR':'EN',await reportInfo(r)));toast(s.reportOk);
 const url=L==='pt'?new URL('discord/',location.href.split('#')[0]).href:'https://discord.com/channels/'+LINKS.guild+'/1572062896391716884';setTimeout(()=>window.open(url,'_blank','noopener'),700)}
