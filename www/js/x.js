// Interações novas: arte com crédito, tiragem de tarô, busca (Ctrl+K), primeira visita e créditos.
import {$,$$,esc,L,core,caminhos,sym,pathName,N} from './util.js';

const RM=matchMedia('(prefers-reduced-motion: reduce)');
export const ARTKEY={Fool:'fool',Door:'door',Error:'error',Visionary:'visionary',Sun:'sun',Tyrant:'tyrant','Hanged Man':'hanged','White Tower':'whitetower',Darkness:'darkness',Death:'death','Twilight Giant':'twilight','Red Priest':'redpriest',Demoness:'demoness',Hermit:'hermit','Black Emperor':'blackemperor',Justiciar:'justiciar',Mother:'mother',Moon:'moon',Chained:'chained',Abyss:'abyss','Wheel of Fortune':'wheel',Paragon:'paragon'};
const CARDW=[320,640];
// Item 821: descrição curta de cada arte (o que se vê na cena), usada quando a imagem é conteúdo e não enfeite ao lado de um nome.
const ALT={"pw_abyss":["Figura de chifres num trono de ossos e crânios de feras.","A horned figure on a throne of bones and beast skulls."],"pw_blackemperor":["Monarca de coroa e manto de arminho, com joias azuis no peito.","A crowned monarch in an ermine cloak with blue jewels on his chest."],"pw_chained":["Figura envolta em ataduras e correntes, com uma flor vermelha no peito, entre flores escarlates.","A figure wrapped in bandages and chains, a red flower on its chest, among scarlet blooms."],"pw_darkness":["Homem de sobretudo escuro e colete com corrente de relógio.","A man in a dark overcoat and a waistcoat with a watch chain."],"pw_death":["Homem de cartola e casaca diante de um emblema prateado.","A man in a top hat and tailcoat before a silver emblem."],"pw_demoness":["Mulher de cabelos longos e escuros, de vestido azul e capa.","A woman with long dark hair in a blue dress and cape."],"pw_door":["Jovem de chapéu, blusa rendada e xale franjado.","A young woman in a hat, lace blouse and fringed shawl."],"pw_error":["Homem de monóculo e casaca longa, com um corvo atrás.","A man with a monocle and a long coat, a raven behind him."],"pw_fool":["Figura de cartola, rosto na sombra, sentada num trono em meio à névoa.","A top-hatted figure, face in shadow, seated on a throne in the fog."],"pw_hanged":["Portão de ferro trancado com correntes.","An iron gate locked with chains."],"pw_hermit":["Mulher de óculos e casaco roxo, com um astrolábio na cintura.","A bespectacled woman in a purple coat with an astrolabe at her belt."],"pw_justiciar":["Jovem de cabelo loiro curto e colete, de braços cruzados.","A young person with short blond hair and a waistcoat, arms crossed."],"pw_moon":["Homem de capa e camisa de babados ao lado de uma boneca de vestido vermelho.","A caped man in a ruffled shirt beside a doll in a red dress."],"pw_mother":["Homem de chapéu e suspensórios, com as mangas arregaçadas.","A man in a hat and braces, sleeves rolled up."],"pw_paragon":["Homem de óculos de solda trabalhando entre faíscas.","A man in welding goggles working amid sparks."],"pw_redpriest":["Homem de faixa na testa e casaca militar diante de chamas.","A man in a headband and military coat before flames."],"pw_sun":["Jovem loiro de camisa branca e faixa amarela diante de um sol.","A blond youth in a white shirt and yellow sash before a sun emblem."],"pw_twilight":["Guerreiro grisalho com cicatriz e uma espada às costas.","A grey-haired, scarred warrior with a sword on his back."],"pw_tyrant":["Homem de cabelos escuros e casaco longo.","A dark-haired man in a long coat."],"pw_visionary":["Jovem loira de vestido verde, com flores no cabelo.","A blonde young woman in a green dress with flowers in her hair."],"pw_wheel":["Bebê num carrinho de ferro ornamentado, com uma figura de preto atrás.","A baby in an ornate iron pram, a figure in black behind it."],"pw_whitetower":["Jovem de casaco bege segurando um livro, com uma espada na cintura.","A young woman in a beige coat holding a book, a sword at her hip."],"ch1":["Telhados de uma cidade vitoriana sob nuvens, com as torres de uma catedral.","Rooftops of a Victorian city under clouds, with cathedral spires."],"ch2":["Mãos sobre cartas de tarô dispostas num círculo místico.","Hands over tarot cards laid on a mystic circle."],"ch3":["Homem de colete lendo à escrivaninha, com um quadro de pistas na parede.","A man in a waistcoat reading at a desk, a clue board on the wall."],"ch4":["Homem preparando uma poção entre vidros e instrumentos.","A man preparing a potion among glassware and instruments."],"ch5":["Redemoinho de névoa escura com um castelo distante no centro.","A vortex of dark fog with a distant castle at its centre."],"ch6":["Figura sentada a uma mesa com velas, diante de janelas altas e chuvosas.","A figure seated at a candlelit table before tall, rainy windows."],"ch7":["Rosto refletido num pequeno espelho de bolso.","A face reflected in a small pocket mirror."],"ch8":["Homem de cartola disparando um revólver no meio de uma batalha.","A man in a top hat firing a revolver in the middle of a battle."],"ch9":["Rosto assustado, com um olho cercado de mãos pálidas.","A frightened face, one eye ringed by pale hands."],"ch10":["Grupo de figuras armadas sob um céu de tempestade com relâmpagos.","A group of armed figures under a stormy sky with lightning."],"cover_v1":["Castelo gótico de muitas torres sob um céu sombrio.","A many-towered Gothic castle under a gloomy sky."],"cover_v2":["Duas figuras de capa observando uma cidade de cúpulas vermelhas.","Two cloaked figures overlooking a city of red domes."]};
export const artAlt=k=>{const a=ALT[k];return a?a[L==='pt'?0:1]:''};
// Itens 484 e 928: crédito curto sob a arte, com link para a página de créditos
export const artCredit=k=>`<a class="artcr" href="#/creditos">${esc(k==='pw_paragon'?(L==='pt'?'Arte da comunidade, autor a confirmar':'Community art, author to be confirmed'):(L==='pt'?'Arte oficial de Lord of the Mysteries · Qidian / Yuewen':'Official Lord of the Mysteries art · Qidian / Yuewen'))}</a>`;

// Retrato do Caminho. O do Paragon veio da comunidade (Reddit), recortado e ajustado pelo projeto; autor ainda não confirmado.
export function pathArt(path,{cls='',sizes='(max-width:600px) 45vw, 220px',alt='',desc=false}={}){const k=ARTKEY[path];if(!k)return '';if(desc)alt=artAlt('pw_'+k);
 return `<img class="${cls}" src="img/art/pw_${k}-320.webp" srcset="${CARDW.map(w=>`img/art/pw_${k}-${w}.webp ${w}w`).join(', ')}" sizes="${sizes}" width="320" height="451" loading="lazy" decoding="async" alt="${esc(alt)}">`}
export function sceneArt(key,{cls='',sizes='100vw',alt='',eager=false,desc=false}={}){if(desc)alt=artAlt(key);const ws=[640,1280,1570];
 return `<img class="${cls}" src="img/art/${key}-1280.webp" srcset="${ws.map(w=>`img/art/${key}-${w}.webp ${w}w`).join(', ')}" sizes="${sizes}" width="1570" height="1122" ${eager?'fetchpriority="high"':'loading="lazy"'} decoding="async" alt="${esc(alt)}">`}

const TX={pt:{
  tarotH:'Tire uma carta',tarotP:'Vinte e dois Caminhos esperam acima da névoa. Vire uma carta e veja qual deles chama por você.',
  pick:'Escolha uma das três cartas.',again:'Embaralhar de novo',make:n=>`Criar um ${n}`,read:'Ler o Caminho',seq9:'Sequência 9',
  domains:'Autoridades',drawn:n=>n===1?'Você já virou 1 das 22 cartas.':`Você já virou ${n} das 22 cartas.`,allDrawn:'Você já viu os 22 Caminhos. A névoa não guarda mais segredos de você.',
  hidden:'Carta virada para baixo',
  cmdTitle:'Buscar no B&M Online',cmdPh:'Caminho, Sequência, habilidade ou página…',cmdEmpty:'Nada encontrado. Tente o nome de um Caminho, de uma Sequência ou de uma habilidade.',
  cmdHow:'Como fazer',tasks:[['fichas','Trocar de caminho','Ficha → aba Jogo → card “Troca de caminho” ao chegar na Seq. 4 (grupo Senhor dos Mistérios: Seq. 3), ou ao beber a poção de um caminho vizinho','permutabilidade troca caminho vizinho mudar'],
   ['compendio/tabelas','Tabelas do livro (todas, com busca)','Compêndio → Tabelas','tabela tabelas livro regras dificuldade dano custo referencia consulta'],
   ['fichas','Personagem pronto (um por Caminho)','Minhas fichas → Personagem pronto → escolha o Beyonder','pronto pregen rapido personagem feito exemplo caminho'],
   ['criar','Distribuição sugerida (personagem rápido)','Criação guiada → etapa Atributos → “Distribuição sugerida para este Caminho”','pronto rapido automatico preencher sugerido build'],
   ['campanhas','Criar uma campanha','Campanhas → Criar campanha; depois compartilhe o código com a mesa','mesa mestre narrador grupo'],
   ['campanhas','Entrar numa campanha com código','Campanhas → Entrar com código; depois vincule sua ficha','codigo convite jogador entrar'],
   ['fichas','Recuperar ficha apagada','Minhas fichas → Lixeira (fica 30 dias)','lixeira restaurar excluida apagada'],
   ['fichas','Imprimir a ficha','Abra a ficha → aba Imprimir (A4)','pdf papel imprimir'],
   ['fichas','Rolar dados rápido','Ficha → aba Jogo → Rolagens rápidas (1 toque)','dado rolar teste rolagem discord'],
   ['fichas','Vários caminhos e Grande Antigo','Ficha → aba Construção → “Múltiplos caminhos”; aba Jogo → “Grande Antigo”','goo grande antigo seq 0 multiplos']],
  cmdGo:'Páginas',cmdPaths:'Caminhos',cmdSeqs:'Sequências',cmdAbl:'Habilidades',cmdHint:'Ctrl K abre esta busca de qualquer página.',search:'Buscar',
  pages:[['','Início'],['fichas','Minhas fichas'],['criar','Criar personagem'],['campanhas','Campanhas'],['compendio/caminhos','Compêndio · Caminhos'],['compendio/escada','Compêndio · Escada de poder'],['compendio/cartas','Compêndio · Cartas dos Caminhos'],['comunidade','Comunidade · Vitrine de fichas'],['apoiadores','Mural de apoiadores'],['compendio/rolador','Rolador de dados'],['compendio/gerador','Gerador de Narrador'],['compendio/escudo','Escudo do Narrador'],['perfil','Perfil e conquistas'],['teste','Teste: qual é o seu Caminho?'],['compendio/comparar','Compêndio · Comparar Caminhos'],['faq','Perguntas frequentes'],['guia','Guias: poção, Perda de Controle, troca de caminho'],['glossario','Glossário PT↔EN'],['erratas','Erratas dos livros'],['versao','Versão do site'],['novidades','Novidades'],['creditos','Créditos das imagens'],['sobre','Sobre']],
  tourT:['Bem-vindo à mesa','Sua primeira ficha','Jogue com o grupo','Consulte o livro'],
  tourP:['Este é o B&M Online: fichas, campanhas e o compêndio de Beyonders & Mysteries. Quatro passos rápidos mostram onde fica cada coisa.',
   'A criação guiada leva você do conceito ao Caminho em oito passos, conferindo as regras enquanto você escolhe.',
   'Em Campanhas o Narrador cria a mesa e compartilha um código. As fichas e as rolagens aparecem para ele ao vivo.',
   'O Compêndio traz as 2.085 habilidades oficiais dos 22 Caminhos. Ctrl K busca em tudo de qualquer página.'],
  tourNext:'Próximo',tourDone:'Começar',tourSkip:'Pular',
  credT:'Créditos das imagens',credS:'Toda imagem do site tem autor. Se você é o autor de alguma delas e quer que ela saia ou que o crédito mude, fale com a gente no Discord.',
  credOff:'Arte promocional oficial de Lord of the Mysteries',credOffD:'Retratos dos Caminhos, cenários e cenas usados no site e nos livros. Direitos: Cuttlefish That Loves Diving e Qidian / Yuewen Group (阅文集团).',
  credSym:'Símbolos dos 22 Caminhos',credSymD:'Redesenhados em vetor pelo projeto a partir dos símbolos oficiais da obra.',
  credFont:'Fontes',credFontD:'Cinzel (Natanael Gama) e EB Garamond (Georg Duffner e Octavio Pardo), sob a SIL Open Font License.',
  credNo:'Retrato do Caminho do Paragon: carta no estilo das ilustrações oficiais, compartilhada pela comunidade no Reddit, recortada e ajustada pelo projeto (moldura e título removidos). O autor ainda não está confirmado: se a arte é sua, fale conosco no Discord para receber o crédito ou pedir a retirada.'
 },en:{
  tarotH:'Draw a card',tarotP:'Twenty-two Pathways wait above the fog. Turn a card over and see which one calls to you.',
  pick:'Pick one of the three cards.',again:'Shuffle again',make:n=>`Create a ${n}`,read:'Read the Pathway',seq9:'Sequence 9',
  domains:'Authorities',drawn:n=>`You have turned ${n} of the 22 cards.`,allDrawn:'You have seen all 22 Pathways. The fog keeps no more secrets from you.',
  hidden:'Face-down card',
  cmdTitle:'Search B&M Online',cmdPh:'Pathway, Sequence, ability or page…',cmdEmpty:'Nothing found. Try the name of a Pathway, a Sequence or an ability.',
  cmdHow:'How to',tasks:[['fichas','Switch Pathway','Sheet → Play tab → “Pathway switch” card at Seq. 4 (Lord of Mysteries group: Seq. 3), or by drinking a neighboring Pathway’s potion','permutability switch pathway neighbor change'],
   ['compendio/tabelas','Rulebook tables (all, searchable)','Compendium → Tables','table tables book rules difficulty damage cost reference lookup'],
   ['fichas','Ready-made character (one per Pathway)','My sheets → Ready-made character → pick the Beyonder','premade pregen ready quick character example pathway'],
   ['criar','Suggested build (quick character)','Guided creation → Attributes step → “Suggested build for this Pathway”','premade quick automatic fill suggested build'],
   ['campanhas','Create a campaign','Campaigns → Create campaign; then share the code with your table','table gm narrator group'],
   ['campanhas','Join a campaign with a code','Campaigns → Join with code; then link your sheet','code invite player join'],
   ['fichas','Recover a deleted sheet','My sheets → Trash (kept 30 days)','trash restore deleted'],
   ['fichas','Print the sheet','Open the sheet → Print tab (A4)','pdf paper print'],
   ['fichas','Quick dice rolls','Sheet → Play tab → Quick rolls (one tap)','dice roll test discord'],
   ['fichas','Multiple pathways and Great Old One','Sheet → Build tab → “Multiple pathways”; Play tab → “Great Old One”','goo great old one seq 0 multiple']],
  cmdGo:'Pages',cmdPaths:'Pathways',cmdSeqs:'Sequences',cmdAbl:'Abilities',cmdHint:'Ctrl K opens this search from any page.',search:'Search',
  pages:[['','Home'],['fichas','My sheets'],['criar','Create a character'],['campanhas','Campaigns'],['compendio/caminhos','Compendium · Pathways'],['compendio/escada','Compendium · Power ladder'],['compendio/cartas','Compendium · Pathway cards'],['comunidade','Community · Sheet showcase'],['apoiadores','Supporters wall'],['compendio/rolador','Dice roller'],['compendio/gerador','Narrator generator'],['compendio/escudo','Narrator’s screen'],['perfil','Profile and achievements'],['teste','Test: which Pathway are you?'],['compendio/comparar','Compendium · Compare Pathways'],['faq','Frequently asked questions'],['guia','Guides: potions, Loss of Control, switching Pathways'],['glossario','PT↔EN glossary'],['erratas','Book errata'],['versao','Site version'],['novidades','What\'s new'],['creditos','Image credits'],['sobre','About']],
  tourT:['Welcome to the table','Your first sheet','Play with your group','Look it up'],
  tourP:['This is B&M Online: sheets, campaigns and the Beyonders & Mysteries compendium. Four quick steps show where everything lives.',
   'Guided creation takes you from concept to Pathway in eight steps, checking the rules as you choose.',
   'In Campaigns the Narrator creates the table and shares a code. Sheets and rolls show up for them live.',
   'The Compendium holds the 2,085 official abilities of the 22 Pathways. Ctrl K searches everything from any page.'],
  tourNext:'Next',tourDone:'Start',tourSkip:'Skip',
  credT:'Image credits',credS:'Every image on this site has an author. If you made one of them and want it removed or credited differently, tell us on Discord.',
  credOff:'Official Lord of the Mysteries promotional art',credOffD:'Pathway portraits, settings and scenes used on the site and in the books. Rights: Cuttlefish That Loves Diving and Qidian / Yuewen Group (阅文集团).',
  credSym:'Symbols of the 22 Pathways',credSymD:'Redrawn as vectors by the project from the official symbols of the novel.',
  credFont:'Typefaces',credFontD:'Cinzel (Natanael Gama) and EB Garamond (Georg Duffner and Octavio Pardo), under the SIL Open Font License.',
  credNo:'Paragon Pathway portrait: a card in the style of the official illustrations, shared by the community on Reddit, cropped and adjusted by the project (frame and title removed). Its author is not yet confirmed: if the art is yours, tell us on Discord to be credited or to have it removed.'
 }};
export const x=()=>TX[L];
// Estado vazio com arte e uma ação clara.
export function emptyState(kind){const E={pt:{sheets:['A névoa ainda não revelou ninguém.','Crie o primeiro Beyonder em oito passos guiados, ou abra uma ficha em branco se já conhece as regras.','Criar personagem','#/criar','ch3'],
  camps:['Nenhuma mesa reunida ainda.','Crie uma campanha e mande o código para o grupo, ou entre com o código que o seu Narrador enviou.','','','ch10']},
 en:{sheets:['The fog has revealed no one yet.','Create your first Beyonder in eight guided steps, or open a blank sheet if you already know the rules.','Create a character','#/criar','ch3'],
  camps:['No table gathered yet.','Create a campaign and send the code to your group, or join with the code your Narrator sent you.','','','ch10']}}[L][kind];
 return `<div class="empty2"><figure class="e2-fig">${sceneArt(E[4],{cls:'e2-art',sizes:'(max-width:700px) 100vw, 560px',desc:true})}<figcaption>${artCredit(E[4])}</figcaption></figure><div class="e2-t"><h2>${esc(E[0])}</h2><p class="sub">${esc(E[1])}</p>${E[2]?`<a class="btn" href="${E[3]}">${esc(E[2])}</a>`:''}</div></div>`}

// ---------- tiragem de tarô ----------
const SEEN='bm-tarot-seen';
const seen=()=>{try{return new Set(JSON.parse(localStorage.getItem(SEEN)||'[]'))}catch(e){return new Set()}};
const remember=k=>{try{const s=seen();s.add(k);localStorage.setItem(SEEN,JSON.stringify([...s]))}catch(e){}};
export async function tarot(el){const s=x();const {S,PT}=await core();
 const paths=S.P.map(p=>p[0]);
 const roman=['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII','XIX','XX','XXI','XXII'];
 const auth=p=>{const r=(S.AUTH||{})[p];return r?(L==='pt'?r.pt:r.en):''};
 function deal(){const pool=[...paths].sort(()=>Math.random()-.5).slice(0,3);
  el.innerHTML=`<div class="tarot-h"><h2>${esc(s.tarotH)}</h2><p class="sub">${esc(s.tarotP)}</p></div>
   <div class="spread" role="list">${pool.map((p,i)=>`<button class="tcard" type="button" role="listitem" data-p="${esc(p)}" style="--i:${i}" aria-label="${esc(s.hidden)} ${i+1}">
     <span class="tc-in"><span class="tc-back" aria-hidden="true"><span class="tc-orn">${sym('Fool','tc-sym')}</span></span>
     <span class="tc-front">${pathArt(p,{cls:'tc-art'})||`<span class="tc-noart">${sym(p)}</span>`}<span class="tc-num">${roman[paths.indexOf(p)]||''}</span><span class="tc-name">${esc(pathName(p))}</span></span></span></button>`).join('')}</div>
   <div class="tarot-r" id="tr" aria-live="polite"><p class="muted">${esc(s.pick)}</p></div>`;
  $$('.tcard',el).forEach(b=>b.addEventListener('click',()=>reveal(b)));
 }
 function reveal(b){if(el.querySelector('.tcard.up'))return;const p=b.dataset.p;b.classList.add('up');b.setAttribute('aria-label',pathName(p));
  $$('.tcard',el).forEach(o=>{if(o!==b)o.classList.add('away')});remember(p);dispatchEvent(new CustomEvent('bm-ev',{detail:{k:'tarot'}}));
  const seq9=S.SEQ[p][9],n=seen().size;
  const tr=$('#tr',el);tr.innerHTML=`<div class="tr-in" style="--acc:var(--p-${ARTKEY[p]||'paragon'},var(--gold))"><div class="sym-big">${sym(p)}</div><div><h3>${esc(pathName(p))}</h3><p class="muted">${esc(s.seq9)} · ${esc(N(seq9))}</p>${auth(p)?`<p>${esc(auth(p))}</p>`:''}
   <div class="row"><a class="btn" href="#/criar/${encodeURIComponent(p)}">${esc(s.make(N(seq9)))}</a><a class="btn ghost" href="#/compendio/caminhos/${encodeURIComponent(p)}">${esc(s.read)}</a><button class="btn ghost" type="button" id="again">${esc(s.again)}</button></div>
   <p class="muted sm">${esc(n>=22?s.allDrawn:s.drawn(n))}</p></div></div>`;
  $('#again',el).addEventListener('click',()=>{deal();const f=el.querySelector('.tcard');f&&f.focus()});
 }
 deal();
}

// ---------- busca (Ctrl+K) ----------
let IDX=null,TXT=null;
// Nomes vêm do índice leve data/busca.json (gerado no build); o texto das habilidades só é baixado se a busca precisar dele.
let SH=null;
async function index(){if(IDX)return IDX;const B=await fetch('data/busca.json').then(r=>{if(!r.ok)throw new Error('busca');return r.json()});const out=[];
 const PN={};for(const [pk,pt,en] of B.p){PN[pk]=[pt,en];out.push({t:'p',pt,en,href:`#/compendio/caminhos/${encodeURIComponent(pk)}`,pk})}
 const SN={};for(const [pk,n,pt,en] of B.s){const c=PN[pk]||[pk,pk];SN[pk+n]=[pt,en];out.push({t:'s',pt:`${pt} · ${c[0]}, Sequência ${n}`,en:`${en} · ${c[1]}, Sequence ${n}`,href:`#/compendio/caminhos/${encodeURIComponent(pk)}/${n}`,pk,n})}
 for(const [pk,n,pt,en,sl] of B.a){const c=PN[pk]||[pk,pk],q=SN[pk+n]||['',''];out.push({t:'a',pt,en,dpt:`${q[0]} · ${c[0]}`,den:`${q[1]} · ${c[1]}`,href:`#/compendio/caminhos/${encodeURIComponent(pk)}/${n}/${sl}`,pk,n})}
 {const sl=v=>'s-'+String(v||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,60);for(const [i,pt,en] of (B.g||[]))out.push({t:'g',pt:pt.replace(/\*/g,''),en:en.replace(/\*/g,''),i,spt:sl(pt),sen:sl(en)})}
 for(const [k,id,pt,en] of (B.r||[]))out.push({t:'r',pt:(id?id+' ':'')+pt,en:(id?id+' ':'')+en,href:`#/compendio/artefatos/${k}`});
 IDX=out;return out}
// texto das habilidades, na mesma ordem do índice (caminhos.json), carregado sob demanda
async function texts(){if(TXT)return TXT;const C=await caminhos();const t=[];for(const c of C)for(const q of c.seqs)for(const h of q.h)t.push([h[2],h[4]]);TXT=t;return t}
const fold=s=>String(s).normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
// mesmo slug das âncoras de habilidade do compêndio (comp.js)
const slug=v=>String(v||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,60);
// destaca o termo buscado, ignorando acentos e maiúsculas
function mk(text,v){text=String(text||'');if(!v)return esc(text);let f='',map=[];for(let i=0;i<text.length;i++){const c=fold(text[i]);for(let j=0;j<c.length;j++){f+=c[j];map.push(i)}}
 const at=f.indexOf(v);if(at<0)return esc(text);const a=map[at],b=(map[at+v.length-1]??text.length-1)+1;return esc(text.slice(0,a))+'<mark>'+esc(text.slice(a,b))+'</mark>'+esc(text.slice(b))}
// "seq 5 espelho", "sequência 5", "s5": filtra pela Sequência
function seqQ(v){const m=v.match(/(?:^|\s)(?:sequencia|sequence|seq\.?|s)\s*(\d)(?=\s|$)/);return m?{n:+m[1],v:(v.slice(0,m.index)+' '+v.slice(m.index+m[0].length)).replace(/\s+/g,' ').trim()}:{n:null,v}}
const recentQ=()=>{try{return JSON.parse(localStorage.getItem('bm-cmdq')||'[]').slice(0,5)}catch(e){return []}};
const saveQ=o=>{try{localStorage.setItem('bm-cmdq',JSON.stringify([o,...recentQ().filter(x=>x.q.toLowerCase()!==o.q.toLowerCase())].slice(0,5)))}catch(e){}};
export function cmdk(){const s=x();if($('#cmdk'))return;dispatchEvent(new CustomEvent('bm-ev',{detail:{k:'search'}}));
 const d=document.createElement('div');d.id='cmdk';d.className='cmdk';d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');d.setAttribute('aria-label',s.cmdTitle);
 d.innerHTML=`<div class="cmdk-box"><label class="sr" for="cmdq">${esc(s.cmdTitle)}</label><input id="cmdq" type="search" autocomplete="off" placeholder="${esc(s.cmdPh)}" role="combobox" aria-expanded="true" aria-controls="cmdl"><ul id="cmdl" role="listbox"></ul><p class="cmdk-hint">${esc(s.cmdHint)}</p></div>`;
 document.body.appendChild(d);const prev=document.activeElement;const q=$('#cmdq',d),ul=$('#cmdl',d);let items=[],sel=0;
 const close=()=>{d.remove();document.removeEventListener('keydown',key,true);prev&&prev.focus&&prev.focus()};
 function render(){ul.innerHTML=items.length?items.map((it,i)=>it.h?`<li class="cmdk-g" role="presentation">${esc(it.h)}</li>`:`<li role="option" id="co${i}" aria-selected="${i===sel}" data-i="${i}"><a href="${it.href}" tabindex="-1">${it.icon||''}<span><b>${mk(it.l,it.mv)}</b>${it.d?`<small>${mk(it.d,it.mv)}</small>`:''}</span></a></li>`).join(''):`<li class="cmdk-empty">${esc(s.cmdEmpty)}</li>`;
  q.setAttribute('aria-activedescendant',items[sel]&&!items[sel].h?'co'+sel:'');const a=ul.querySelector('[aria-selected=true]');a&&a.scrollIntoView({block:'nearest'})}
 let stok=0;
 async function search(){const v0=fold(q.value.trim()),{n:sn,v:vs}=seqQ(v0),v=sn==null?v0:vs;const pages=sn!=null&&!v?[]:s.pages.filter(([h,l])=>!v||fold(l).includes(v)).map(([h,l])=>({l,href:'#/'+h}));
  let res=[];if(!v){const R=recentQ();if(R.length)res.push({h:L==='pt'?'Buscas recentes':'Recent searches'},...R.map(r=>({l:r.q,d:r.l,href:r.h})),{l:L==='pt'?'Limpar buscas recentes':'Clear recent searches',href:'#clearq'})}
  if(pages.length)res.push({h:s.cmdGo},...pages.slice(0,v?6:11));
  if(v.length>=2){const T=s.tasks.filter(([h,l,dd,kw])=>fold(l+' '+kw).includes(v)).map(([h,l,dd])=>({l,d:dd,href:'#/'+h}));if(T.length)res.push({h:s.cmdHow},...T.slice(0,4))}
  const tok=++stok;items=res.slice();sel=items.findIndex(i=>!i.h);if(items.every(i=>i.h))items=[];render();
  if(v.length>=2||sn!=null){const I=await index();if(tok!==stok)return;const P=[],Q=[],A=[],RA=[],RG=[];for(const it of I){if(it.t==='g'){if(sn==null&&v&&RG.length<6&&fold(L==='pt'?it.pt:it.en).includes(v))RG.push({l:L==='pt'?it.pt:it.en,href:`#/compendio/regras/${it.i}/${L==='pt'?it.spt:it.sen}`});continue}if(it.t==='r'){if(sn==null&&v&&RA.length<6&&(fold(it.pt).includes(v)||fold(it.en).includes(v)))RA.push({l:L==='pt'?it.pt:it.en,href:it.href});continue}if(sn!=null&&(it.t==='p'||it.n!==sn))continue;const name=L==='pt'?it.pt:it.en;const hit=!v||fold(name).includes(v)||fold(L==='pt'?it.en:it.pt).includes(v);
    if(it.t==='p'&&hit)P.push({l:name,href:it.href,icon:sym(it.pk,'cmdk-sym')});
    else if(it.t==='s'&&hit)Q.push({l:name,href:it.href,icon:sym(it.pk,'cmdk-sym')});
    else if(it.t==='a'&&v&&hit&&A.length<12)A.push({l:name,d:L==='pt'?it.dpt:it.den,href:it.href,icon:sym(it.pk,'cmdk-sym'),hit});
   }
   if(v.length>=3&&A.length<8){const show=()=>{const r2=res.slice();if(P.length)r2.push({h:s.cmdPaths},...P.slice(0,5));if(Q.length)r2.push({h:s.cmdSeqs},...Q.slice(0,sn!=null&&!v?22:6));if(A.length)r2.push({h:s.cmdAbl},...A.slice(0,8));r2.push({h:L==='pt'?'Buscando no texto das habilidades…':'Searching ability text…'});r2.forEach(i=>{if(!i.h)i.mv=v});items=r2;sel=items.findIndex(i=>!i.h);render()};
    if(!TXT)show();let X;try{X=await texts()}catch(e){X=null}if(tok!==stok)return;
    if(X){let k=0;for(const it of I){if(it.t!=='a')continue;const tx=X[k++];if(A.length>=12)break;if(sn!=null&&it.n!==sn)continue;if(A.some(a=>a.href===it.href))continue;if(tx&&fold(L==='pt'?tx[0]:tx[1]).includes(v))A.push({l:L==='pt'?it.pt:it.en,d:L==='pt'?it.dpt:it.den,href:it.href,icon:sym(it.pk,'cmdk-sym'),hit:false})}}}
   A.sort((a,b)=>(b.hit?1:0)-(a.hit?1:0));
   if(P.length)res.push({h:s.cmdPaths},...P.slice(0,5));if(Q.length)res.push({h:s.cmdSeqs},...Q.slice(0,sn!=null&&!v?22:6));if(A.length)res.push({h:s.cmdAbl},...A.slice(0,8));
   if(RG.length)res.push({h:L==='pt'?'Livro de Regras':'Rulebook'},...RG);
   if(RA.length)res.push({h:L==='pt'?'Artefatos':'Artifacts'},...RA);
   // item 23: as fichas da própria pessoa também entram na busca
   if(v&&sn==null){try{if(!SH)SH=await (await import('./store.js')).listSheets();if(tok!==stok)return;const F=SH.filter(x=>!x.trashed&&fold(x.name||'').includes(v)).slice(0,5).map(x=>({l:x.name,href:'#/ficha/'+encodeURIComponent(x.id)}));if(F.length)res.push({h:L==='pt'?'Suas fichas':'Your sheets'},...F)}catch(e){}}}
  res.forEach(i=>{if(!i.h&&v.length>=2)i.mv=v});items=res;sel=items.findIndex(i=>!i.h);if(items.every(i=>i.h))items=[];render()}
 function go(i){const it=items[i];if(!it||it.h)return;if(it.href==='#clearq'){try{localStorage.removeItem('bm-cmdq')}catch(e){}search();q.focus();return}const qv=q.value.trim();if(qv.length>=2)saveQ({q:qv,l:it.l,h:it.href});close();location.hash=it.href.slice(1)}
 function key(e){if(e.key==='Escape'){e.preventDefault();close()}
  else if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();if(!items.length)return;let i=sel;do{i=(i+(e.key==='ArrowDown'?1:-1)+items.length)%items.length}while(items[i].h);sel=i;render()}
  else if(e.key==='Enter'&&document.activeElement===q){e.preventDefault();go(sel)}
  else if(e.key==='Tab'){e.preventDefault();q.focus()}}
 document.addEventListener('keydown',key,true);
 d.addEventListener('click',e=>{if(e.target===d){close();return}const li=e.target.closest('[data-i]');if(li){e.preventDefault();go(+li.dataset.i)}});
 q.addEventListener('input',search);search();q.focus()}
export function bindCmdk(){addEventListener('keydown',e=>{// G abre o glossário de qualquer página (item 858), fora de campos de texto e sem teclas modificadoras
 if(!e.ctrlKey&&!e.metaKey&&!e.altKey&&!e.shiftKey&&e.key.toLowerCase()==='g'){const tg=e.target;if(!(tg&&(/^(INPUT|TEXTAREA|SELECT)$/.test(tg.tagName)||tg.isContentEditable))&&!document.querySelector('dialog[open]')){e.preventDefault();location.hash='#/glossario';return}}
 if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();cmdk()}
 else if(e.key==='/'&&!/input|textarea|select/i.test((document.activeElement||{}).tagName||'')&&!document.activeElement.isContentEditable){e.preventDefault();cmdk()}})}

// ---------- primeira visita ----------
const TOURK='bm-tour-done';
export function tour(force){let done=false;try{done=!!localStorage.getItem(TOURK)}catch(e){}if(done&&!force)return;if($('#tour'))return;
 const s=x();let i=0;const d=document.createElement('div');d.id='tour';d.className='tour';d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');d.setAttribute('aria-labelledby','tourh');
 document.body.appendChild(d);const prev=document.activeElement;
 const fin=()=>{try{localStorage.setItem(TOURK,'1')}catch(e){}d.remove();document.removeEventListener('keydown',key,true);prev&&prev.focus&&prev.focus()};
 const key=e=>{if(e.key==='Escape'){e.preventDefault();fin()}};document.addEventListener('keydown',key,true);
 addEventListener('hashchange',()=>{if(d.isConnected){d.remove();document.removeEventListener('keydown',key,true)}},{once:true});
 function draw(){const last=i===s.tourT.length-1;
  d.innerHTML=`<div class="tour-box"><div class="tour-dots" aria-hidden="true">${s.tourT.map((_,k)=>`<span class="${k===i?'on':''}"></span>`).join('')}</div><h2 id="tourh">${esc(s.tourT[i])}</h2><p>${esc(s.tourP[i])}</p>
  <div class="row"><button class="btn" type="button" id="tn">${esc(last?s.tourDone:s.tourNext)}</button>${last?'':`<button class="btn ghost" type="button" id="ts">${esc(s.tourSkip)}</button>`}</div></div>`;
  $('#tn',d).addEventListener('click',()=>{if(last)fin();else{i++;draw()}});const sk=$('#ts',d);sk&&sk.addEventListener('click',fin);$('#tn',d).focus()}
 draw()}

// ---------- créditos ----------
export async function credits(el){const s=x();const {S}=await core();
 const paths=S.P.map(p=>p[0]).filter(p=>ARTKEY[p]);
 el.innerHTML=`<article class="prose wide"><h1>${esc(s.credT)}</h1><p class="sub">${esc(s.credS)}</p>
  <h2>${esc(s.credOff)}</h2><p>${esc(s.credOffD)}</p>
  <div class="credgrid">${paths.map(p=>`<figure>${pathArt(p,{sizes:'120px',desc:true})}<figcaption>${esc(pathName(p))}</figcaption></figure>`).join('')}</div>
  <p class="muted">${esc(s.credNo)}</p>
  <h2>${esc(s.credSym)}</h2><p>${esc(s.credSymD)}</p>
  <h2>${esc(s.credFont)}</h2><p>${esc(s.credFontD)}</p>
  <h2>${L==='pt'?'Bibliotecas':'Libraries'}</h2><p>${L==='pt'?'Firebase JS SDK (Google, licença Apache 2.0) para conta e nuvem; qrcode-generator (Kazuhiko Arase, licença MIT) para o QR das fichas impressas.':'Firebase JS SDK (Google, Apache 2.0 license) for accounts and cloud; qrcode-generator (Kazuhiko Arase, MIT license) for the QR on printed sheets.'}</p></article>`}

// Item 454: o Mestre anula uma rolagem com motivo; ela continua no registro, riscada, com o motivo à vista de todos.
export const VDS=()=>L==='pt'?{b:'Anular',w:'Motivo',ok:'Anular rolagem',x:'Desfazer anulação',n:'Anulada pelo Mestre'}:{b:'Void',w:'Reason',ok:'Void roll',x:'Undo void',n:'Voided by the GM'};
export const vdRow=(r,g)=>{const V=VDS();return r.vd?`<small class="vdn">⊘ ${esc(V.n)}: ${esc(r.vd)}${g?` <button type="button" class="link sm" data-vdx="${esc(r.id)}">${esc(V.x)}</button>`:''}</small>`:g?` <button type="button" class="link sm vdb" data-vd="${esc(r.id)}">${esc(V.b)}</button>`:''};
