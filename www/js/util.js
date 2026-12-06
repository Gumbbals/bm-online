// Utilitários, idioma e dados compartilhados
export const $=(s,r=document)=>r.querySelector(s);
export const $$=(s,r=document)=>[...r.querySelectorAll(s)];
export const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

export let L=(()=>{try{const s=localStorage.getItem('bm-lang');if(s==='pt'||s==='en')return s}catch(e){}return (navigator.language||'').toLowerCase().startsWith('pt')?'pt':'en'})();
const langSubs=new Set();
export function onLang(f){langSubs.add(f);return ()=>langSubs.delete(f)}
export function setLang(l){L=l;try{localStorage.setItem('bm-lang',l);localStorage.setItem('bm-sheet-lang',l)}catch(e){}document.documentElement.lang=l==='pt'?'pt-BR':'en';langSubs.forEach(f=>f(l));
 document.querySelectorAll('iframe.frame').forEach(f=>{try{f.contentWindow.postMessage({bmLang:l},'*')}catch(e){}})}
try{localStorage.setItem('bm-sheet-lang',L)}catch(e){}
document.documentElement.lang=L==='pt'?'pt-BR':'en';

// Textos da interface
export const STR={
pt:{nav:{home:'Início',sheets:'Fichas',create:'Criar',camps:'Campanhas',comp:'Compêndio'},
 signin:'Entrar',account:'Conta',
 foot:['Beyonders & Mysteries · RPG de Lord of the Mysteries','Lord of the Mysteries é obra de Cuttlefish That Loves Diving. Projeto de fãs, sem fins lucrativos.'],
 home:{eyebrow:'Beyonders & Mysteries',title:'Fichas, campanhas e o mistério acima da névoa',lead:'Crie seu Beyonder passo a passo, guarde as fichas na nuvem, reúna a mesa numa campanha e consulte os 22 Caminhos sem abrir um PDF.',
  cta1:'Criar personagem',cta2:'Minhas fichas',cta3:'Sou Mestre',guide:'Novo no sistema? Comece pelos guias.',intro:'Beyonders & Mysteries é um RPG de mesa ambientado em Lord of the Mysteries, o romance de Cuttlefish That Loves Diving: gente comum bebe poções, ganha poderes e luta para não perder o controle.',introL:'O que é um Beyonder?',
  f:[['Criação guiada','Mesa, Caminho, Sequência, arquétipo e pontos, com a conta feita pela própria ficha.','Começar','#/criar'],
     ['Fichas digitais','A ficha completa do livro: Integridade, Espiritualidade, poções, rituais, rolagens e diário.','Ver fichas','#/fichas'],
     ['Campanhas','O Narrador cria a campanha, os jogadores entram com um código e as rolagens chegam ao vivo.','Abrir campanhas','#/campanhas'],
     ['Compêndio','Habilidades dos 22 Caminhos, escada de atributos, arquétipos, rolador e gerador de artefatos.','Consultar','#/compendio/caminhos']]},
 auth:{title:'Entrar',sub:'Entre para guardar as fichas na nuvem, abrir em qualquer aparelho e jogar em campanha.',google:'Entrar com Google',or:'ou com e-mail',email:'E-mail',pass:'Senha',name:'Nome de exibição',in:'Entrar',up:'Criar conta',toUp:'Não tem conta? Criar uma',toIn:'Já tem conta? Entrar',forgot:'Esqueci a senha',sent:'Enviamos um link de redefinição para o seu e-mail.',
  local:'O login ainda não foi configurado neste site. As fichas ficam salvas só neste navegador.',
  errs:{'auth/invalid-credential':'E-mail ou senha incorretos.','auth/wrong-password':'E-mail ou senha incorretos.','auth/user-not-found':'Não há conta com esse e-mail.','auth/email-already-in-use':'Esse e-mail já tem conta. Entre com ele.','auth/weak-password':'A senha precisa de pelo menos 6 caracteres.','auth/invalid-email':'E-mail inválido.','auth/popup-closed-by-user':'A janela do Google foi fechada antes de terminar.','auth/unauthorized-domain':'Este domínio ainda não foi autorizado no Firebase (Authentication › Settings › Authorized domains).','auth/too-many-requests':'Muitas tentativas. Espere um pouco e tente de novo.',def:'Não foi possível entrar. Tente de novo.'}},
 acct:{title:'Sua conta',name:'Nome de exibição',save:'Salvar nome',out:'Sair',saved:'Nome salvo.'},
 sheets:{title:'Minhas fichas',sub:'Cada ficha abre a ficha completa do B&M. As mudanças são salvas sozinhas.',newW:'Nova ficha guiada',newB:'Ficha em branco',preB:'Personagem pronto',preLink:'Com pressa? Comece com um personagem pronto.',preT:'Personagens prontos',preSub:'Um Beyonder por Caminho, na Sequência 9, com conceito e arquétipo. Os pontos de criação vêm da distribuição sugerida do Caminho; mude o que quiser depois.',seq9:'Sequência 9',imp:'Importar código',empty:'Nenhuma ficha ainda. Comece pela criação guiada.',
  localNote:'Você não entrou: estas fichas ficam só neste navegador.',localSign:'Entrar para salvar na nuvem',
  move:n=>`Há ${n} ficha${n>1?'s':''} salva${n>1?'s':''} só neste navegador.`,moveBtn:'Enviar para minha conta',moved:n=>`${n} ficha${n>1?'s':''} enviada${n>1?'s':''} para a nuvem.`,
  open:'Abrir',dup:'Duplicar',del:'Excluir',delQ:'Excluir de vez?',mvQ:'Mover para a lixeira? Ela fica lá por 30 dias.',mvYes:'Sim, mover',trash:'Lixeira',trashNote:'Fichas excluídas ficam aqui por 30 dias e podem ser restauradas. Depois disso somem de vez.',restore:'Restaurar',purge:'Excluir de vez',purgeQ:'Excluir de vez? Não dá para desfazer.',daysLeft:n=>`${n} ${n===1?'dia restante':'dias restantes'}`,trashed:'Ficha movida para a lixeira. Dá para restaurar por 30 dias.',restored:'Ficha restaurada.',yes:'Sim, excluir',no:'Cancelar',unnamed:'Sem nome',noPotion:'Sem poção',camp:'Em campanha',
  impT:'Cole o código da ficha',impSub:'Na ficha: aba Imprimir › Código da ficha › Copiar. Cole aqui o texto inteiro. Fichas importadas entram como novas, sem substituir nenhuma.',impGo:'Importar',impErr:'Esse código não pôde ser lido.',upd:'Atualizada',localBadge:'Neste navegador'},
 sheet:{lastSync:'Última sincronização',back:'Fichas',saving:'Salvando…',queued:'Sem conexão: guardado neste aparelho, envia quando a rede voltar',synced:'Conexão de volta: alterações enviadas',conflict:'Esta ficha foi alterada em outra aba ou aparelho depois que você a abriu. Para não perder nada, escolha o que fazer:',keepBoth:'Guardar a minha como cópia e abrir a mais nova',overwrite:'Gravar a minha por cima',copySuffix:' (cópia)',keptCopy:'Sua versão foi salva como cópia.',conflictSt:'Conflito: nada foi apagado',saved:'Salvo',local:'Salvo neste navegador',err:'Erro ao salvar',ro:'Você está vendo a ficha de outro jogador. Nada do que mudar aqui é salvo.',camp:'Campanha',none:'Nenhuma',notFound:'Ficha não encontrada ou sem acesso.',full:'Tela cheia',loading:'Abrindo a ficha…',big:'A ficha passou do tamanho que a nuvem aceita. Remova o emblema ou imagens grandes.'},
 wiz:{title:'Criação guiada',sub:'Oito passos. A ficha faz as contas do Cap. 3 enquanto você escolhe; o que for criado aqui continua editável na ficha.',
  steps:['Mesa e conceito','Caminho','Sequência','Arquétipo','Atributos','Habilidades','Antecedentes','Revisão'],
  left:'Customização restante',freeShort:n=>`${n} ${n===1?'ponto gratuito':'pontos gratuitos'} sem distribuir`,freeLeft:(a,b,g)=>`Pontos gratuitos ainda sem distribuir: ${[a?`${a} de atributos (passo 5)`:'',b?`${b} de habilidades (passo 6)`:'',g?`${g} de antecedentes (passo 7)`:''].filter(Boolean).join(', ')}. Dá para criar assim; confira se foi de propósito.`,laterN:n=>`${n} pendência${n>1?'s':''} para depois`,fixAt:(n,x)=>`Resolver no passo ${n} · ${x}`,detNeed:(q,n)=>`A Sequência ${q} exige Determinação máxima ${n} ou mais${q>=5?', a não ser que o personagem conheça o Método de Atuação':''}.`,acting:'Conhece o Método de Atuação',seq:'Sequência',issues:n=>`${n} pendência${n>1?'s':''}`,ok:'Tudo certo',unspent:n=>`Ainda ${n===1?'resta 1 ponto':`restam ${n} pontos`} de customização sem gastar. Use nos passos 4 a 6 (atributos, habilidades, antecedentes e vantagens).`,next:'Próximo',prev:'Voltar',finish:'Criar ficha',reset:'Recomeçar',
  tier:'Patamar de poder',tierH:'Quem escolhe é o Narrador. Define os pontos de criação.',tierPts:(cu,bg,sp)=>`${cu} pontos de customização · ${bg} de antecedentes · ${sp} Ponto${sp===1?'':'s'} de Sequência`,
  name:'Nome do personagem',player:'Jogador',who:'Quem é',want:'O que quer',stops:'O que o impede',
  pathH:'Escolha o Caminho',pathSub:'O perfil define Espiritualidade e Integridade; o atributo primário e o secundário sobem com as poções.',prof:'Perfil',pri:'Primário',sec:'Secundário',sig:'Habilidades de assinatura',
  seqH:'Até onde o personagem já subiu',seqSub:'Cada Ponto de Sequência extra custa 10 pontos de customização.',mund:'O patamar Mundano não tem poção. Siga para o arquétipo.',extra:'Pontos de Sequência extras',ab:'Habilidades desta Sequência',integ:'Integridade',spi:'Espiritualidade',
  archH:'Arquétipo e Determinação',arch1:'Arquétipo',arch2:'Segundo arquétipo (opcional: cada gatilho passa a dar metade)',trig:'Gatilho',det:'Determinação máxima',detH:'1 ponto de customização para cada ponto acima de 1. Sequências 7 a 2 exigem Determinação igual ou maior que os pontos de Sequência.',
  attrH:'Distribua os atributos',attrSub:'7 / 5 / 3 pontos pelos grupos, em qualquer ordem. O teto de cada atributo segue a Tabela 3.22.',
  abilH:'Distribua as habilidades',abilSub:'13 / 8 / 5 pontos pelos grupos. Misticismo, Ocultismo e Cosmologia têm limite próprio.',
  bgH:'Antecedentes, vantagens e defeitos',bgSub:'Use os pontos de antecedentes do patamar e o que sobrou da customização.',
  revH:'Revisão',revSub:'Confira o resumo. Pendências não impedem criar a ficha, mas aparecem nela até serem resolvidas.',where:l=>l?'A ficha será salva na sua conta.':'A ficha será salva neste navegador. Entre para salvá-la na nuvem.',
  frameLoad:'Preparando a ficha…',none:'—'},
 camps:{title:'Campanhas',sub:'O Narrador cria a campanha e passa o código. Cada jogador entra e liga a própria ficha; o Narrador acompanha as fichas e as rolagens ao vivo.',need:'Campanhas precisam de login.',needLocal:'O login ainda não foi configurado neste site, então as campanhas estão desligadas.',
  create:'Criar campanha',cname:'Nome da campanha',cdesc:'Descrição (opcional)',join:'Entrar com código',code:'Código de convite',joinGo:'Entrar',badCode:'Código não encontrado.',empty:'Você ainda não está em nenhuma campanha.',gm:'Narrador',player:'Jogador',
  notFound:'Campanha não encontrada, ou você não faz mais parte dela.'},
 camp:{code:'Código de convite',copy:'Copiar',copied:'Código copiado',members:'Jogadores',noMembers:'Ninguém entrou ainda. Passe o código.',sheets:'Fichas da mesa',noSheets:'Nenhum jogador ligou uma ficha ainda.',feed:'Rolagens e eventos',noFeed:'Nada rolado ainda.',notes:'Notas do Narrador (só você vê)',notesSaved:'Notas salvas',
  mine:'Sua ficha nesta campanha',pick:'Escolha uma ficha',noCloud:'Você não tem fichas na nuvem. Crie uma primeiro.',attached:'Ficha ligada à campanha.',leave:'Sair da campanha',leaveQ:'Sair mesmo? Suas fichas deixam de aparecer para o Narrador.',del:'Apagar campanha',delQ:'Apagar a campanha para todos? Não tem volta.',kick:'Remover',
  roll:'Rolagem rápida',pool:'Dados',dif:'Dificuldade',goal:'Meta',label:'Do que é a rolagem',go:'Rolar e enviar',gmBy:'Narrador',open:'Abrir ficha',stats:{free:'Integr.',spi:'Espir.',det:'Determ.',san:'Sanid.'},rung:'Perda de controle',cond:'Condição',you:'você'},
 comp:{title:'Compêndio',sub:'Dados dos livros de Beyonders & Mysteries. Em caso de dúvida, vale o livro.',tabs:{caminhos:'Caminhos',escada:'Escada',arquetipos:'Arquétipos',rolador:'Rolador',gerador:'Gerador de Artefato'},
  q:'Buscar habilidade ou termo nos 22 Caminhos…',all:'Todas',nw:'Novas',enh:'Aprimoramentos',tyN:'Nova habilidade',tyE:'Aprimoramento',esp:'Espiritualidade',int:'Integridade',prim:'Primário',sec:'Secundário',oth:'Demais atributos',teto:'teto',acl:'Tetos elevados por habilidades',perfil:'Perfil',hab:'Nesta Sequência',seq:'Sequência',
  results:n=>`${n} resultado${n===1?'':'s'}`,none:'Nada encontrado com esse termo.',note:'Tetos pela escada da Tabela 3.22 e pelo teto geral (Livro de Regras, Cap. 4). Quando uma habilidade da Sequência eleva o teto de um atributo, vale o maior valor.',
  escSub:'Teto do atributo primário, do secundário e dos demais, com Espiritualidade e Integridade, da Sequência 9 à 0.',lgO:'Demais',lgE:'Espiritualidade (÷2)',lgI:'Integridade (÷2)',
  archSub:'Os 26 arquétipos do Cap. 3. O gatilho devolve Determinação temporária quando o personagem age de acordo.',archT:['Arquétipo','O que é','Gatilho de Determinação'],
  rolSub:'Atributo + Habilidade em d10. Cada dado que alcança a dificuldade é um sucesso; cada 10 vale 2 (exceto em dificuldade 10); cada 1 tira 1.',pool:'Dados',dif:'Dificuldade',meta:'Meta de sucessos',espS:'Espiritualidade gasta (−1 de dificuldade cada, até −3)',det:'Determinação declarada (1 sucesso automático cada)',go:'Rolar',difFinal:'dificuldade final',net:'Sucessos',hist:'Rolagens desta sessão',empty:'Ajuste a parada e role.',
  grades:{perf:'Sucesso Perfeito',com:'Sucesso Comum',par:'Sucesso Parcial',fal:'Falha: o Narrador gradua entre Comum e Grave',zero:'Falha',cat:'Falha Catastrófica'},catNote:'Nenhum dado alcançou a dificuldade, saiu ao menos um 1 e não houve Determinação declarada.',
  gerSub:'Sorteia o Defeito, as cláusulas do Protocolo e o sinal de aviso pelas tabelas do Volume III. O Efeito Principal é seu.',grau:'Grau',amp:'Usar a tabela ampliada no 9–10',gen:'Sortear',copy:'Copiar',copied:'Copiado',defeito:'Defeito',protocolo:'Protocolo de Selagem',sinal:'Sinal de aviso',clN:n=>`${n} cláusula${n>1?'s':''}`,theme:'Tema do Caminho: o Narrador escolhe a categoria'},
 load:'Carregando…',loadErr:'Não foi possível carregar os dados.',copyFail:'Selecione e copie manualmente.'},
en:{nav:{home:'Home',sheets:'Sheets',create:'Create',camps:'Campaigns',comp:'Compendium'},
 signin:'Sign in',account:'Account',
 foot:['Beyonders & Mysteries · the Lord of the Mysteries TTRPG','Lord of the Mysteries is the work of Cuttlefish That Loves Diving. A non-profit fan project.'],
 home:{eyebrow:'Beyonders & Mysteries',title:'Sheets, campaigns and the mystery above the fog',lead:'Build your Beyonder step by step, keep sheets in the cloud, gather the table in a campaign and look up the 22 Pathways without opening a PDF.',
  cta1:'Create a character',cta2:'My sheets',cta3:'I am the GM',guide:'New to the system? Start with the guides.',intro:'Beyonders & Mysteries is a tabletop RPG set in Lord of the Mysteries, the novel by Cuttlefish That Loves Diving: ordinary people drink potions, gain powers and fight not to lose control.',introL:'What is a Beyonder?',
  f:[['Guided creation','Table, Pathway, Sequence, archetype and points, with the sheet doing the math.','Start','#/criar'],
     ['Digital sheets','The full sheet from the book: Integrity, Spirituality, potions, rituals, rolls and journal.','See sheets','#/fichas'],
     ['Campaigns','The Narrator creates the campaign, players join with a code and rolls arrive live.','Open campaigns','#/campanhas'],
     ['Compendium','Abilities of the 22 Pathways, attribute ladder, archetypes, dice roller and artifact generator.','Browse','#/compendio/caminhos']]},
 auth:{title:'Sign in',sub:'Sign in to keep sheets in the cloud, open them on any device and play in campaigns.',google:'Sign in with Google',or:'or with email',email:'Email',pass:'Password',name:'Display name',in:'Sign in',up:'Create account',toUp:'No account? Create one',toIn:'Have an account? Sign in',forgot:'Forgot password',sent:'We sent a reset link to your email.',
  local:'Sign-in is not configured on this site yet. Sheets are saved in this browser only.',
  errs:{'auth/invalid-credential':'Wrong email or password.','auth/wrong-password':'Wrong email or password.','auth/user-not-found':'No account with that email.','auth/email-already-in-use':'That email already has an account. Sign in with it.','auth/weak-password':'The password needs at least 6 characters.','auth/invalid-email':'Invalid email.','auth/popup-closed-by-user':'The Google window was closed before finishing.','auth/unauthorized-domain':'This domain is not authorized in Firebase yet (Authentication › Settings › Authorized domains).','auth/too-many-requests':'Too many attempts. Wait a little and try again.',def:'Could not sign in. Try again.'}},
 acct:{title:'Your account',name:'Display name',save:'Save name',out:'Sign out',saved:'Name saved.'},
 sheets:{title:'My sheets',sub:'Each sheet opens the full B&M sheet. Changes save on their own.',newW:'New guided sheet',newB:'Blank sheet',preB:'Ready-made character',preLink:'In a hurry? Start from a ready-made character.',preT:'Ready-made characters',preSub:'One Beyonder per Pathway, at Sequence 9, with a concept and an archetype. Creation points come from the Pathway’s suggested build; change anything afterwards.',seq9:'Sequence 9',imp:'Import code',empty:'No sheets yet. Start with guided creation.',
  localNote:'You are not signed in: these sheets live in this browser only.',localSign:'Sign in to save to the cloud',
  move:n=>`${n} sheet${n>1?'s are':' is'} saved in this browser only.`,moveBtn:'Send to my account',moved:n=>`${n} sheet${n>1?'s':''} sent to the cloud.`,
  open:'Open',dup:'Duplicate',del:'Delete',delQ:'Delete for good?',mvQ:'Move to the trash? It stays there for 30 days.',mvYes:'Yes, move',trash:'Trash',trashNote:'Deleted sheets stay here for 30 days and can be restored. After that they are gone for good.',restore:'Restore',purge:'Delete for good',purgeQ:'Delete for good? This cannot be undone.',daysLeft:n=>`${n} ${n===1?'day left':'days left'}`,trashed:'Sheet moved to the trash. You can restore it for 30 days.',restored:'Sheet restored.',yes:'Yes, delete',no:'Cancel',unnamed:'Unnamed',noPotion:'No potion',camp:'In a campaign',
  impT:'Paste the sheet code',impSub:'On the sheet: Print tab › Sheet code › Copy. Paste the whole text here. Imported sheets come in as new ones and never replace an existing sheet.',impGo:'Import',impErr:'That code could not be read.',upd:'Updated',localBadge:'This browser'},
 sheet:{lastSync:'Last sync',back:'Sheets',saving:'Saving…',queued:'Offline: kept on this device, will sync when you are back online',synced:'Back online: changes synced',conflict:'This sheet was changed in another tab or device after you opened it. Nothing is lost; choose what to do:',keepBoth:'Keep mine as a copy and open the newest',overwrite:'Save mine over it',copySuffix:' (copy)',keptCopy:'Your version was saved as a copy.',conflictSt:'Conflict: nothing was erased',saved:'Saved',local:'Saved in this browser',err:'Save failed',ro:'You are viewing another player’s sheet. Nothing you change here is saved.',camp:'Campaign',none:'None',notFound:'Sheet not found or no access.',full:'Full screen',loading:'Opening the sheet…',big:'The sheet is over the size the cloud accepts. Remove the emblem or large images.'},
 wiz:{title:'Guided creation',sub:'Eight steps. The sheet does the Ch. 3 math as you choose; everything made here stays editable on the sheet.',
  steps:['Table and concept','Pathway','Sequence','Archetype','Attributes','Abilities','Backgrounds','Review'],
  left:'Customization left',freeShort:n=>`${n} free ${n===1?'point':'points'} not placed`,freeLeft:(a,b,g)=>`Free points not placed yet: ${[a?`${a} in attributes (step 5)`:'',b?`${b} in abilities (step 6)`:'',g?`${g} in backgrounds (step 7)`:''].filter(Boolean).join(', ')}. You can create the sheet like this; just check it is on purpose.`,laterN:n=>`${n} issue${n>1?'s':''} for later`,fixAt:(n,x)=>`Fix in step ${n} · ${x}`,detNeed:(q,n)=>`Sequence ${q} needs maximum Determination ${n} or more${q>=5?', unless the character knows the Acting Method':''}.`,acting:'Knows the Acting Method',seq:'Sequence',issues:n=>`${n} issue${n>1?'s':''}`,ok:'All good',unspent:n=>`You still have ${n} customization point${n===1?'':'s'} unspent. Spend ${n===1?'it':'them'} in steps 4 to 6 (attributes, abilities, backgrounds and advantages).`,next:'Next',prev:'Back',finish:'Create sheet',reset:'Start over',
  tier:'Power tier',tierH:'The Narrator chooses. It sets the creation points.',tierPts:(cu,bg,sp)=>`${cu} customization points · ${bg} background points · ${sp} Sequence Point${sp===1?'':'s'}`,
  name:'Character name',player:'Player',who:'Who they are',want:'What they want',stops:'What stops them',
  pathH:'Choose the Pathway',pathSub:'The profile sets Spirituality and Integrity; the primary and secondary attributes rise with the potions.',prof:'Profile',pri:'Primary',sec:'Secondary',sig:'Signature abilities',
  seqH:'How far the character has climbed',seqSub:'Each extra Sequence Point costs 10 customization points.',mund:'The Mundane tier has no potion. Move on to the archetype.',extra:'Extra Sequence Points',ab:'Abilities at this Sequence',integ:'Integrity',spi:'Spirituality',
  archH:'Archetype and Determination',arch1:'Archetype',arch2:'Second archetype (optional: each trigger then gives half)',trig:'Trigger',det:'Maximum Determination',detH:'1 customization point per point above 1. Sequences 7 to 2 need Determination equal to or above the Sequence Points.',
  attrH:'Assign attributes',attrSub:'7 / 5 / 3 points across the groups, in any order. Each attribute ceiling follows Table 3.22.',
  abilH:'Assign abilities',abilSub:'13 / 8 / 5 points across the groups. Mysticism, Occult and Cosmology have their own limit.',
  bgH:'Backgrounds, advantages and flaws',bgSub:'Use the tier’s background points and whatever customization is left.',
  revH:'Review',revSub:'Check the summary. Issues do not stop you from creating the sheet, but they stay on it until fixed.',where:l=>l?'The sheet will be saved to your account.':'The sheet will be saved in this browser. Sign in to save it to the cloud.',
  frameLoad:'Preparing the sheet…',none:'—'},
 camps:{title:'Campaigns',sub:'The Narrator creates the campaign and shares the code. Each player joins and links their sheet; the Narrator follows the sheets and rolls live.',need:'Campaigns need sign-in.',needLocal:'Sign-in is not configured on this site yet, so campaigns are off.',
  create:'Create campaign',cname:'Campaign name',cdesc:'Description (optional)',join:'Join with a code',code:'Invite code',joinGo:'Join',badCode:'Code not found.',empty:'You are not in any campaign yet.',gm:'GM',player:'Player',
  notFound:'Campaign not found, or you are no longer part of it.'},
 camp:{code:'Invite code',copy:'Copy',copied:'Code copied',members:'Players',noMembers:'No one has joined yet. Share the code.',sheets:'Table sheets',noSheets:'No player has linked a sheet yet.',feed:'Rolls and events',noFeed:'Nothing rolled yet.',notes:'Narrator notes (only you see them)',notesSaved:'Notes saved',
  mine:'Your sheet in this campaign',pick:'Pick a sheet',noCloud:'You have no cloud sheets. Create one first.',attached:'Sheet linked to the campaign.',leave:'Leave campaign',leaveQ:'Leave for real? Your sheets stop showing for the Narrator.',del:'Delete campaign',delQ:'Delete the campaign for everyone? There is no undo.',kick:'Remove',
  roll:'Quick roll',pool:'Dice',dif:'Difficulty',goal:'Target',label:'What the roll is for',go:'Roll and send',gmBy:'Narrator',open:'Open sheet',stats:{free:'Integr.',spi:'Spirit.',det:'Determ.',san:'Sanity'},rung:'Loss of control',cond:'Condition',you:'you'},
 comp:{title:'Compendium',sub:'Data from the Beyonders & Mysteries books. When in doubt, the book wins.',tabs:{caminhos:'Pathways',escada:'Ladder',arquetipos:'Archetypes',rolador:'Dice Roller',gerador:'Artifact Generator'},
  q:'Search an ability or term across the 22 Pathways…',all:'All',nw:'New',enh:'Enhancements',tyN:'New ability',tyE:'Enhancement',esp:'Spirituality',int:'Integrity',prim:'Primary',sec:'Secondary',oth:'Other attributes',teto:'ceiling',acl:'Ceilings raised by abilities',perfil:'Profile',hab:'At this Sequence',seq:'Sequence',
  results:n=>`${n} result${n===1?'':'s'}`,none:'Nothing found for that term.',note:'Ceilings follow the Table 3.22 ladder and the general ceiling (Rulebook, Ch. 4). When a Sequence ability raises an attribute ceiling, the higher value applies.',
  escSub:'Ceiling of the primary, the secondary and the other attributes, with Spirituality and Integrity, from Sequence 9 to 0.',lgO:'Others',lgE:'Spirituality (÷2)',lgI:'Integrity (÷2)',
  archSub:'The 26 archetypes of Ch. 3. The trigger restores temporary Determination when the character acts in line with it.',archT:['Archetype','What it is','Determination trigger'],
  rolSub:'Attribute + Ability in d10s. Each die that reaches the difficulty is a success; each 10 counts as 2 (except at difficulty 10); each 1 removes 1.',pool:'Dice',dif:'Difficulty',meta:'Success target',espS:'Spirituality spent (−1 difficulty each, up to −3)',det:'Determination declared (1 automatic success each)',go:'Roll',difFinal:'final difficulty',net:'Successes',hist:'Rolls this session',empty:'Set the pool and roll.',
  grades:{perf:'Perfect Success',com:'Common Success',par:'Partial Success',fal:'Failure: the Narrator grades it Common or Serious',zero:'Failure',cat:'Catastrophic Failure'},catNote:'No die reached the difficulty, at least one 1 came up, and no Determination was declared.',
  gerSub:'Rolls the Flaw, the Protocol clauses and the warning sign from the Volume III tables. The Main Effect is yours.',grau:'Grade',amp:'Use the expanded table on 9–10',gen:'Roll',copy:'Copy',copied:'Copied',defeito:'Flaw',protocolo:'Sealing Protocol',sinal:'Warning sign',clN:n=>`${n} clause${n>1?'s':''}`,theme:'Pathway Theme: the Narrator picks the category'},
 load:'Loading…',loadErr:'Could not load the data.',copyFail:'Select and copy by hand.'}
};
export const t=()=>STR[L];

// Dados do jogo
let _sheet=null,_pt=null,_sym=null,_cam=null,_ger=null;
const j=u=>fetch(u).then(r=>{if(!r.ok)throw new Error(u);return r.json()});
export async function core(){if(!_sheet)[_sheet,_pt,_sym]=await Promise.all([j('data/sheet.json'),j('data/pt.json'),j('data/sym.json')]);return {S:_sheet,PT:_pt,SYM:_sym}}
// Caminhos: o arquivo completo (2,5 MB) só para busca, favoritas e comparações; índice leve e um arquivo por Caminho para o resto
let _camP=null,_idxP=null;const _one={};
const once=(get,set,u)=>get()||set(j(u).catch(e=>{set(null);throw e}));
export function caminhos(){return once(()=>_camP,v=>_camP=v,'data/caminhos.json')}
export function caminhosIdx(){return _camP||once(()=>_idxP,v=>_idxP=v,'data/cam/idx.json')}
export async function caminho(i){if(_camP)return (await _camP)[i];return once(()=>_one[i],v=>_one[i]=v,'data/cam/'+i+'.json')}
export async function gerador(){if(!_ger)_ger=await j('data/gerador.json');return _ger}
export const N=k=>L==='pt'&&_pt?(_pt.N[k]||k):k;
export const pathName=k=>L==='pt'&&_pt?(_pt.N[k+' Pathway']||k):k+' Pathway';
export function sym(name,cls=''){const s=_sym&&_sym[name];if(!s)return '';return `<svg class="${cls}" viewBox="${s[0]}" aria-hidden="true">${s[1]}</svg>`}

// Aviso curto; com act={label,fn} mostra um botão (ex.: Desfazer) e fica 7 s na tela.
let tt;export function toast(m,act){const e=document.getElementById('toast');e.textContent=m;
 if(act&&act.fn){const b=document.createElement('button');b.type='button';b.className='tact';b.textContent=act.label;b.onclick=()=>{e.classList.remove('on');clearTimeout(tt);act.fn()};e.append(' ',b)}
 e.classList.add('on');clearTimeout(tt);tt=setTimeout(()=>e.classList.remove('on'),act?7000:2600)}
export async function copy(text){try{await navigator.clipboard.writeText(text);return true}catch(e){return false}}
// Nome curto do aparelho (navegador e sistema), só para mostrar onde a ficha foi salva por último; nada que identifique a pessoa.
export function devName(){const u=navigator.userAgent||'';const b=/Edg\//.test(u)?'Edge':/OPR\/|Opera/.test(u)?'Opera':/Firefox\//.test(u)?'Firefox':/SamsungBrowser/.test(u)?'Samsung Internet':/Chrome\//.test(u)?'Chrome':/Safari\//.test(u)?'Safari':'';
 const o=/Android/.test(u)?'Android':/iPhone|iPad|iPod/.test(u)?'iOS':/Windows/.test(u)?'Windows':/Mac OS X|Macintosh/.test(u)?'macOS':/CrOS/.test(u)?'ChromeOS':/Linux/.test(u)?'Linux':'';
 return [b,o].filter(Boolean).join(', ').slice(0,40)}
export const fmtDate=ms=>{if(!ms)return '';try{return new Date(ms).toLocaleString(L==='pt'?'pt-BR':'en-GB',{day:'numeric',month:'long',hour:'2-digit',minute:'2-digit'})}catch(e){return ''}};

// Ficha incorporada (iframe com ponte postMessage)
export function mountSheet(box,{data,focus=null,wiz=false,tab='build',onState,onRoll,onReady}){
 try{localStorage.setItem('bm-sheet-lang',L)}catch(e){}
 box.innerHTML=`<div class="framewrap"><div class="frameload"><span class="spin"></span></div><iframe class="frame${wiz?' wiz':''}" title="Beyonder sheet" src="ficha.html?embed=1"></iframe></div>`;
 const f=box.querySelector('iframe');let alive=true,ready=false;const q=[];
 // Mensagens enviadas antes de a ficha carregar ficam na fila; o foco mais recente vai junto do carregamento.
 const post=m=>{try{f.contentWindow.postMessage(m,'*')}catch(e){}};
 const send=m=>{if(m&&m.bmFocus!==undefined){focus=m.bmFocus}if(!ready){if(m&&m.bmFocus===undefined)q.push(m);return}post(m)};
 const h=e=>{if(!alive||e.source!==f.contentWindow)return;const m=e.data;if(!m||!m.bmSheet)return;
  if(m.ready){ready=true;post({bmLang:L});post({bmLoad:data||{},focus,wiz,tab});q.splice(0).forEach(post)}
  if(m.loaded){box.querySelector('.frameload')?.remove();if(onReady)onReady(m.info)}
  if(m.state&&onState)onState(m.state,m.info);
  if(m.roll&&onRoll)onRoll(m.roll,m.char);
  if(m.h&&wiz){f.style.height=m.h+'px'}};
 addEventListener('message',h);
 return {frame:f,send,destroy(){alive=false;removeEventListener('message',h)}};
}
// Resumo de uma ficha (o que vai junto do documento para as listas)
export function metaOf(info,state){return {name:(state&&state.name)||info.char||'',path:info.path||(state&&state.path)||'Fool',seq:info.seq,seqName:info.name||'',tier:info.tier||'',ico:info.ico||'',
 sum:{free:info.free,integ:info.integ,cond:info.cond,spiCur:info.spiCur,spi:info.spi,detT:info.detT,det:info.det,san:info.san,rung:info.rung,warns:(info.warns||[]).length,left:info.left}}}

// ---------- textos novos (v2) ----------
Object.assign(STR.pt,{err:'Algo deu errado ao abrir esta página. Recarregue e tente de novo.',
 nf:{title:'Página não encontrada',sub:'O endereço não leva a lugar nenhum. Talvez a névoa tenha engolido o caminho.',back:'Voltar ao início'},
 social:{discord:'Discord',discordT:'Entrar no servidor do Discord',apoia:'Apoia.se',apoiaT:'Apoiar o projeto pelo Apoia.se',live:'LivePix',liveT:'Apoiar o projeto pelo LivePix (só Brasil)',opening:'Gerando convite…',members:(n,o)=>`${n===1?'1 membro':n+' membros'} · ${o} online`},
 home2:{stats:(a)=>[[a.paths,'Caminhos'],[a.seqs,'Sequências'],[a.abil,'habilidades'],[a.arch,'arquétipos']],
  feats:[['Ficha digital','Tudo do Beyonder num lugar só',['Integridade com Suprimir a Dor e À Beira, Espiritualidade, poções e digestão','Rolagens com um clique e diário da sessão','Inglês e português no mesmo botão'],'Abrir minhas fichas','#/fichas','sheet'],
   ['Criação guiada','Do conceito à poção em oito passos',['Patamar, Caminho, Sequência e arquétipo','Pontos do Cap. 3 e escada da Tabela 3.22 calculados pela própria ficha','Pendências apontadas antes de salvar'],'Criar personagem','#/criar','wizard'],
   ['Mesa do Narrador','Campanhas em segundos',['Convite por código de seis letras','Fichas dos jogadores e rolagens ao vivo','Notas privadas, ameaças e ordem de iniciativa'],'Abrir campanhas','#/campanhas','camp'],
   ['Compêndio','Os livros na palma da mão',['Busca em todas as habilidades dos 22 Caminhos','Escada de atributos, arquétipos e Escudo do Narrador','Rolador e gerador de Artefatos Selados'],'Consultar','#/compendio/caminhos','comp']],
  supK:'Apoie o projeto',supT:'Beyonders & Mysteries é feito por fãs, de graça',supP:'O sistema, os livros e este site são gratuitos. Se quiser ajudar a manter tudo no ar e acelerar os próximos volumes, escolha uma das formas abaixo.',supB:'Apoiar no LivePix',supA:'Apoiar no Apoia.se',supAN:'Recomendado para todo mundo: aceita cartão e funciona de qualquer país.',supLN:'Somente para brasileiros: pagamento via Pix.',
  dsK:'Comunidade',dsT:'Jogue com a gente no Discord',dsP:'Mesas, dúvidas de regras, erratas, novidades dos livros e canais em português e inglês.',dsB:'Entrar no servidor'},
 foot2:{about:'Sobre',privacy:'Privacidade',books:'Baixar os livros',legal:'Projeto de fãs, sem fins lucrativos e não oficial. Lord of the Mysteries é obra de Cuttlefish That Loves Diving, publicada pela China Literature. Todos os direitos sobre a obra pertencem aos seus detentores.'},
 about:{title:'Sobre o B&M Online',p:['Beyonders & Mysteries é um RPG de mesa ambientado no universo de Lord of the Mysteries: Beyonders, poções, Caminhos do Divino, Artefatos Selados e o horror que mora acima da névoa.','O B&M Online reúne as ferramentas de mesa do sistema: ficha digital, criação guiada, campanhas para o Narrador e um compêndio com os dados dos livros (Livro de Regras e Volumes I, II e III). Em caso de dúvida, vale o livro.','O site é gratuito e feito por fãs. As regras, as fichas e este site não têm relação oficial com o autor nem com a editora da obra.'],books:'Baixar os livros (Google Drive)'},
 privacy:{title:'Privacidade',items:[['O que guardamos','Ao entrar, guardamos seu nome de exibição e e-mail (pelo Firebase Authentication, do Google) e as fichas e campanhas que você cria (no Cloud Firestore, servidor em São Paulo). Sem login, as fichas ficam só no seu navegador, com uma cópia de segurança por dia dos últimos 7 dias, também só no seu navegador.'],['Quem vê','Suas fichas só são vistas por você e, quando você liga uma ficha a uma campanha, pelo Narrador dessa campanha. As rolagens de uma campanha são vistas pelos membros dela.'],['O que você pode tornar público','Nada fica público sozinho. Você pode gerar um link público de uma ficha, colocá-la na vitrine da Comunidade e ligar um perfil público (nome de exibição, título, nível, conquistas e fichas da vitrine). Seu e-mail nunca aparece. Desligar qualquer um deles apaga o que foi publicado. Quem curte uma ficha deixa registrado um identificador anônimo da conta.'],['O que não fazemos','Não usamos anúncios, rastreadores nem análise de tráfego, e não vendemos nem repassamos dados. O site não usa cookies de rastreio, por isso não mostra aviso de cookies: o navegador guarda só as suas fichas e preferências (idioma, ordem da lista, tamanho do texto). Relatórios de erro só saem do seu aparelho quando você os copia e cola.'],['Apagar seus dados','Você pode apagar qualquer ficha ou campanha a qualquer momento. Para apagar a conta inteira, peça no nosso Discord.']]},
 escudo:{tab:'Escudo do Narrador',sub:'Referência rápida das condições e escalas da ficha. Para a regra completa, vale o livro.',cond:'Integridade',condT:['Livres','Condição','Penalidade','Restrição'],phys:'Condições físicas',bands:'Sanidade',rungs:'Perda de Controle',exh:'Exaustão',lvl:'Nível'},
 threats:{title:'Ameaças e iniciativa',sub:'Só o Narrador vê.',add:'Adicionar ameaça',name:'Nome',ini:'Inic.',integ:'Integr.',dmg:'Dano',note:'Notas',sort:'Ordenar por iniciativa',empty:'Nenhuma ameaça na cena.',del:'Remover',saved:'Ameaças salvas',turn:'Próximo turno',round:'Rodada'}
});
Object.assign(STR.en,{err:'Something went wrong opening this page. Reload and try again.',
 nf:{title:'Page not found',sub:'This address leads nowhere. Perhaps the fog swallowed the path.',back:'Back to home'},
 social:{discord:'Discord',discordT:'Join the Discord server',apoia:'Apoia.se',apoiaT:'Support the project on Apoia.se',live:'LivePix',liveT:'Support the project on LivePix (Brazil only)',opening:'Creating invite…',members:(n,o)=>`${n===1?'1 member':n+' members'} · ${o} online`},
 home2:{stats:(a)=>[[a.paths,'Pathways'],[a.seqs,'Sequences'],[a.abil,'abilities'],[a.arch,'archetypes']],
  feats:[['Digital sheet','Everything about your Beyonder in one place',['Integrity with Suppress Pain and On the Brink, Spirituality, potions and digestion','One-click rolls and a session journal','English and Portuguese on one button'],'Open my sheets','#/fichas','sheet'],
   ['Guided creation','From concept to potion in eight steps',['Tier, Pathway, Sequence and archetype','Ch. 3 points and the Table 3.22 ladder worked out by the sheet itself','Issues flagged before you save'],'Create a character','#/criar','wizard'],
   ['Narrator’s table','Campaigns in seconds',['Six-letter invite codes','Players’ sheets and rolls, live','Private notes, threats and initiative order'],'Open campaigns','#/campanhas','camp'],
   ['Compendium','The books in your hand',['Search every ability of the 22 Pathways','Attribute ladder, archetypes and the Narrator’s Screen','Dice roller and Sealed Artifact generator'],'Browse','#/compendio/caminhos','comp']],
  supK:'Support the project',supT:'Beyonders & Mysteries is made by fans, for free',supP:'The system, the books and this site are free. If you want to help keep everything online and speed up the next volumes, pick one of the options below.',supB:'Support on LivePix',supA:'Support on Apoia.se',supAN:'Recommended for everyone: accepts cards and works from any country.',supLN:'Brazilians only: payment via Pix.',
  dsK:'Community',dsT:'Play with us on Discord',dsP:'Tables, rules questions, errata, book news and channels in English and Portuguese.',dsB:'Join the server'},
 foot2:{about:'About',privacy:'Privacy',books:'Download the books',legal:'Unofficial, non-profit fan project. Lord of the Mysteries is the work of Cuttlefish That Loves Diving, published by China Literature. All rights to the work belong to their owners.'},
 about:{title:'About B&M Online',p:['Beyonders & Mysteries is a tabletop RPG set in the world of Lord of the Mysteries: Beyonders, potions, Pathways of the Divine, Sealed Artifacts and the horror that lives above the fog.','B&M Online gathers the system’s table tools: a digital sheet, guided creation, campaigns for the Narrator and a compendium with data from the books (Rulebook and Volumes I, II and III). When in doubt, the book wins.','The site is free and made by fans. The rules, the sheets and this site have no official link to the author or the publisher of the work.'],books:'Download the books (Google Drive)'},
 privacy:{title:'Privacy',items:[['What we store','When you sign in, we store your display name and email (through Google’s Firebase Authentication) and the sheets and campaigns you create (in Cloud Firestore, server in São Paulo). Without signing in, sheets stay in your browser only, with one backup a day for the last 7 days, also only in your browser.'],['Who sees it','Your sheets are seen only by you and, when you link a sheet to a campaign, by that campaign’s Narrator. A campaign’s rolls are seen by its members.'],['What you can make public','Nothing becomes public on its own. You can create a public link for a sheet, put it in the Community showcase and turn on a public profile (display name, title, level, achievements and showcase sheets). Your email is never shown. Turning any of them off deletes what was published. Liking a sheet records an anonymous account identifier.'],['What we don’t do','No ads, no trackers, no traffic analytics, and we never sell or share data. The site uses no tracking cookies, which is why there is no cookie banner: your browser only keeps your sheets and preferences (language, list order, text size). Error reports only leave your device when you copy and paste them.'],['Deleting your data','You can delete any sheet or campaign at any time. To delete your whole account, ask on our Discord.']]},
 escudo:{tab:'Narrator’s Screen',sub:'Quick reference for the sheet’s conditions and scales. For the full rule, the book wins.',cond:'Integrity',condT:['Free','Condition','Penalty','Restriction'],phys:'Physical conditions',bands:'Sanity',rungs:'Loss of Control',exh:'Exhaustion',lvl:'Level'},
 threats:{title:'Threats and initiative',sub:'Only the Narrator sees this.',add:'Add threat',name:'Name',ini:'Init.',integ:'Integr.',dmg:'Damage',note:'Notes',sort:'Sort by initiative',empty:'No threats in the scene.',del:'Remove',saved:'Threats saved',turn:'Next turn',round:'Round'}
});
STR.pt.comp.tabs.escudo=STR.pt.escudo.tab;STR.en.comp.tabs.escudo=STR.en.escudo.tab;

// ---------- Discord e LivePix ----------
export const LINKS={apoia:'https://apoia.se/beyondersmysteriesrpg',live:'https://livepix.gg/beyondersmysteriesrp',books:'https://drive.google.com/drive/folders/1TSLhC0RXWtwCq3kW_er5FbFh6av1NDiZ',booksVer:'1.2',booksPT:'https://drive.google.com/drive/folders/14tvmvbdsSpePdxOSkJDu_wP4640NIhvR',booksEN:'https://drive.google.com/drive/folders/12HALw0CubtImksXOBylmzyX4vfVkLT8Q',discordCode:'bjMBe835Mh',guild:'1503154040387932331'};
// Perfis oficiais do B&M nas redes (contas criadas em 5/12/2026). Pinterest e Reddit ficam de fora até o endereço público ser confirmado.
export const SOCIAL=[['YouTube','https://www.youtube.com/@BeyondersMysteries'],['Instagram','https://www.instagram.com/beyondersmysteries/'],['TikTok','https://www.tiktok.com/@beyondersmysterie0'],['X','https://x.com/BeM_TTRPG'],['Bluesky','https://bsky.app/profile/beyondersmysteries.bsky.social'],['Threads','https://www.threads.com/@beyondersmysteries'],['Tumblr','https://beyondersmysteries.tumblr.com/']];
export const socialRow=(L,cls='')=>`<nav class="socrow ${cls}" aria-label="${L==='pt'?'Redes sociais do B&amp;M':'B&amp;M on social media'}"><span class="soch">${L==='pt'?'Siga o B&amp;M':'Follow B&amp;M'}</span>${SOCIAL.map(([n,u])=>`<a class="btn ghost sm" href="${u}" target="_blank" rel="noopener me" title="${L==='pt'?`Beyonders &amp; Mysteries no ${n}`:`Beyonders &amp; Mysteries on ${n}`}">${n}</a>`).join('')}</nav>`;
export const ICON={
 apoia:'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"><path d="M3 14.5h3.2l3.3 1.4h3.4a1.4 1.4 0 0 1 0 2.8H9.7"/><path d="M12.9 18.7l4.9-1.9a1.5 1.5 0 0 1 1.2 2.7L13 22H8.5L6.2 20.6H3"/><path d="M15 11.2s-3.6-2.2-3.6-4.6c0-1.2.9-2 1.9-2 .8 0 1.4.5 1.7 1 .3-.5.9-1 1.7-1 1 0 1.9.8 1.9 2 0 2.4-3.6 4.6-3.6 4.6z"/></svg>',
 discord:'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"><path d="M4 6.5C4 5.1 5.1 4 6.5 4h11C18.9 4 20 5.1 20 6.5v8c0 1.4-1.1 2.5-2.5 2.5H11l-4.5 3.5V17h0C5.1 17 4 15.9 4 14.5z"/><circle cx="9.2" cy="10.5" r="1.1" fill="currentColor" stroke="none"/><circle cx="14.8" cy="10.5" r="1.1" fill="currentColor" stroke="none"/></svg>',
 live:'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"><circle cx="12" cy="12" r="8.5"/><path d="M12 16.6s-4-2.5-4-5.1c0-1.3 1-2.2 2.1-2.2.9 0 1.5.5 1.9 1.1.4-.6 1-1.1 1.9-1.1 1.1 0 2.1.9 2.1 2.2 0 2.6-4 5.1-4 5.1z"/></svg>',
 book:'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M4 5c3-1 5-1 8 1 3-2 5-2 8-1v14c-3-1-5-1-8 1-3-2-5-2-8-1z M12 6v14"/></svg>'};
// Convites do Discord: cada clique pede ao gerador (Google Apps Script com o bot do servidor) um convite novo,
// de uso único e válido por 30 minutos. A página /discord/ faz o mesmo para quem chega por link direto.
const INV=()=>(window.BM_INVITE_API||'').trim();
export const DISCORD_PAGE=new URL('discord/',location.href.split('#')[0]).href;
const getJ=(u,ms)=>{const c=new AbortController();const tm=setTimeout(()=>c.abort(),ms);return fetch(u,{signal:c.signal,cache:'no-store'}).then(r=>r.ok?r.json():null).finally(()=>clearTimeout(tm))};
let _inv=null;
export async function discordInfo(){if(_inv)return _inv;const api=INV();if(!api)return null;_inv=getJ(api.replace(/\/+$/,'')+'/info',8000).then(j=>j&&j.ok?j:null).catch(()=>null);return _inv}
export async function discordInvite(){const api=INV();if(!api)return DISCORD_PAGE;
 try{const j=await getJ(api,12000);if(j&&j.ok&&/^https:\/\/discord\.gg\/[\w-]+$/.test(j.url))return j.url}catch(e){}
 return DISCORD_PAGE}
export function bindSocial(root){
 root.querySelectorAll('[data-discord]').forEach(a=>{if(a.dataset.bound)return;a.dataset.bound=1;a.addEventListener('click',async e=>{e.preventDefault();const lab=a.querySelector('.lbl');const old=lab?lab.textContent:'';if(lab)lab.textContent=t().social.opening;a.setAttribute('aria-busy','true');
  const w=window.open('','_blank');let url;try{url=await discordInvite()}catch(x){url=DISCORD_PAGE}
  if(w&&!w.closed){try{w.opener=null;w.location.href=url}catch(x){location.href=url}}else location.href=url;
  if(lab)lab.textContent=old;a.removeAttribute('aria-busy')})});
}

// Endereço oficial do site. Links para copiar e divulgar sempre usam este, mesmo abertos no endereço antigo.
export const SITE='https://beyonders-mysteries.web.app';
export const OLD_SITES=['https://bm-online-cbd97.web.app','https://bm-online-cbd97.firebaseapp.com'];
export const base=()=>(/\.web\.app$|\.firebaseapp\.com$/.test(location.hostname)?SITE+'/':location.origin+location.pathname);
