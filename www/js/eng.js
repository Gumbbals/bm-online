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
  el.innerHTML=`<div class="qz-r" style="--acc:var(--p-${ARTKEY[top]||'paragon'},var(--gold))"><div class="qz-art">${pathArt(top,{cls:'',sizes:'(max-width:700px) 60vw, 320px',alt:''})||`<span class="tc-noart">${sym(top)}</span>`}</div>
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
const NEWS=[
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
  ['Datas com o mês por extenso.','Dates with the month spelled out.']]],
 ['2026-12-06T00:54',['Nomes de NPC, Equipar e treino de regras','NPC names, Equip and rules practice'],[
  ['Compêndio, Gerador: nomes de NPC da época para Loen e Intis; na criação, botão para sugerir um nome.','Compendium, Generator: period NPC names for Loen and Intis; in creation, a button to suggest a name.'],
  ['Inventário: botão Equipar nas armas, que vai direto para o ataque rápido.','Inventory: an Equip button on weapons, straight to the quick attack.'],
  ['Novo treino de regras com dez perguntas e a explicação de cada resposta (Guias).','New rules practice with ten questions and the explanation of each answer (Guides).']]],
 ['2026-12-06T00:28',['Correção no inventário, origem dos itens e livro-caixa','Inventory fix, item origins and a ledger'],[
  ['Correção: armas carregadas voltaram a contar na carga, e itens guardados em outro lugar não aparecem mais como arma.','Fix: carried weapons count toward load again, and items stored elsewhere no longer show up as weapons.'],
  ['Inventário: campo opcional "de onde veio" em cada item, que a busca também encontra.','Inventory: an optional "where it came from" field on each item, which search also finds.'],
  ['Dinheiro: "para quê" em cada gasto ou ganho e um livro-caixa com datas.','Money: a "what for" note on each expense or gain, and a dated ledger.']]],
 ['2026-12-06T00:05',['Presença, Transgressão e Escada com motivo','Attendance, and reasons for Transgression and the Ladder'],[
  ['Painel do Mestre: presença por sessão, só o Mestre vê.','GM panel: attendance per session, only the GM sees it.'],
  ['Ficha: cada Ponto de Transgressão guarda de onde veio (troca de Caminho, Artefato, ritual, à mão).','Sheet: each Transgression Point keeps where it came from (pathway switch, Artifact, ritual, by hand).'],
  ['Ficha: cada descida na Escada da Perda de Controle fica registrada com data e motivo.','Sheet: each step down the Loss of Control Ladder is recorded with date and reason.'],
  ['Impressão da ficha sem letra menor que 9 pt.','Printed sheet never uses type below 9 pt.']]],
 ['2026-12-05T23:41',['Atuações, Digestão no painel e segurança da mesa','Actings, Digestion on the panel and table safety'],[
  ['Ficha: registro de Atuações com data e caixa "Aprovada pelo Mestre", no card de Avanço.','Sheet: Acting log with dates and an "Approved by the GM" box, in the Advancement card.'],
  ['Painel do Mestre: Digestão de cada personagem, quem está pronto para avançar e quantas Atuações esperam conferência.','GM panel: each character\'s Digestion, who is ready to advance and how many Actings wait to be checked.'],
  ['Campanha: resumo da última sessão e Linhas e Véus da mesa, visíveis para todos os jogadores.','Campaign: last-session recap and the table\'s Lines and Veils, visible to every player.'],
  ['Ficha: nome, Integridade, Espiritualidade e Determinação ficam à vista ao rolar a página, com um destaque rápido quando mudam.','Sheet: name, Integrity, Spirituality and Determination stay in view as you scroll, with a quick highlight when they change.'],
  ['Notas do Mestre: botão que marca a hora. Apagar campanha pede o nome dela; as fichas dos jogadores ficam.','GM notes: a button that stamps the time. Deleting a campaign asks for its name; players keep their sheets.']]],
 ['2026-12-05T23:17',['Ficha arrumável, etiquetas e modo leitura','Tidy sheet, tags and reading mode'],[
  ['Ficha: cada bloco tem um botão para recolher; o que você recolhe fica assim neste aparelho.','Sheet: every block has a collapse button; what you collapse stays that way on this device.'],
  ['Minhas fichas: etiquetas livres ("principal", "one-shot") e filtro por etiqueta.','My sheets: free tags ("main", "one-shot") and a tag filter.'],
  ['Compêndio: trilha "Compêndio › Caminhos › Caminho › Sequência" e modo leitura sem topo e com largura confortável.','Compendium: a "Compendium › Pathways › Pathway › Sequence" trail and a reading mode without the top bar and with a comfortable width.'],
  ['Modo sessão: lembrete de pausa opcional (60, 90 ou 120 minutos), desligado por padrão e sem som.','Session mode: optional break reminder (60, 90 or 120 minutes), off by default and silent.'],
  ['Criação guiada avisa quando você já tem um personagem com o mesmo nome.','Guided creation warns when you already have a character with the same name.'],
  ['Leitores de tela: as caixas de Integridade dizem quantas estão livres e o tipo de cada dano.','Screen readers: the Integrity boxes say how many are free and the type of each damage.']]],
 ['2026-12-05T22:52',['Mesa mais fácil de conduzir','Running the table, made easier'],[
  ['Painel do Mestre: busca por personagem, NPC (ameaças) ou página da wiki, e modo compacto que mostra só nomes e Integridade.','GM panel: search by character, NPC (threats) or wiki page, and a compact mode that shows only names and Integrity.'],
  ['Início: "Sua próxima sessão" com dia e hora no seu fuso, para quem está numa campanha com data marcada.','Home: "Your next session" with day and time in your time zone, for players in a campaign with a date set.'],
  ['Campanhas encerradas podem ser arquivadas pelo Mestre e reabertas depois; fichas, wiki e notas ficam guardadas.','The GM can archive a finished campaign and reopen it later; sheets, wiki and notes stay saved.'],
  ['Ao terminar a criação guiada, a ficha abre na aba Jogo com uma dica de como rolar.','After guided creation, the sheet opens on the Play tab with a tip on how to roll.']]],
 ['2026-12-05T22:31',['Nota do Mestre em cada personagem','GM note on each character'],[
  ['Painel do Mestre: cada ficha da mesa tem um campo de nota rápida ("devendo resposta sobre o pacto") que só o Mestre vê.','GM panel: each sheet at the table has a quick note field ("owes an answer about the pact") that only the GM sees.']]],
 ['2026-12-05T22:15',['Ameaça a partir de um Caminho','Threat from a Pathway'],[
  ['Painel do Mestre: "Do Caminho…" adiciona uma ameaça com o nome da Sequência escolhida, a Integridade e a Espiritualidade dela, prontas para ajustar.','GM panel: "From a Pathway…" adds a threat with the chosen Sequence\'s name, Integrity and Spirituality, ready to adjust.']]],
 ['2026-12-05T21:58',['Mais três guias','Three more guides'],[
  ['Guias novos com as tabelas do livro: "Mundo e facções", "Montando ameaças" e "Segurança de mesa", este com link para o TTRPG Safety Toolkit. Agora são dez.','New guides with the book tables: "The world and its factions", "Building threats" and "Table safety", the last with a link to the TTRPG Safety Toolkit. There are ten now.']]],
 ['2026-12-05T21:40',['Itens guardados fora da carga','Stored items outside the load'],[
  ['Equipamento: marque um item como "Guardado em outro lugar" (casa, banco, cofre). Ele continua na lista e deixa de contar na carga.','Gear: mark an item as "Stored elsewhere" (home, bank, safe). It stays on the list and no longer counts toward the load.']]],
 ['2026-12-05T21:17',['Pessoas e organizações no Diário','People and organizations in the Journal'],[
  ['Cada pessoa do Diário pode ter uma relação (aliado, rival, inimigo, contato, quem deve a quem), e há um bloco novo de Organizações com cargo e relação com o grupo.','Each person in the Journal can have a relationship (ally, rival, enemy, contact, who owes whom), and a new Organizations block records rank and standing.']]],
 ['2026-12-05T21:00',['Ficha em português mais completa','A more complete Portuguese sheet'],[
  ['Uma varredura achou 29 frases da ficha que apareciam em inglês na versão em português (ritual, Escada, cura, condições, códigos). Todas traduzidas.','A scan found 29 sheet phrases that showed in English on the Portuguese version (ritual, Ladder, healing, conditions, codes). All translated.']]],
 ['2026-12-05T20:41',['Rolagens rápidas fixas','Pinned quick rolls'],[
  ['Aba Jogo: a ★ ao lado de uma rolagem rápida deixa a parada fixa no topo (até 8); as outras continuam sendo as suas últimas rolagens.','Play tab: the ★ next to a quick roll keeps that pool pinned at the top (up to 8); the others are still your latest rolls.'],
  ['Ficha em português: o aviso de Conhecimento sem pontos e a marca de perícia sem treino agora aparecem traduzidos.','Portuguese sheet: the no-points Knowledge warning and the untrained skill mark are now translated.']]],
 ['2026-12-05T20:23',['Guias de ritual e de Artefatos Selados','Ritual and Sealed Artifact guides'],[
  ['Dois guias novos com as tabelas do livro: "Como se faz um ritual" (os seis passos, alvo, nome honorífico, sacrifício, suspender) e "Características e Artefatos Selados" (origem, graus de perigo, Efeito, Defeito e Protocolo).','Two new guides with the book tables: "How to perform a ritual" (the six steps, target, honorific name, sacrifice, suspending) and "Characteristics and Sealed Artifacts" (origin, danger grades, Effect, Flaw and Protocol).']]],
 ['2026-12-05T20:05',['Guia de Sequências altas e ajuda em cada tela','High Sequences guide and help on each screen'],[
  ['Novo guia "Sequências altas na mesa": alcance dos poderes, Forma Mítica, Autoridades e campanhas de ascensão, com as tabelas do livro.','New "High Sequences at the table" guide: reach of powers, Mythical Form, Authorities and ascension campaigns, with the book tables.'],
  ['Um botão "?" no topo do Compêndio, de Minhas fichas e da campanha leva direto à ajuda daquela tela.','A "?" button at the top of the Compendium, My sheets and the campaign leads straight to that screen\'s help.']]],
 ['2026-12-05T19:49',['Marcos do personagem','Character milestones'],[
  ['Cada poção bebida fica registrada no Diário: Sequência, Caminho, sessão e data. Desfazer a poção apaga o marco junto.','Every potion you drink is recorded in the Journal: Sequence, Pathway, session and date. Undoing the potion removes the milestone too.']]],
 ['2026-12-05T19:32',['Wiki da mesa','Table wiki'],[
  ['Campanha: o Mestre escreve páginas sobre lugares, pessoas e fatos, e todos da mesa leem. [[Título]] liga uma página à outra.','Campaign: the GM writes pages about places, people and facts, and everyone at the table reads them. [[Title]] links one page to another.']]],
 ['2026-12-05T19:14',['Caminhos por grupo na criação','Pathways by group in creation'],[
  ['Criação guiada: os 22 Caminhos aparecem nos 9 grupos, com o título do Grande Antigo de cada um; o Caminho escolhido mostra os vizinhos e a partir de que Sequência dá para trocar.','Guided creation: the 22 Pathways appear in their 9 groups, with each group\'s Great Old One title; the chosen Pathway shows its neighbors and from which Sequence a switch is possible.']]],
 ['2026-12-05T18:56',['Imprimir um Caminho inteiro','Print a whole Pathway'],[
  ['As páginas públicas dos Caminhos (os 22, em PT e EN) ganharam "Imprimir este Caminho": papel branco, uma Sequência por página e nenhuma habilidade cortada ao meio.','The public Pathway pages (all 22, in PT and EN) now have "Print this Pathway": white paper, one Sequence per page and no ability split in half.']]],
 ['2026-12-05T18:40',['Privacidade mais clara e próxima sessão na lista','Clearer privacy page and next session in the list'],[
  ['Privacidade: explica a cópia diária das fichas (só no seu navegador) e por que não há aviso de cookies: o site não usa cookies de rastreio.','Privacy: explains the daily sheet backup (only in your browser) and why there is no cookie banner: the site uses no tracking cookies.'],
  ['Campanhas: a lista mostra a data da próxima sessão de cada mesa, no seu horário.','Campaigns: the list shows each table\'s next session date, in your own time.']]],
 ['2026-12-05T18:24',['Guia para o Mestre e "Sou Mestre" no início','GM guide and "I am the GM" on the home page'],[
  ['Novo guia "Para o Mestre", com as tabelas do capítulo 10 (ciclo da sessão, interlúdios, recompensas, fechamento de arcos) e um resumo do que a campanha do site oferece.','New "For the GM" guide, with the chapter 10 tables (session cycle, interludes, rewards, closing arcs) and a summary of what the site\'s campaigns offer.'],
  ['O início agora tem três caminhos claros: criar personagem, minhas fichas e Sou Mestre, além do link para os guias.','The home page now has three clear paths: create a character, my sheets and I am the GM, plus a link to the guides.']]],
 ['2026-12-05T18:08',['Registro da mesa para o Discord','Table log for Discord'],[
  ['Campanha: "Copiar para o Discord" copia as rolagens em ordem, com o nome da campanha e a data, já no tamanho de uma mensagem do Discord.','Campaign: "Copy for Discord" copies the rolls in order, with the campaign name and date, already sized for a Discord message.'],
  ['Erratas: a troca de "selamento" por "selagem" nos Volumes I e II em português entrou na lista da próxima revisão.','Errata: replacing "selamento" with "selagem" in the Portuguese Volumes I and II is now on the list for the next revision.']]],
 ['2026-12-05T17:53',['Próxima sessão no seu horário','Next session in your own time'],[
  ['O Mestre marca a data da próxima sessão na campanha; cada jogador vê o dia e a hora no fuso do próprio aparelho, no topo da campanha e da ficha.','The GM sets the date of the next session in the campaign; each player sees the day and time in their own device\'s time zone, at the top of the campaign and of the sheet.']]],
 ['2026-12-05T17:33',['Usos e cargas na aba Jogo','Uses and charges on the Play tab'],[
  ['Conte usos por cena ou por dia, cargas de talismã e munição. "Nova cena" recarrega os de cena; o descanso recarrega também os de dia. A ficha só registra: a regra continua com a mesa.','Track uses per scene or per day, talisman charges and ammunition. "New scene" refills the per-scene ones; a rest also refills the per-day ones. The sheet only keeps count: the rule stays with the table.']]],
 ['2026-12-05T17:18',['Retrato do Paragon e aviso do Mestre','Paragon portrait and GM notice'],[
  ['O Caminho do Paragon ganhou retrato, como os outros 21. A arte veio da comunidade; se é sua, fale conosco no Discord.','The Paragon Pathway now has a portrait, like the other 21. The art came from the community; if it is yours, tell us on Discord.'],
  ['Campanhas: o Mestre escreve um aviso para a mesa e põe o link do canal no Discord. Os dois aparecem no topo da campanha e das fichas vinculadas, sem pop-up.','Campaigns: the GM writes a notice for the table and adds the Discord channel link. Both show at the top of the campaign and of linked sheets, with no pop-up.']]],
 ['2026-12-05T17:02',['Desfazer e leitura ajustável','Undo and adjustable reading'],[
  ['Arquivou ou excluiu uma ficha sem querer? O aviso traz "Desfazer" por alguns segundos.','Archived or deleted a sheet by mistake? The notice offers "Undo" for a few seconds.'],
  ['Compêndio: aumente ou diminua o texto das habilidades e espace as linhas; a escolha fica lembrada.','Compendium: make ability text larger or smaller and widen the line spacing; your choice is remembered.']]],
 ['2026-12-05T16:48',['Nota da sessão, rodadas e fichas em ordem','Session note, rounds and sorted sheets'],[
  ['Aba Jogo: nota da sessão logo abaixo das rolagens rápidas, que o Interlúdio passa para o Diário, e um contador de rodadas para quem joga sem campanha online.','Play tab: a session note right below quick rolls, which the Interlude moves to the Journal, and a round counter for tables playing without an online campaign.'],
  ['Minhas fichas: ordene por edição, nome ou Sequência; a escolha fica lembrada.','My sheets: sort by last edit, name or Sequence; your choice is remembered.'],
  ['Equipamento: busca no inventário quando ele passa de 12 itens. Novas entradas do Diário nascem no idioma da ficha ("Sessão 3").','Gear: inventory search once it passes 12 items. New Journal entries are titled in the sheet language ("Session 3").']]],
 ['2026-12-05T16:33',['Guias com as tabelas do livro e "continuar lendo"','Guides with the book tables and "continue reading"'],[
  ['Guias: como funciona uma poção, como funciona a Perda de Controle e troca de caminho, cada um com as tabelas do Livro de Regras que regem o assunto.','Guides: how a potion works, how Loss of Control works and switching Pathways, each with the Rulebook tables that govern the topic.'],
  ['O início lembra o último Caminho e Sequência que você leu no compêndio.','The home page remembers the last Pathway and Sequence you read in the compendium.'],
  ['Tabelas: a primeira coluna volta a ser lida em texto normal.','Tables: the first column reads as normal text again.']]],
 ['2026-12-05T16:18',['Diário com busca, conta mais clara e "selagem" em todo o site','Searchable journal, clearer account page and consistent terms'],[
  ['Diário da ficha: busca por palavra, fixar uma entrada no topo e exportar tudo em Markdown.','Sheet journal: search by word, pin an entry to the top and export everything as Markdown.'],
  ['Conta: quantas fichas estão na conta e quantas só neste aparelho, com um botão para baixar todas.','Account: how many sheets are in your account and how many only on this device, with a button to download them all.'],
  ['Perda de Controle: aviso discreto a um degrau do Descontrole Absoluto; no degrau 4, a ficha lembra que o personagem passa ao Narrador, sem travar nada.','Loss of Control: a quiet warning one rung from Absolute Loss of Control; at rung 4 the sheet notes the character passes to the Narrator, without locking anything.'],
  ['Textos em português usam "selagem", o termo do sistema, em todos os Caminhos.','Portuguese texts now use the system term "selagem" across every Pathway.'],
  ['Busca: o Caminho da Roda da Fortuna abria a página do Tolo. Corrigido.','Search: the Wheel of Fortune Pathway opened the Fool page. Fixed.']]],
 ['2026-12-05T16:04',['Arquivar fichas, rolar nas tabelas e relatório de erro completo','Archive sheets, roll on tables and a fuller error report'],[
  ['Minhas fichas: arquive personagens mortos ou aposentados sem apagar nada. Eles ficam em "Arquivadas" e entram no Exportar todas.','My sheets: archive dead or retired characters without deleting anything. They stay under "Archived" and are included in Export all.'],
  ['Tabelas do livro com 1d10 ganharam um botão de rolar que marca a linha sorteada.','Book tables with a 1d10 column now have a roll button that highlights the result.'],
  ['"Reportar erro" copia também a versão do site, o navegador, o tamanho da tela e os últimos erros da página, sem nenhum dado pessoal.','"Report a problem" now also copies the site version, browser, screen size and the page\'s last errors, with no personal data.'],
  ['Ficha: as teclas 1 a 6 trocam de aba quando você não está digitando. A aba do navegador mostra o símbolo do Caminho.','Sheet: keys 1 to 6 switch tabs when you are not typing. The browser tab shows the Pathway symbol.'],
  ['Rolador: animação mais curta e setas do teclado para mudar a dificuldade. Ficha compartilhada mostra quando foi atualizada.','Roller: shorter animation and arrow keys to change the difficulty. Shared sheets show when they were last updated.']]],
 ['2026-12-05T15:48',['Poção e ritual no compêndio, busca mais rápida e cópia de segurança diária','Potion and ritual in the compendium, faster search and daily backup'],[
  ['Compêndio: cada Sequência mostra a poção (método de atuação, ingredientes principais e suplementares) ou o ritual de avanço, fechados por padrão para quem não quer spoiler, e o grupo do Caminho com os vizinhos e a regra de Permutabilidade.','Compendium: each Sequence shows its potion (acting method, main and supplementary ingredients) or advancement ritual, closed by default for anyone avoiding spoilers, plus the Pathway group with its neighbors and the Permutability rule.'],
  ['Cada habilidade tem um link próprio: copie e cole no Discord para mostrar aquele poder.','Every ability has its own link: copy it and paste it on Discord to show that power.'],
  ['Busca (Ctrl K) abre na hora, destaca o termo e entende "seq 5 espelho" para filtrar pela Sequência.','Search (Ctrl K) opens instantly, highlights the term and understands "seq 5 mirror" to filter by Sequence.'],
  ['Minhas fichas: uma cópia de segurança por dia das fichas deste aparelho, dos últimos 7 dias, que se restaura como cópias sem substituir nada; e um aviso quando o espaço do navegador estiver quase cheio.','My sheets: one backup a day of the sheets on this device, for the last 7 days, restored as copies without replacing anything; and a warning when the browser storage is almost full.'],
  ['O nome do personagem aparece no título da aba do navegador.','The character name shows in the browser tab title.']]],
 ['2026-12-05T15:19',['Perguntas frequentes, Grande Antigo revisado e backup das fichas','FAQ, revised Great Old One and sheet backup'],[
  ['Perguntas frequentes com as dúvidas que mais aparecem no Discord, respondidas como o autor respondeu lá.','FAQ with the questions that come up most on Discord, answered the way the author answered them there.'],
  ['Grande Antigo: a ficha oferece o ritual revisado que o autor anunciou no Discord (30 sucessos, +1 dado por Âncora viva, Falha Catastrófica corta o progresso pela metade, novo teste em grande momento da história) e um modo sandbox para testar fichas sem o ritual. A regra do livro continua sendo o padrão.','Great Old One: the sheet offers the revised ritual the author announced on Discord (30 successes, +1 die per living Anchor, a Catastrophic Failure halves the progress, another roll on a major story beat) and a sandbox mode to test builds without the ritual. The book rule stays the default.'],
  ['Minhas fichas: Exportar todas num arquivo, Importar esse arquivo de volta (sempre como fichas novas) e filtro quando a lista passa de seis fichas.','My sheets: Export all to one file, Import that file back (always as new sheets) and a filter once the list has more than six sheets.'],
  ['A ficha reabre na última aba que você usou; uma ficha pronta abre direto em Jogo.','The sheet reopens on the last tab you used; a finished sheet opens straight on Play.'],
  ['Integridade na metade ou menos ganha alerta em cor e em texto; no celular, os campos de número abrem o teclado numérico e a roda do mouse não muda valores sem querer.','Integrity at half or less gets a colour and text alert; on phones, number fields open the numeric keypad, and the mouse wheel no longer changes values by accident.'],
  ['Todos os dados da ficha e do rolador são sorteados com o gerador criptográfico do navegador.','Every die on the sheet and the roller is drawn with the browser’s cryptographic generator.']]],
 ['2026-12-05T14:54',['Continuar de onde parou, glossário e erratas no site','Pick up where you left off, glossary and errata on the site'],[
  ['Início: "Continue de onde parou" abre a última ficha, mostra as três mais recentes e lembra a criação guiada inacabada.','Home: "Pick up where you left off" opens your last sheet, shows the three most recent ones and reminds you of an unfinished guided creation.'],
  ['Glossário PT↔EN com os termos oficiais (Defeito/Flaw, selagem, Determinação e os nomes de Caminhos e Sequências), com busca nos dois idiomas.','PT↔EN glossary with the official terms (Defeito/Flaw, selagem/sealing, Determination and every Pathway and Sequence name), searchable in both languages.'],
  ['Página de Erratas com as correções dos livros, o que já está nos PDFs e o que vem na próxima revisão.','Errata page with the book corrections: what is already in the PDFs and what comes in the next revision.'],
  ['Rolador: lembra a última parada, guarda as 50 últimas rolagens no aparelho, tem motivo da rolagem, botão Repetir e dados comuns (1d4 a 1d100).','Dice roller: remembers your last pool, keeps the last 50 rolls on your device, has a roll reason, a Repeat button and plain dice (1d4 to 1d100).'],
  ['Escudo do Narrador com as tabelas do Livro de Regras que mais se consultam: dificuldade, graus de resultado, dano, descanso e moeda.','Narrator’s screen now has the Rulebook tables people look up most: difficulty, degrees of result, damage, rest and currency.'],
  ['Busca: acha pelo nome nos dois idiomas ("Seer" acha o Vidente) e lembra as últimas 5 buscas.','Search: finds names in both languages ("Vidente" finds the Seer) and remembers your last 5 searches.'],
  ['Endereços diretos como /fichas e /compendio/caminhos/Fool funcionam, e os links antigos com # continuam iguais.','Direct addresses like /fichas and /compendio/caminhos/Fool now work, and old links with # still do.'],
  ['A ficha em português abre bem mais rápido: os textos longos das habilidades chegam logo depois.','The sheet in Portuguese opens much faster: long ability texts arrive right after.']]],
 ['2026-12-01T22:06',['Tabelas do livro, personagens prontos e ficha que funciona sem internet','Rulebook tables, ready-made characters and a sheet that works offline'],[
  ['Compêndio → Tabelas: as 236 tabelas do Livro de Regras num lugar só, por capítulo, com busca por qualquer palavra. Pedido da comunidade no Discord.','Compendium → Tables: all 236 Rulebook tables in one place, by chapter, searchable by any word. Requested by the community on Discord.'],
  ['22 personagens prontos, um por Caminho: em Minhas fichas → Personagem pronto. Cada um vem com nome, conceito, arquétipo e os pontos já distribuídos.','22 ready-made characters, one per Pathway: My sheets → Ready-made character. Each comes with a name, a concept, an archetype and points already spent.'],
  ['Ficha na nuvem sem internet: as mudanças ficam guardadas no aparelho e sobem sozinhas quando a conexão volta.','Cloud sheets offline: changes are kept on your device and sync by themselves when you are back online.'],
  ['Cada card de regra da ficha mostra o capítulo e a seção do livro de onde a regra vem.','Every rule card on the sheet shows the book chapter and section the rule comes from.'],
  ['Link de ficha compartilhada com cartão próprio no Discord e nas redes.','Shared sheet links now show their own preview card on Discord and social media.'],
  ['“Narrador” em todo o site, como nos livros; botões e tamanhos de texto iguais no site e na ficha.','“Narrator” across the site, as in the books; buttons and text sizes now match between site and sheet.'],
  ['O app instalado ganhou atalhos (Fichas, Criar, Compêndio, Campanhas).','The installed app now has shortcuts (Sheets, Create, Compendium, Campaigns).']]],
 ['2026-12-01T12:00',['Busca que ensina, cópia de qualquer rolagem e visual unificado','Search that teaches, copy any roll and a unified look'],[
  ['A busca (Ctrl K) agora responde “como fazer”: trocar de caminho, personagem rápido, criar ou entrar numa campanha, recuperar ficha apagada, imprimir.','Search (Ctrl K) now answers “how to”: switch Pathway, quick character, create or join a campaign, recover a deleted sheet, print.'],
  ['Registro de rolagens da ficha: cada linha tem um botão para copiar já formatado para o Discord, não só a última.','Sheet roll log: every line has a button to copy it formatted for Discord, not just the last one.'],
  ['Site, ficha e páginas dos Caminhos passam a usar as mesmas cores e fontes de um só lugar.','Site, sheet and Pathway pages now share the same colors and fonts from a single place.']]],
 ['2026-12-01T11:00',['Distribuição sugerida e vários caminhos na criação','Suggested build and multiple pathways in creation'],[
  ['Novo botão “Distribuição sugerida para este Caminho”: preenche atributos (7/5/3), habilidades (13/8/5) e antecedentes seguindo o perfil do Caminho, e você ajusta depois.','New “Suggested build for this Pathway” button: fills attributes (7/5/3), abilities (13/8/5) and backgrounds following the Pathway’s profile, and you adjust afterwards.'],
  ['Criação guiada de Alta Sequência: na etapa da Sequência dá para registrar as trocas de caminho feitas antes da campanha.','Guided High Sequence creation: the Sequence step now lets you record Pathway switches made before the campaign.'],
  ['Ficha em português: Forma de Criatura Mítica, exaustão, avisos de Determinação e o seletor de caminhos não aparecem mais em inglês.','Portuguese sheet: Mythical Creature Form, exhaustion, Determination warnings and the pathway picker no longer show up in English.']]],
 ['2026-12-01T10:00',['Site offline, compêndio no Google e ficha impressa legível','Offline site, compendium on Google and a readable printed sheet'],[
  ['Depois da primeira visita, o site e a ficha abrem sem internet (fichas locais, compêndio e rolagens). Quando sai uma versão nova, um aviso oferece recarregar.','After your first visit, the site and the sheet open without internet (local sheets, compendium and rolls). When a new version ships, a notice offers to reload.'],
  ['Os 22 Caminhos ganharam páginas próprias em português e inglês, com todas as Sequências e habilidades, para quem busca no Google.','The 22 Pathways now have their own pages in Portuguese and English, with every Sequence and ability, for people searching on Google.'],
  ['A aba Imprimir sai em tinta escura no papel branco, em A4.','The Print tab now comes out in dark ink on white A4 paper.']]],
 ['2026-12-01T09:00',['Ficha mais acessível e rolagem em um toque','A more accessible sheet and one-tap rolls'],[
  ['Rolagens rápidas no topo da aba Jogo: um toque rola Percepção + Investigação e as outras paradas que você mais usa, com as condições e penalidades já aplicadas.','Quick rolls at the top of the Play tab: one tap rolls Perception + Investigation and the other pools you use most, with conditions and penalties already applied.'],
  ['Leitores de tela: todo campo da ficha tem nome e o resultado das rolagens é anunciado. Janelas da ficha prendem o foco e fecham com Esc.','Screen readers: every sheet field has a name and roll results are announced. Sheet dialogs keep focus inside and close with Esc.'],
  ['Mais contraste nos rótulos pequenos e alvos de toque maiores nas seções que abrem e fecham.','More contrast on small labels and bigger touch targets on expandable sections.']]],
 ['2026-12-01T08:00',['Site e ficha mais rápidos','Faster site and sheet'],[
  ['A página inicial aparece de imediato: o texto já vem no HTML e os dados dos 22 Caminhos (2,5 MB) só são baixados quando você busca no compêndio.','The home page shows up right away: its text ships in the HTML, and the data for all 22 Pathways (2.5 MB) only downloads when you search the compendium.'],
  ['Fontes menores (woff2) e habilidades baixadas por Caminho: a primeira visita caiu de 1,5 MB para cerca de 450 KB e a ficha abre na metade do tempo.','Smaller fonts (woff2) and abilities fetched per Pathway: a first visit dropped from 1.5 MB to about 450 KB, and the sheet opens in half the time.'],
  ['Correção: o que você digitava na ficha antes de ela terminar de carregar podia sumir. Agora a ficha só libera a edição quando os dados chegam.','Fix: anything typed into the sheet before it finished loading could vanish. The sheet now unlocks editing only once its data has arrived.']]],
 ['2026-12-01T07:00',['Habilidades que mudam a ficha na hora','Abilities that change the sheet instantly'],[
  ['Os ganhos de atributo escritos nas habilidades (ex.: Vidente +1 Percepção, Sem Face +1 Aparência e Manipulação) agora entram na ficha sozinhos, com a origem de cada um e a opção de desligar.','Attribute gains written in abilities (e.g. Seer +1 Perception, Faceless +1 Appearance and Manipulation) now apply to the sheet on their own, each showing where it comes from, and can be switched off.'],
  ['Fichas antigas que já tinham esses ganhos somados em “extra” não contam o bônus duas vezes: a ficha pergunta se deve passar para o automático.','Older sheets that already had these gains added in “extra” don\'t count them twice: the sheet asks whether to switch them to automatic.'],
  ['Criação guiada: segue o idioma escolhido no site e avisa quando sobram pontos gratuitos sem distribuir.','Guided creation: follows the language chosen on the site and warns when free points are left unplaced.']]],
 ['2026-12-01T06:00',['Lixeira e proteção contra perda de fichas','Trash and protection against losing sheets'],[
  ['Excluir uma ficha agora a manda para a Lixeira, em Fichas, onde ela fica 30 dias e pode ser restaurada.','Deleting a sheet now sends it to the Trash, under Sheets, where it stays for 30 days and can be restored.'],
  ['Se a mesma ficha for editada em duas abas ou aparelhos, o site avisa em vez de apagar uma das versões: você escolhe guardar a sua como cópia ou gravar por cima.','If the same sheet is edited in two tabs or devices, the site warns you instead of erasing one version: you choose to keep yours as a copy or save over it.'],
  ['Mais segurança: o site passou a enviar cabeçalhos de proteção do navegador.','Better security: the site now sends browser protection headers.']]],
 ['2026-12-01',['Troca de Caminho e Beyonders de vários caminhos','Pathway switching and multi-pathway Beyonders'],[
  ['Na ficha, a partir da Sequência 4 (Senhor dos Mistérios: Sequência 3), dá para escolher o caminho vizinho da próxima poção: beber a poção do outro caminho é a troca, com o teste de Determinação máxima do livro.','On the sheet, from Sequence 4 (Lord of Mysteries: Sequence 3), you can pick the neighboring pathway of your next potion: drinking the other pathway\'s potion is the switch, with the book\'s maximum Determination roll.'],
  ['Na criação de Sequências Altas, o card Múltiplos caminhos registra Beyonders de 2 ou 3 caminhos; na Sequência 0, o caminho até Grande Antigo, com o Ritual de Acomodação Sefirótica.','In High Sequence creation, the Multiple pathways card records 2- or 3-pathway Beyonders; at Sequence 0, the road to Great Old One, with the Sefirotic Accommodation Ritual.'],
  ['Correções: textos da poção que apareciam em inglês na ficha em português.','Fixes: potion texts that showed in English on the Portuguese sheet.']]],
 ['2026-11-29',['Endereço novo: beyonders-mysteries.web.app','New address: beyonders-mysteries.web.app'],[
  ['O site agora tem o nome do jogo no endereço. O endereço antigo continua funcionando.','The site now carries the game\'s name in its address. The old address still works.'],
  ['Fichas salvas só neste aparelho podem ser levadas para o endereço novo com um clique, pelo aviso no endereço antigo.','Sheets saved only on this device can be moved to the new address in one click, from the notice on the old address.'],
  ['Link do Discord para divulgar: beyonders-mysteries.web.app/discord','Discord link to share: beyonders-mysteries.web.app/discord']]],
 ['2026-11-28',['Convite novo para o Discord a cada clique','A fresh Discord invite on every click'],[
  ['O botão do Discord agora gera um convite de uso único, válido por 30 minutos, só para você.','The Discord button now creates a single-use invite, valid for 30 minutes, just for you.'],
  ['Link fixo para divulgar: beyonders-mysteries.web.app/discord','Fixed link to share: beyonders-mysteries.web.app/discord']]],
 ['2026-11-27',['Comunidade, perfil público e desafio da semana','Community, public profile and weekly challenge'],[
  ['Comunidade: uma vitrine com as fichas que os jogadores escolheram mostrar, com curtidas.','Community: a showcase of the sheets players chose to show, with likes.'],
  ['Perfil público opcional, desligado por padrão, com link próprio.','Optional public profile, off by default, with its own link.'],
  ['Desafio da semana: um objetivo por semana, o mesmo para todos, sem penalidade para quem não fizer.','Weekly challenge: one goal a week, the same for everyone, with no penalty if you skip it.'],
  ['Reações nas rolagens da campanha.','Reactions on campaign rolls.'],
  ['Mural de apoiadores.','Supporters wall.']]],
 ['2026-11-26',['Cartas dos Caminhos, favoritas e a escada','Pathway cards, favorites and the ladder'],[
  ['Nova aba Cartas no compêndio: os 22 Caminhos em cartas que viram.','New Cards tab in the compendium: the 22 Pathways as cards that flip.'],
  ['Estrela nas habilidades para guardar favoritas, com filtro próprio.','A star on abilities to keep favorites, with its own filter.'],
  ['A aba Escada ganhou a escada vertical: cada degrau abre as habilidades daquela Sequência.','The Ladder tab gained the vertical ladder: each rung opens that Sequence\'s abilities.'],
  ['Os painéis do Escudo do Narrador podem ser reordenados.','The Narrator’s Screen panels can be reordered.'],
  ['Textos discretos ficaram mais legíveis.','Muted text is now easier to read.']]],
 ['2026-11-25',['Modo sessão e ficha mais leve','Session mode and a lighter sheet'],[
  ['Modo sessão na campanha: esconde o menu, amplia os números da mesa, mantém a tela acesa, marca o tempo e mostra um resumo ao encerrar.','Session mode in a campaign: hides the menu, enlarges the table numbers, keeps the screen awake, tracks time and shows a summary at the end.'],
  ['Som de dados opcional, desligado por padrão.','Optional dice sound, off by default.'],
  ['A ficha abre mais rápido: o arquivo principal caiu de 5 MB para menos de 300 KB.','The sheet opens faster: its main file went from 5 MB to under 300 KB.']]],
 ['2026-11-24',['Galeria, link público e cerimônia de avanço','Gallery, public link and advancement ceremony'],[
  ['Galeria com 32 personagens e 10 lugares em arte oficial, e a opção de usar um deles como retrato da ficha.','Gallery with 32 characters and 10 places in official art, and the option to use one as your sheet portrait.'],
  ['Botão Compartilhar na ficha: gera um link público só de leitura.','Share button on the sheet: creates a public, read-only link.'],
  ['Cerimônia de avanço ao beber uma poção.','Advancement ceremony when you drink a potion.'],
  ['Perfil e conquistas agora acompanham a sua conta em qualquer aparelho.','Profile and achievements now follow your account to any device.'],
  ['Convite de campanha por link.','Campaign invite by link.']]],
 ['2026-11-23',['Retrato, perfil e carta do dia','Portrait, profile and card of the day'],[
  ['Retrato do personagem na ficha, com editor rápido de ícone: arraste, dê zoom e salve.','Character portrait on the sheet, with a quick icon editor: drag, zoom and save.'],
  ['Carta do dia e revelação do dia na página inicial.','Card of the day and revelation of the day on the home page.'],
  ['Perfil com dias acima da névoa, barra de digestão, títulos, 45 conquistas e a coleção do Compêndio.','Profile with days above the fog, digestion bar, titles, 45 achievements and the Compendium collection.'],
  ['Teste "Qual é o seu Caminho?" com cartão para compartilhar.','"Which Pathway are you?" test with a card to share.'],
  ['Comparador de Caminhos no Compêndio e cartão de personagem em imagem.','Pathway comparison in the Compendium and a character card as an image.']]],
 ['2026-11-22',['Imagens, tarô e busca','Images, tarot and search'],[
  ['Arte oficial dos Caminhos e dos capítulos em todo o site, com página de créditos.','Official Pathway and chapter art across the site, with a credits page.'],
  ['Tiragem de três cartas na página inicial e busca com Ctrl K.','Three-card draw on the home page and search with Ctrl K.'],
  ['Ficha inteira em português, incluindo fórmulas, rituais e avisos.','The whole sheet in Portuguese, including formulas, rituals and warnings.']]],
 ['2026-11-21',['Habilidades oficiais','Official abilities'],[
  ['As 2.085 habilidades da ficha e do Compêndio agora vêm direto dos Volumes I e II.','All 2,085 abilities on the sheet and in the Compendium now come straight from Volumes I and II.'],
  ['Tetos de atributo elevados por habilidades entram na ficha e no Compêndio.','Attribute ceilings raised by abilities now show on the sheet and in the Compendium.']]],
 ['2026-11-20',['Vantagens e apoio','Advantages and support'],[
  ['Todas as vantagens e desvantagens do livro para escolher, e a opção de criar as suas.','Every advantage and disadvantage from the book to pick from, plus your own custom ones.'],
  ['Apoia.se e LivePix para quem quiser apoiar o projeto.','Apoia.se and LivePix for those who want to support the project.']]],
];
// Até o bm-v72 as Novidades tinham datas adiantadas (até 10/12/2026). Quem guardou uma delas como “vista” volta para a mais nova real,
// senão as próximas novidades ficariam marcadas como vistas até essa data.
try{const p0=prof();if(p0.news&&p0.news>NEWS[0][0]){p0.news=NEWS[0][0];save()}}catch(e){}
export const newsUnseen=()=>prof().news<NEWS[0][0];
// Novidades desde a última visita (só para quem já viu alguma; quem chega pela primeira vez não recebe a lista toda).
export const newsSince=()=>{const v=prof().news;return v?NEWS.filter(n=>n[0]>v):[]};
export async function news(el){const s=e();const p=prof();const seen=p.news;const i=L==='pt'?0:1;const fmt=d=>new Date(String(d).slice(0,10)+'T12:00:00').toLocaleDateString(L==='pt'?'pt-BR':'en',{day:'numeric',month:'long',year:'numeric'});
 el.innerHTML=`${banner('spirit-world')}<article class="prose"><h1>${esc(s.newsH)}</h1><p class="sub">${esc(s.newsS)}</p>${NEWS.map(([d,t2,items])=>`<section class="nw"><h2>${esc(t2[i])}${d>seen?` <span class="badge">${esc(s.newsNew)}</span>`:''}</h2><p class="muted sm"><time datetime="${d}">${esc(fmt(d))}</time></p><ul>${items.map(x=>`<li>${esc(x[i])}</li>`).join('')}</ul></section>`).join('')}</article>`;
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
