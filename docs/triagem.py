"""Gera docs/triagem-1000.csv: estado de cada uma das 1000 melhorias (fonte: doc "B&M Online — 1000 melhorias").
Estados: Feito (versão) · Já feito (onde) · Descartado (motivo) · A fazer (onda).
"Já feito" foi conferido no site e na ficha atuais (rotas, cards da ficha, testes); o que não pôde ser conferido fica "A fazer"."""
import json,csv,sys,os
H=os.path.dirname(os.path.abspath(__file__))
items=json.load(open(os.path.join(H,'melhorias-1000.json'),encoding='utf8'))
OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(H,'triagem-1000.csv')
def onda(n):
  for a,b,o in [(18,19,1),(234,234,1),(401,410,1),(420,420,1),(756,770,1),(861,880,1),(959,968,1),(979,994,1),(206,210,2),(261,290,2),(333,360,2),(421,470,2),(291,332,3),(371,380,3),(61,150,4),(231,250,4),(471,600,5),(381,400,6),(601,740,6),(741,860,7),(1,60,8),(881,958,8),(969,978,8),(995,1000,8),(151,205,4),(211,230,4),(251,260,4),(361,370,2),(411,419,1)]:
    if a<=n<=b:return o
  return 8
S={}
def put(st,ns,ev=''):
  for n in ns:S[n]=(st,ev)
R=lambda a,b:range(a,b+1)
# ---------- Feito no bm-v23 ----------
put('Feito (bm-v23)',[1,11,12],'Início: bloco "Continue de onde parou" (js/more.js, bm-recent, bm-wiz)')
put('Feito (bm-v23)',[18,19],'Rewrites do Hosting + redirecionamento no index.html; links com # seguem iguais')
put('Feito (bm-v23)',[24,26],'Busca bilíngue e buscas recentes com limpar (js/x.js, bm-cmdq)')
put('Feito (bm-v23)',[27],'404 com busca e atalhos (app.js notFound)')
put('Feito (bm-v23)',[33,507],'#/erratas (data/erratas.json)')
put('Feito (bm-v23)',[41,520,776,788],'#/glossario a partir do dicionário N da ficha')
put('Feito (bm-v23)',[45,986],'#/versao + link no rodapé')
put('Feito (bm-v23)',[59],'Botão Instalar o app a partir da 2ª visita')
put('Feito (bm-v23)',[8,792],'LivePix só na interface PT; Apoia.se nas duas')
put('Feito (bm-v23)',[433,434,435,437,459,460],'Rolador do compêndio: Repetir, histórico de 50 no aparelho, motivo, dados comuns; #/rolar')
put('Feito (bm-v23)',[509,198,516,628],'Escudo do Narrador com 8 tabelas do Livro de Regras (#/referencia)')
put('Feito (bm-v23)',[865,410,863],'i18n da ficha dividido: i18n-ui.json (242 KB) primeiro, textos longos depois; ficha PT abre em ~1,6 s (antes ~6 s)')
# ---------- Feito no bm-v24 ----------
put('Feito (bm-v24)',[40,42,849,852],'#/faq (data/faq.json), a partir das respostas do autor no Discord')
put('Feito (bm-v24)',[134,135,248,355,513,604],'Ficha: ritual revisado opcional (30, +1d por Âncora viva, metade na Catastrófica) e sandbox')
put('Feito (bm-v24)',[54,55],'Ficha: aba lembrada (bm-tab); ficha pronta abre em Jogo')
put('Feito (bm-v24)',[257,812],'Integridade na metade ou menos com cor e etiqueta em texto')
put('Feito (bm-v24)',[251,894,931],'Campos de número: inputmode numérico e roda do mouse desligada no campo focado')
put('Feito (bm-v24)',[436],'Dados da ficha e do rolador com crypto.getRandomValues')
put('Feito (bm-v24)',[216,223,748,418,419],'Minhas fichas: filtro, Exportar todas, Importar arquivo (sempre como novas, validado)')
put('Feito (bm-v24)',[57],'Aviso ao fechar com alteração na nuvem pendente')
put('Feito (bm-v24)',[417,853,850],'Tela de erro com rota, versão e Discord')
put('Feito (bm-v25)',[473,474,475,498],'Compêndio: poção (atuação, ingredientes) e ritual por Sequência, de data/fd.json, fechados por padrão; Relatar erro do Caminho')
put('Feito (bm-v25)',[476,477],'Compêndio: grupo do Caminho com vizinhos (links) e regra de Permutabilidade, citando o Cap. 6')
put('Feito (bm-v25)',[488],'Nome da Sequência no outro idioma em cada Sequência')
put('Feito (bm-v25)',[489],'Link próprio por habilidade (#/compendio/caminhos/<C>/<Seq>/<slug>) com botão de copiar')
put('Feito (bm-v25)',[566,567,569,570],'Busca: índice leve data/busca.json gerado no build, texto só sob demanda, termo destacado, filtro "seq N"')
put('Feito (bm-v25)',[413,414,415],'Cópia de segurança diária (IndexedDB, 7 dias, restaura como cópias) e aviso de espaço quase cheio')
put('Feito (bm-v25)',[256],'Nome do personagem no título da aba')
put('Feito (bm-v26)',[217],'Arquivar fichas sem apagar (store.archiveSheet), seção Arquivadas, exportar inclui')
put('Feito (bm-v26)',[230],'Ficha pública com data da última atualização')
put('Feito (bm-v26)',[207],'Atalhos 1 a 6 nas abas da ficha')
put('Feito (bm-v26)',[14],'Ícone da aba com o símbolo do Caminho da ficha aberta')
put('Feito (bm-v26)',[412,834],'Reportar erro com versão, navegador, tela, Caminho e últimos erros, sem dados pessoais')
put('Feito (bm-v26)',[438,817],'Tabelas de 1d10 com botão de rolar; th scope em todas as tabelas')
put('Feito (bm-v26)',[441,445,470],'Rolador: animação curta, setas na dificuldade, testes com dados fixos')
put('Feito (bm-v27)',[179,189,183],'Diário: busca, fixar entrada, exportar em Markdown')
put('Feito (bm-v27)',[746],'Conta: fichas na nuvem e no aparelho, baixar todas')
put('Feito (bm-v27)',[326,327],'Aviso a um degrau do Descontrole Absoluto; no 4, passa ao Narrador sem travar')
put('Feito (bm-v27)',[199],'Impressão sem quebrar blocos nem deixar título sozinho')
put('Feito (bm-v27)',[581,582,584,795,981],'build/t_data.py: ordem das Sequências, paridade PT/EN, termo proibido, contagem por Sequência')
put('Feito (bm-v28)',[591,593,596],'#/guia: poção, Perda de Controle, troca de caminho, com as tabelas do livro')
put('Feito (bm-v28)',[13,577],'Novo no sistema? Comece pelos guias; Continuar lendo o compêndio')
put('Feito (bm-v29)',[260,271,150],'Aba Jogo: nota da sessão (vai ao Diário no Interlúdio), contador de rodadas, número da sessão')
put('Feito (bm-v29)',[937],'Minhas fichas: ordenar por edição, nome ou Sequência')
put('Feito (bm-v29)',[169],'Busca no inventário com mais de 12 itens')
put('Feito (bm-v29)',[781],'Títulos do Diário nascem no idioma da ficha; conteúdo do jogador não é traduzido depois')
put('Feito (bm-v30)',[933,932],'Desfazer no aviso em vez de confirmação (arquivar, excluir); confirmação só no destrutivo')
put('Feito (bm-v30)',[575,816],'Compêndio: tamanho do texto e espaçamento de linha ajustáveis')
put('Feito (bm-v31)',[384,400],'Aviso do Mestre e link do canal no Discord no topo da campanha e da ficha vinculada')
put('Feito (bm-v32)',[297,137,172],'Usos e cargas: contadores por cena/dia com recarga na nova cena e no descanso')
put('Feito (bm-v33)',[800],'Tabelas com rolagem lateral focáveis pelo teclado (axe scrollable-region-focusable)')
put('Feito (bm-v33)',[609],'Próxima sessão marcada pelo Mestre, mostrada no fuso de cada jogador (campanha e ficha)')
put('Feito (bm-v34)',[730],'Copiar o registro da mesa em texto para o Discord')
put('Feito (bm-v35)',[3,854],'Três portas no início (Criar, Minhas fichas, Sou Mestre); guia Para o Mestre')
put('Feito (bm-v36)',[829],'Política diz que não há cookies de rastreio (por isso sem aviso), cita a cópia diária no navegador')
put('Feito (bm-v37)',[500],'Imprimir um Caminho inteiro em livreto (páginas públicas)')
put('Feito (bm-v38)',[85,92],'Criação: Caminhos por grupo e vizinhos com a regra de troca')
put('Feito (bm-v38)',[878],'Orçamento de peso por arquivo no teste de dados')
put('Feito (bm-v39)',[664],'Wiki da mesa com páginas ligadas por [[Título]] (lugares, pessoas, fatos)')
put('Feito (bm-v40)',[123,187],'Marcos: cada Sequência alcançada com Caminho, sessão e data, no Diário')
put('Feito (bm-v41)',[597],'Guia Sequências altas na mesa, com as tabelas do livro')
put('Feito (bm-v41)',[846],'Botão de ajuda contextual no Compêndio, Minhas fichas e campanha')
put('Feito (bm-v42)',[594,595],'Guias de ritual e de Características e Artefatos Selados, com as tabelas do livro')
put('Feito (bm-v43)',[262,457],'Rolagens rápidas fixas com ★ (até 8) no topo da aba Jogo')
put('Feito (bm-v44)',[774,775],'build/scan_pt.js lista frases da ficha sem tradução; 29 traduzidas')
put('Feito (bm-v45)',[140,646],'Diário: relação de cada pessoa e bloco de Organizações com cargo e relação')
put('Feito (bm-v46)',[165],'Itens guardados em outro lugar, fora da carga')
put('Feito (bm-v47)',[598,700],'Guias Mundo e facções, Montando ameaças e Segurança de mesa (com link externo)')
put('Feito (bm-v48)',[642],'Ameaça rápida a partir de Caminho e Sequência (nome, Integridade, Espiritualidade; sem paradas sugeridas)')
put('Feito (bm-v49)',[726],'Nota rápida do Mestre presa a cada personagem (só o Mestre vê)')
put('Feito (bm-v49)',[147],'Nota do Mestre presa a cada ficha da campanha, só o Mestre vê (painel da campanha)')
put('Feito (bm-v50)',[721],'Busca no painel do Mestre filtra fichas, ameaças (NPCs) e páginas da wiki (lugares), por título e texto')
put('Feito (bm-v50)',[724],'Modo compacto do painel: só nomes e Integridade, lembrado no aparelho')
put('Feito (bm-v50)',[2],'Linha "Sua próxima sessão" no início, no fuso do aparelho, sem carregar o Firebase')
put('Feito (bm-v50)',[612],'Arquivar e reabrir campanha; fichas, wiki e notas mantidas')
put('Feito (bm-v50)',[69],'Ficha nova abre na aba Jogo com dica de rolar')
put('Feito (bm-v51)',[631],'Cronômetro do modo sessão com lembrete de pausa opcional, desligado por padrão e sem som')
put('Feito (bm-v51)',[109],'Aviso de nome repetido no último passo da criação guiada')
put('Feito (bm-v51)',[499],'Modo leitura do compêndio: sem topo nem rodapé, texto em 70ch')
put('Feito (bm-v51)',[225],'Etiquetas livres nas fichas com filtro por etiqueta')
put('Feito (bm-v51)',[214],'Blocos da ficha recolhíveis, lembrados no aparelho')
put('Feito (bm-v51)',[992],'docs/nao-regredir.md com o teste de cada recurso; t_v59 no conjunto de testes')
put('Feito (bm-v51)',[959],'Varredura de segredos em www/ no t_data.py, roda em todo release e no CI')
put('Feito (bm-v51)',[20],'Trilha Compêndio › Caminhos › Caminho › Sequência')
put('Feito (bm-v51)',[805],'Grupo de Integridade com resumo acessível e caixas com o tipo de dano por extenso')
put('Feito (bm-v52)',[206],'Faixa fixa da ficha mostra nome, Integridade, Espiritualidade e Determinação ao rolar')
put('Feito (bm-v52)',[892],'No celular, a faixa fixa mostra só nome e números vitais quando o cabeçalho sai da tela')
put('Feito (bm-v52)',[365],'Destaque de meio segundo quando Integridade, Espiritualidade ou Determinação mudam')
put('Feito (bm-v52)',[129],'Registro de Atuações com data e aprovação do Mestre')
put('Feito (bm-v52)',[638],'Painel do Mestre mostra Digestão e quem está pronto para avançar')
put('Feito (bm-v52)',[709],'Resumo da última sessão mostrado a todos ao abrir a campanha')
put('Feito (bm-v52)',[691],'Linhas e Véus da campanha visíveis para todos os membros')
put('Feito (bm-v52)',[615],'Apagar campanha exige digitar o nome; jogadores mantêm as fichas')
put('Feito (bm-v52)',[623],'Notas do Mestre com marcador de hora')
put('Feito (bm-v52)',[44],'Mapa do site em HTML no rodapé para quem navega sem JavaScript')
put('Feito (bm-v53)',[702],'Presença por sessão no painel do Mestre')
put('Feito (bm-v53)',[325],'Pontos de Transgressão com a origem de cada um')
put('Feito (bm-v53)',[323],'Motivo de cada descida na Escada registrado com data')
put('Feito (bm-v53)',[200],'Impressão da ficha com letra mínima de 9 pt')
put('Feito (bm-v54)',[168],'Origem de cada item do inventário, encontrada pela busca')
put('Feito (bm-v54)',[164],'Livro-caixa com data e motivo de cada compra, venda e renda')
put('Feito (bm-v55)',[629],'Gerador de nomes de NPC para Loen e Intis')
put('Feito (bm-v55)',[76],'Sugestão de nome de Loen na criação guiada')
put('Feito (bm-v55)',[175],'Botão Equipar leva a arma ao ataque rápido')
put('Feito (bm-v55)',[953],'Treino de regras com explicação de cada resposta')
put('Feito (bm-v56)',[4],'Frase de apresentação na home com link para "O que é um Beyonder?"')
put('Feito (bm-v56)',[977],'Home cita "Lord of the Mysteries" e o RPG de mesa no texto visível')
put('Feito (bm-v56)',[7],'Pastas dos PDFs separadas por idioma em Sobre e nas Perguntas frequentes')
put('Feito (bm-v56)',[779],'Datas com o mês por extenso no idioma da tela')
put('Feito (bm-v56)',[503],'Tabelas longas com cabeçalho fixo ao rolar')
put('Feito (bm-v56)',[574],'Leitura em sépia escuro no compêndio')
put('Feito (bm-v56)',[824,825],'Página de acessibilidade com o que ainda falta e como relatar')
put('Feito (bm-v56)',[998],'Roteiro público com progresso por área, gerado da triagem')
put('Feito (bm-v56)',[630],'Clima e hora do dia em Backlund no Gerador')
put('Feito (bm-v56)',[583],'Verificação de links quebrados nas páginas estáticas em todo release')
put('Feito (bm-v34)',[531],'"selagem" em todo o site; t_data barra "selamento"')
put('Feito (bm-v57)',[361],'Botão "Números grandes" na ficha')
put('Feito (bm-v57)',[592],'Guia "Como avançar de Sequência" em cinco passos')
put('Feito (bm-v57)',[857],'"Desligar as dicas" no rodapé')
put('Feito (bm-v57)',[316],'Lembrete de Atuação no Interlúdio')
put('Feito (bm-v58)',[904],'Menu fecha ao tocar fora, com Esc e ao trocar de página')
put('Feito (bm-v58)',[859],'Botões só de ícone com dica ao passar o mouse')
put('Feito (bm-v58)',[185],'Contagem de palavras do Diário escondida')
put('Feito (bm-v59)',[75],'Campo de fé com as sete igrejas ortodoxas')
put('Feito (bm-v59)',[115],'Aviso de crédito ao usar arte de terceiros no retrato')
put('Feito (bm-v60)',[803],'Títulos em ordem (axe heading-order) e h1 na ficha')
put('Feito (bm-v60)',[72],'Origem do personagem com as nações do mundo de LotM')
put('Feito (bm-v60)',[71],'Exemplos de conceito tirados da obra')
put('Feito (bm-v61)',[51],'Linha "Desde sua última visita" no início')
put('Feito (bm-v61)',[366],'Transições e entrada de páginas em até 200 ms (efeitos disparados pela pessoa mantêm a duração)')
put('Feito (bm-v62)',[725],'Cor estável por jogador no registro, nos membros e no painel')
put('Feito (bm-v63)',[5],'Versão dos livros no rodapé, com link para as Erratas')
put('Feito (bm-v63)',[919],'Toda arte registrada no índice com crédito, conferida em todo release e no CI')
put('Feito (bm-v64)',[456],'Estatística simples da sessão, escondida por padrão')
put('Feito (bm-v64)',[898],'Vibração curta opcional ao rolar')
put('Feito (bm-v65)',[110],'Conta dos pontos de customização por categoria na Construção')
put('Feito (bm-v66)',[486],'Índice de Sequências fixo no computador')
put('Feito (bm-v67)',[299],'Botão de Visão Espiritual com indicador de ativa')
put('Feito (bm-v68)',[275,276,280,416,429,430,450,464,967],'Rolador da ficha: fórmula da parada, teste oposto e estendido; marcador de reação; aviso de armazenamento; Dependabot das Actions (t_v98.py).')
put('Feito (bm-v69)',[192,211,362,364,876],'Ficha: condições no cabeçalho, botões grandes, papel A4/Carta, cor da ficha; CLS < 0,1 guardado em teste (t_v99.py).')
put('Feito (bm-v70)',[291,296,380],'Ficha: habilidades em Novas e Aprimoramentos e visão curta do texto (t_v100.py).')
put('Feito (bm-v71)',[120,153,282,335,896],'Munição contada no Combate, com recarga e capacidade; atalhos de compartilhar e de campanha na ficha nova (t_v101.py). Botões −/+ e pontos de 48 px no modo “Botões grandes” (bm-v69, t_v99.py).')
put('Feito (bm-v72)',[427,787],'Dados Míticos com cor própria; nome oficial em inglês opcional na ficha e no compêndio em PT (t_v102.py).')
put('Feito (bm-v75)',[385,387,603,626,627,677,678],'Campanha: cena atual, regras da casa com selo, música por link externo e documento revelado na hora certa, na campanha e na ficha (t_v105.py).')
put('Feito (bm-v77)',[393,398,654,680,682],'Campanha: sessão nº para os jogadores, NPC oculto na ordem, pausa da mesa, “é a sua vez”, status pronto (t_v106.py).')
put('Feito (bm-v78)',[624,636,643,644,645,656,657,658,660,661,662,663],'Planejamento do Mestre: dez listas privadas com busca, estados, tags, aparições e soma de Transgressão (t_v107.py).')
put('Feito (bm-v79)',[619,620,722,728],'Rastreador do Mestre: dano em grupo, efeitos que expiram por rodada, atalhos e desfazer (t_v108.py).')
put('Feito (bm-v80)',[203,208,209,210,411],'Ficha: aba que falha não derruba as outras e dados corrompidos são limpos; desfazer/refazer; travar construção; salvo há N s; idioma da impressão (t_v109.py).')
put('Feito (bm-v81)',[814,815,858],'Alto contraste, fonte de leitura fácil (Atkinson Hyperlegible, OFL) e atalho G para o glossário (t_v110.py).')
put('Feito (bm-v82)',[177],'Diário com entradas automáticas no avanço de Sequência e na descida da Escada, no idioma da ficha (t_v111.py).')
put('Feito (bm-v83)',[374,375,777],'Prévia das próximas Sequências com nomes das habilidades novas e aprimoradas (t_v111.py).')
put('Feito (bm-v84)',[195,196],'Cartões de habilidade da Sequência atual em tamanho de baralho, com opção de imprimir só eles (t_v112.py).')
put('Feito (bm-v85)',[667,701],'Enquetes entre jogadores na campanha, com voto pela reação de cada um (t_v113.py).')
put('Feito (bm-v85)',[389,621],'Pedido de rolagem do Mestre para um ou todos, com parada sugerida; o jogador rola pela própria ficha (t_v114.py).')
put('Feito (bm-v86)',[284,285,286],'Modos de cena na aba Jogo (Combate, Exploração, Social) com rolagens prontas das paradas usuais dos livros; o Combate esconde Interlúdio e Avanço (t_v117.py).')
put('Feito (bm-v86)',[439],'Iniciativa Destreza + Iniciativa (cap. 8) como primeira rolagem do modo Combate (t_v117.py).')
put('Feito (bm-v86)',[761],'Data e aparelho (navegador e sistema) da última sincronização na barra da ficha na nuvem (t_v118.py).')
put('Feito (bm-v86)',[277,278],'Ações em combate do cap. 8 com teste e resultado de uma linha; proteção do alvo (Cobertura Parcial/Significativa na dificuldade, Camuflagem com d10 à parte) e Mirar +2 dados no rolador. Distância: cada arma tem alcance no cap. 7, sem modificador geral no livro (t_v119.py).')
put('Feito (bm-v86)',[339,466],'Dificuldade da rolagem de Sequência pela tabela do cap. 5 (já passada 4, própria 6, acima 8, duas ou mais acima 10), escolhida no rolador (t_v119.py).')
put('Feito (bm-v87)',[350],'Condições físicas do cap. 8 aplicadas onde a regra diz a parada: Caído −2d em ataques, Imobilizado −2d na Esquiva, Cego +3 na dificuldade de ataque e Esquiva; Paralisado bloqueia as rolagens com o motivo (t_v120.py).')
put('Feito (bm-v87)',[349],'Dano Agravado na Integridade lembra a cura do descanso (cap. 2) (t_v120.py).')
put('Feito (bm-v87)',[345],'Beber com a digestão incompleta exige marcar que o Mestre permitiu (t_v120.py).')
put('Feito (bm-v87)',[352],'Vantagens e Defeitos com dados por situação mostram +Nd/−Nd ao lado do atributo ou da habilidade, com a frase do texto (t_v121.py).')
put('Feito (bm-v88)',[66],'Criação guiada: o Próximo só fica barrado com erro de regra do próprio passo, que aparece na lista de pendências e num aviso (t_v122.py).')
put('Feito (bm-v88)',[67],'Passo de antecedentes avisa que Vantagens e Defeitos são opcionais e ficam em branco (t_v122.py).')
put('Feito (bm-v88)',[113],'Campo “Por que este Caminho?” no passo do Caminho, salvo como primeira entrada do Diário (t_v122.py).')
put('Feito (bm-v88)',[84],'Cartão de Habilidades mostra as paradas comuns já somadas enquanto se distribui (t_v122.py).')
put('Feito (bm-v89)',[241,242,243],'Teste que abre os 22 Caminhos da Sequência 9 à 0 e confere Integridade e Espiritualidade contra a tabela do Caminho e que os tetos de atributo não diminuem (t_v123.py).')
put('Feito (bm-v89)',[141],'Campo de nome honorífico da Sequência 3 em diante, com a regra de invocação (cap. 6) e o gatilho de Estabilidade (cap. 9) (t_v123.py).')
put('Feito (bm-v89)',[124],'O diálogo de beber mostra antes o que muda: Integridade, Espiritualidade e as habilidades da Sequência (t_v123.py).')
put('Feito (bm-v90)',[428],'Rolar de novo a mesma parada quando um poder permite, marcada como refeita no registro (t_v124.py).')
put('Feito (bm-v90)',[467],'Regra de casa “o 1 não anula sucesso”, avisada no resultado (t_v124.py).')
put('Feito (bm-v90)',[432],'Pedido de rolagem: o Mestre vê a última resposta de cada jogador lado a lado (t_v114.py).')
put('Feito (bm-v90)',[388],'O Mestre trava a aba Construção das fichas da campanha durante a sessão; a trava não fica salva na ficha (t_v125.py).')
put('Feito (bm-v90)',[269],'Iniciativa (Destreza + Iniciativa) rolada no modo Combate da ficha vai para o registro da campanha como as outras rolagens (t_v117.py, t_v114.py).')
put('Feito (bm-v91)',[382,383,391,392,625,634,635,637,344],'O Mestre manda a um jogador ou a todos: experiência, digestão por Atuação aprovada, item, pista, dano (Contundente, Fatal, Agravado) ou um degrau da Escada; o jogador aceita ou recusa na ficha e o aceito vai para o registro (t_v126.py).')
put('Feito (bm-v91)',[632,633],'Resumo da sessão montado pelo registro: momentos marcados pelo Mestre com 🔥, Sucessos Perfeitos, Falhas Catastróficas, entregas aceitas e enquetes, editável antes de salvar (t_v126.py).')
put('Feito (bm-v92)',[980],'Teste que abre as seis abas da ficha em 360 px e 1280 px, PT e EN, e confere que não há rolagem lateral nem erro de cálculo (t_v127.py).')
put('Feito (bm-v92)',[82],'Misticismo, Ocultismo e Cosmologia mostram o máximo atual e o motivo da trava (Livro de Regras, cap. 3) (t_v127.py).')
put('Feito (bm-v92)',[102],'“O que você bebeu”: ingredientes principais e suplementares da poção atual, no cartão de Avanço (t_v127.py).')
put('Feito (bm-v92)',[98],'Cada Vantagem e Defeito da lista mostra a descrição ao passar o mouse; os escolhidos já mostram o efeito na ficha (t_v127.py).')
put('Feito (bm-v92)',[987],'build/changelog_draft.py lista os commits desde a última versão do CHANGELOG para revisar antes de publicar.')
put('Feito (bm-v93)',[912,913],'Tema Papel (claro) com os mesmos papéis de cor do Noite e contraste conferido pelo axe nas rotas principais; botão Tema no rodapé com Noite, Papel e Sistema (segue o aparelho). O padrão continua Noite, a identidade do B&M (t_v128.py).')
put('Feito (bm-v93)',[791],'Página de Termos de uso em PT e EN, ao lado da Privacidade, com link no rodapé (t_v128.py).')
put('Feito (bm-v93)',[790],'E-mail de recuperação de senha no idioma do site (auth.languageCode pt-BR ou en, modelos padrão do Firebase).')
put('Feito (bm-v94)',[390,431,453,622],'Rolagem secreta: da ficha (marcar “Rolagem secreta”) e do rolador do Mestre, guardada em campaigns/{c}/secret, que só o autor e o Mestre leem (t_v129.py; regras em www/firestore.rules).')
put('Feito (bm-v94)',[692],'Cartão X anônimo: o jogador toca e o Mestre recebe o aviso sem nome nem uid; “Visto” tira o aviso (t_v129.py).')
put('Feito (bm-v94)',[703,704],'Jogadores mandam perguntas e ações de interlúdio ao Mestre; o Mestre responde, aprova ou recusa, e o jogador vê a resposta (t_v129.py).')
put('Feito (bm-v94)',[737],'Job “rules” no CI roda build/rules_test/test.mjs no emulador do Firestore a cada push e confere que www/firestore.rules é o arquivo testado; a publicação espera esse job.')
put('Feito (bm-v94)',[984],'Pull requests do próprio repositório ganham um canal de pré-visualização do Firebase Hosting (expira em 7 dias), com o link no PR.')
put('Feito (bm-v95)',[194],'Aba Imprimir: “Ficha em branco” com atributos, habilidades e antecedentes em bolinhas, caixas de Integridade e linhas para preencher no papel (t_v130.py).')
put('Feito (bm-v95)',[585,586],'build/qa_abilities.py: lista as habilidades sem custo, teste nem dificuldade e as dificuldades fora da régua 4/6/8/10 (com lista de exceções aprovadas); relatório em docs/qa-habilidades.md (t_v130.py).')
put('Feito (bm-v96)',[279],'Modo turno no Combate: Ação principal, Movimento e Reação (1 por rodada) do cap. 8, com Novo turno; a rodada nova libera tudo (t_v117.py).')
put('Feito (bm-v96)',[218],'Lápide: “O personagem morreu” guarda data e causa e mostra uma lembrança com a última entrada do Diário no alto de cada aba; dá para desfazer (t_v131.py).')
put('Feito (bm-v96)',[576],'Guias mostram o tempo de leitura estimado (t_v131.py).')
put('Feito (bm-v97)',[521,529,530,533,538,539],'Compêndio, aba Artefatos: os 246 Artefatos Selados e itens místicos do Volume III, com código de catálogo, filtro por Grau, obra (LotM/CoI), tipo e Caminho de origem, e busca por nome ou efeito (t_v132.py).')
put('Feito (bm-v97)',[522,540],'Cada ficha mostra o selo de confiabilidade do Volume III (cânone, trechos de [Adaptação], pontos com informação insuficiente), com a explicação de como ler no topo da aba (t_v132.py).')
put('Feito (bm-v97)',[523,524],'Defeito em destaque e Protocolo de Selagem em bloco próprio, além de Efeito Principal, regras de uso e ganchos (t_v132.py).')
put('Feito (bm-v97)',[525],'“Adicionar a uma ficha” leva o artefato ao inventário com Grau e Defeito (t_v132.py).')
put('Feito (bm-v97)',[536],'“Imprimir cartão” imprime só a ficha do artefato (t_v132.py).')
put('Feito (bm-v97)',[532],'O catálogo não mostra imagens; nenhuma arte entra sem crédito.')
put('Feito (bm-v98)',[94,554],'Compêndio, aba Não padrão: o Volume IV fica atrás de “Conteúdo avançado”, com aviso de temas e botão para esconder de novo (t_v133.py).')
put('Feito (bm-v98)',[541,542,545,546,549,550,551,552,553,555,512,547],'Volume IV inteiro no compêndio, PT e EN: os dez Caminhos com perfil e Sequências, a Dádiva passo a passo, perfis míticos, Quimera, convivência com os Caminhos padrão, organizações e cultos, guia do Narrador com linhas e véus, glossário, lacunas canônicas e fontes; [Adaptação] destacada; tabela de ganchos com 1d6 rolado no site (t_v133.py).')
put('Feito (bm-v99)',[23],'Busca global (Ctrl K) agrupada: páginas, tarefas, Caminhos, Sequências, habilidades (nome e texto), Artefatos do Volume III e as fichas da própria pessoa (t_v132.py).')
put('Feito (bm-v99)',[37,950],'Página Parceiros (Epoch, The Tarot Club) em PT e EN, com link no rodapé; os convites seguem no canal de parcerias do Discord (t_v133.py).')
put('Feito (bm-v100)',[95,548],'Vantagem Dádiva Não Padrão na ficha (Volume IV, Cap. 3): 2 pontos por Sequência contando da 9, Semelhança inicial e condição da Tabela 3.3 ao lado, trava de Determinação a partir da Sequência 7 e Caminho/Doador escolhidos; só aparece com Conteúdo avançado (t_v134.py).')
put('Feito (bm-v100)',[132,133,354],'Selo “Receptor de Dádiva” com a Semelhança atual e trilha 0–10 ao lado da Perda de Controle, com os efeitos dos degraus 3, 6, 8 e 10 da Tabela 3.2; chegar a 8 desce um degrau, 10 é Descontrole Absoluto, e a Falha Catastrófica no teste de Sequência soma 1 sozinha, tudo registrado com o capítulo (t_v134.py).')
put('Feito (bm-v100)',[543,544],'Compêndio, Volume IV Cap. 3: calculadora do ritual de Dádiva (teste, sucessos dobrados fora das três Divindades, sacrifício mínimo e falha) e trilha de Semelhança interativa, ambas lendo a própria tabela do livro (t_v134.py).')
put('Feito (bm-v100)',[174,197],'Artefato Selado adicionado do compêndio vai ao cartão de Artefatos da ficha com Grau, Sequência dos efeitos, Defeito e Protocolo; o Defeito fica destacado em vermelho; itens místicos entram no inventário sem ocupar espaço (t_v132.py).')
put('Feito (bm-v100)',[79,81,106],'Criação guiada: nos passos de Atributos e Habilidades, a lista dos que os poderes das Sequências 9 a 7 do Caminho citam, com contagem e os que nenhum poder usa, como dica; o passo da Sequência explica Espiritualidade e Integridade pelo perfil do Caminho (t_v135.py).')
put('Feito (bm-v101)',[302,303],'Rolador: dois efeitos de uma vez (Livro de Regras, Cap. 5): múltiplo mostra os dados mínimos de cada efeito e a dificuldade de cada um; conjuntivo usa a dificuldade do efeito mais poderoso, gasta 1 de Espiritualidade e conta as conjunções do turno até os Pontos de Sequência, bloqueando a seguinte (t_v136.py).')
put('Feito (bm-v101)',[328,329],'Cartão do olhar das Divindades Exteriores, separado da Perda de Controle (Livro de Regras, Cap. 6): rola 1d10 (secreto se a rolagem secreta estiver ligada); no 1 a ficha marca “olhado”, cada dia tira 1 de Determinação temporária (dano mental) até ser ocultado (t_v136.py).')
put('Feito (bm-v101)',[340],'Sequências Vantajosas no rolador (Livro de Regras, Cap. 8): escolhendo a Sequência do oponente, quem está mais avançado ganha sucessos automáticos iguais à diferença de Pontos de Sequência; suspenso sob penalidade, cancelado por vantagem conceitual direta (t_v136.py).')
put('Feito (bm-v101)',[266],'Descansos registram no histórico o que curaram por tipo de dano (Contundente, Fatal, Agravado) e a duração do descanso de um adulto (Livro de Regras, Cap. 2) (t_v136.py).')
put('Feito (bm-v102)',[307,342],'Forma de Criatura Mítica (Livro de Regras, Cap. 5): as duas Habilidades-assinatura de cada perfil ganham −1 de dificuldade nas Formas Incompletas e −2 da Completa em diante; com o Atributo em 10, os Dados Míticos explodem (Transbordo), só no primeiro Atributo do perfil na Sequência 3 e em todos da 2 em diante (t_v137.py).')
put('Feito (bm-v102)',[312,156],'Cartão “Fabricar um item místico” (Livro de Regras, Cap. 7): categoria com dificuldade, alvo e custo da tabela, Espiritualidade paga em parcelas de até metade da reserva por teste, Falha Catastrófica devolve dano Fatal; o item pronto vai ao inventário com usos e a Espiritualidade investida (t_v137.py).')
put('Feito (bm-v103)',[324],'Distúrbios do Livro de Regras (Cap. 9) na aba Jogo: escolhidos da lista, cada um com efeito e cura no idioma da ficha; no máximo três, o quarto vira 1 ponto permanente de perda de Determinação máxima; “Curado” tira da lista; notas livres continuam (t_v137.py).')
put('Feito (bm-v103)',[310],'Autoridades (Livro de Regras, Cap. 5): supressão de alvo do próprio Caminho de Sequência igual ou mais fraca (falha por definição, 1 de Espiritualidade, uma cena) e teste resistido de Pontos de Sequência contra outra Autoridade, com −2 pela vantagem conceitual direta (t_v137.py).')
put('Feito (bm-v104)',[43],'Perfil e Conta viram duas abas de uma página (as rotas antigas seguem valendo, com a aba certa marcada) (t_v138.py).')
put('Feito (bm-v104)',[31],'Compêndio, aba “Por livro”: Livro de Regras, Volumes I e II com os 22 Caminhos divididos como nos livros, Volume III (Artefatos) e Volume IV (Não padrão), cada item com link (t_v138.py).')
put('Feito (bm-v105)',[818,926,939],'Entrar e criar conta: o erro aparece embaixo do campo que o causou, com aria-invalid, aria-describedby e role=alert, e o foco vai para o campo; o e-mail digitado fica ao trocar entre entrar e criar conta (t_v138.py).')
put('Feito (bm-v105)',[938],'Âncoras internas (#id, não rotas) rolam até o alvo, suave só sem “reduzir movimento”, levam o foco e não mudam a rota (t_v138.py).')
put('Feito (bm-v106)',[607],'Campanha: “Copiar como modelo” (só o Mestre) cria uma campanha nova com descrição, wiki, Linhas e Véus, regras da casa, link do Discord, música e os documentos do Mestre (notas, ameaças, plano), sem jogadores, sessões nem rolagens (t_v138.py).')
put('Feito (bm-v107)',[618,641],'Rastreador do Mestre: “Do Volume IV…” põe na iniciativa as ameaças prontas da Tabela 17.1 com Integridade, Espiritualidade, parada principal e poderes; as dos Volumes I e II já entravam por “Do Caminho…” (t_v138.py).')
put('Feito (bm-v108)',[212],'Ficha: símbolo do Caminho como marca d’água leve no fundo, com caixa para desligar (guardada no aparelho), fora da impressão (t_v139.py).')
put('Feito (bm-v108)',[148],'Retrato da ficha com moldura dourada dupla e o símbolo do Caminho no canto (t_v139.py).')
put('Feito (bm-v108)',[138],'Campo próprio na aba Jogo para idade, aparência e marcas físicas que mudaram com a Semelhança, os distúrbios ou o Estigma Corporal (t_v139.py).')
put('Feito (bm-v109)',[696],'Ficha: a Dádiva Não Padrão lembra as Linhas e Véus do Volume IV (Cap. 18) quando toca em sexualidade e desejo (Patriarca, Primogênito do Caos), doença e corpo (Segunda Lei, Primogênito do Caos, Semelhança 6 ou mais) ou sacrifício humano (Sequência 4 ou acima) (t_v139.py).')
put('Feito (bm-v109)',[698],'Campanha: o Mestre marca “Esconder dos jogadores o degrau da Escada da Perda de Controle”; a ficha do jogador troca o degrau por um aviso e as mensagens dizem só que desceu um degrau secreto; o Mestre continua vendo tudo (t_v139.py).')
put('Feito (bm-v110)',[679],'Quando o Mestre mostra a ordem de iniciativa aos jogadores, a ficha ligada à campanha vai sozinha para o modo Combate, com aviso; ao esconder a ordem, volta ao modo de antes; escolher outro modo à mão desliga o automático (t_v139.py).')
put('Feito (bm-v110)',[672],'Campanha: ponto verde ao lado de quem está com a campanha aberta agora (sinal a cada 2 minutos, só com a aba visível, vale por 3 minutos), sem regra nova no Firestore: cada um grava só a própria chave (t_v139.py, rules_test).')
put('Feito (bm-v111)',[143,144],'Ficha, aba Construção: cartão “Ajuste manual” para Integridade e Espiritualidade máxima; o valor do livro só muda com um motivo, que fica registrado com a data e no histórico, e o cartão da aba Jogo ganha o selo amarelo “manual” para o Mestre ver o que fugiu da regra; “Voltar ao livro” desfaz (t_v140.py).')
put('Feito (bm-v112)',[534],'Compêndio, aba Livro de Regras: o livro inteiro capítulo por capítulo (gerado dos Google Docs EN e PT por build/rb_to_site.py), com as Leis do Divino e Características Beyonder e Singularidades em seções com link próprio; busca global (Ctrl K) acha as seções (t_v141.py).')
put('Feito (bm-v112)',[506],'Caixas “Na mesa · exemplo” do Livro de Regras ficam recolhidas, abrindo com um clique; as outras caixas (Erro comum, Nota do Narrador, Referência rápida) ficam à vista (t_v141.py).')
put('Feito (bm-v112)',[910],'Leitura do compêndio (Livro de Regras, Volume IV) limitada a 75 caracteres por linha, sem rolagem lateral em 360 px (t_v141.py).')
put('Feito (bm-v113)',[184,178],'Diário da ficha: formatação mínima (**negrito**, *itálico*, lista com “- ”) e @menções a Pessoas e itens do inventário numa prévia logo abaixo do texto, que segue guardado puro; clicar a menção leva à pessoa ou ao item (t_v140.py).')
put('Feito (bm-v114)',[298,336],'Aba Jogo: efeitos com duração em rodadas ao lado do contador de rodadas; cada rodada que passa desconta sozinha, e o efeito que acaba sai da lista com aviso e registro (t_v140.py).')
put('Feito (bm-v114)',[331],'Interruptor geral “Automação de regras” na aba Jogo, por ficha: cálculos e efeitos, só cálculos (modificadores nas rolagens) ou nenhuma; sem efeitos, a Semelhança não mexe na Escada e as conjunções não são bloqueadas, com aviso no registro (t_v140.py).')
put('Feito (bm-v115)',[353],'Selos de bônus e de Defeito ao lado de Atributos e Habilidades: clicar leva o +Nd ou o −Nd para “Dados de bônus” do rolador quando a situação do texto vale, com aviso para leitor de tela (t_v140.py).')
put('Feito (bm-v115)',[170],'Inventário com um ícone simples por tipo de item (arma, recipiente, místico, comum), traço único em SVG, sem imagens (t_v140.py).')
put('Feito (bm-v116)',[160,162],'Próxima poção: cada ingrediente vai ao inventário com um clique, marcado como principal ou suplementar; a lista cruza com o inventário, marca o que já está lá e diz quantos faltam ou que dá para preparar a poção (t_v140.py).')
put('Feito (bm-v117)',[30],'Celular (até 640 px): barra inferior fixa com 4 ícones e rótulo (Fichas, Criar, Campanhas, Compêndio), página atual marcada, alvos de 44 px ou mais, no lugar do menu de três traços; o início fica no logo (t_v142.py).')
put('Feito (bm-v118)',[893],'Ficha no toque: deslizar para os lados troca de aba, fora de campos, tabelas roláveis e dados (t_v142.py).')
put('Feito (bm-v118)',[902],'No toque, o campo em foco sobe para o meio da tela quando o teclado abre (site e ficha), e a barra inferior se esconde com o teclado aberto (t_v142.py).')
put('Feito (bm-v119)',[213],'Aba Jogo: “Ordem dos cartões” abre a lista dos cartões com setas para subir e descer; a ordem fica guardada em cada ficha e “Voltar ao padrão” desfaz (t_v142.py).')
put('Feito (bm-v120)',[146,145],'Ficha: uma versão automática é guardada antes de cada avanço de Sequência (as 5 últimas, sem imagens nem histórico); em “Versões”, cada uma mostra o que mudou desde então, campo a campo, e pode ser restaurada; a ficha de antes da restauração vira outra versão (t_v142.py).')
put('Feito (bm-v121)',[250,653],'Rastreador do Mestre: “Imprimir fichas de NPC” gera fichas simples (nome, Integridade em caixas para marcar, parada e poderes nas notas, iniciativa, espaço para notas) em meio A4, duas por folha; só os marcados, ou todos (t_v142.py).')
put('Feito (bm-v121)',[108],'NPC rápido para o Mestre: no rastreador, “Adicionar”, “Do Caminho…” (Sequência e Integridade do Caminho) e “Do Volume IV…” criam o NPC sem conceito nem Vantagens; a ficha simples sai em meio A4 (t_v138.py, t_v142.py).')
put('Feito (bm-v122)',[224],'Campanha: o Mestre valida cada ficha com um botão; o cartão mostra “Validada pelo Mestre em (data)” e avisa em amarelo se a ficha mudou depois; o jogador vê o selo na própria ficha (t_v142.py).')
put('Feito (bm-v123)',[611,944],'Página pública “Campanhas recrutando” (#/recrutamento, link no rodapé): o Mestre publica a campanha com idioma, horário, vagas e link do Discord, e tira quando quiser; filtro por idioma (t_v143.py, regras recruit/{c} com teste).')
put('Feito (bm-v123)',[716,717],'Recrutamento por vagas com os Caminhos que faltam no grupo e a Sequência máxima de entrada dos personagens novos (t_v143.py).')
put('Feito (bm-v123)',[835],'Cada campanha da vitrine pública tem “Relatar abuso”, que abre o relato de problemas do site (t_v143.py).')
put('Feito (bm-v124)',[526,527],'Compêndio, Gerador de Artefato: “Criar um Artefato Selado” com as regras do Volume III, Cap. 2: origem (fusão natural ou selagem), Grau pela Sequência da Característica, Limpeza da Selagem pela distância até o selador (Limpa, Padrão, Suja, Armadilha; Paragon uma faixa acima) mudando Defeitos e cláusulas e avisando quando o Defeito fica forte demais; nome, Efeito Principal e “Adicionar a uma ficha” (t_v141.py).')
put('Feito (bm-v125)',[535],'Compêndio, Artefatos: “Risco de usar um Artefato” com a Sequência de quem usa, o patamar dos efeitos e o Protocolo cumprido ou não: sem teste no próprio patamar; acima, teste de contaminação conforme o Grau, gatilho de Estabilidade e Transgressão; Protocolo quebrado em qualquer patamar (Volume III, Cap. 3) (t_v141.py).')
put('Feito (bm-v126)',[836,837,843,710],'Central de notificações no site (sino no topo, só com conta, sem e-mail): sessão marcada, aviso novo do Mestre, resumo da sessão e entregas do Mestre esperando aceite, uma notificação por evento; a primeira visita não enche de avisos antigos (t_v144.py).')
put('Feito (bm-v126)',[842,840],'Abrir a campanha marca as notificações dela como lidas; “Silenciar esta campanha” para de avisar, e as silenciadas ficam em Configurar com “Voltar a avisar” (t_v144.py).')
put('Feito (bm-v126)',[839,844,845],'Configurar, no próprio painel: aviso pelo navegador só se a pessoa marcar (pede permissão nessa hora), nunca entre as horas escolhidas (padrão 23h às 7h), e a lista de campanhas silenciadas (t_v144.py).')
put('Feito (bm-v127)',[83],'Botão Desfazer no passo de Atributos do criador guiado (a barra da ficha fica escondida lá); avisa quando não há o que desfazer e nunca volta para a ficha em branco do carregamento. build/t_v145.py.')
put('Feito (bm-v127)',[497],'Cada página de Caminho mostra “Última revisão desta página”, data gerada no build (build/split_caminhos.py, hash do conteúdo em docs/cam-rev.json): só muda quando o texto do Caminho muda.')
put('Feito (bm-v127)',[778],'Números de 4 dígitos ou mais com o separador do idioma (2.085 em PT, 2,085 em EN) via toLocaleString; a ficha não tem números desse tamanho. Coberto em build/t_v145.py.')
put('Feito (bm-v127)',[889],'Página temática “Sem conexão” (lampião na névoa) quando uma página não está guardada no aparelho e não há rede; leva às fichas e ao início e volta sozinha ao reconectar.')
put('Feito (bm-v127)',[890],'O service worker só guarda arquivos do próprio site e nunca /__/ (autenticação do Firebase); dados do Firestore são de outra origem e nunca entram no cache.')
put('Feito (bm-v128)',[454],'O Mestre anula uma rolagem do registro com motivo curto (até 140 caracteres): ela fica riscada, com “Anulada pelo Mestre: motivo” à vista de todos, e pode ser desfeita. Nova regra do Firestore (campo vd, só o Mestre) com testes no emulador; o texto copiado para o Discord marca a rolagem riscada. build/t_v146.py.')
put('Feito (bm-v128)',[732],'Registro de rolagens: o ao vivo traz as 60 últimas; “Carregar rolagens mais antigas” busca de 60 em 60 (where at < última + orderBy at), sem repetir nem pular, e o botão some no fim.')
put('Feito (bm-v128)',[738],'Nenhuma consulta do site precisa de índice composto: só igualdades ou intervalo e ordem no mesmo campo, servidas pelos índices automáticos. O teste build/t_v146.py falha se alguém criar uma consulta que exigiria índice novo.')
put('Feito (bm-v128)',[916],'Listas carregando mostram um esqueleto parado (três barras) no lugar do spinner, só com CSS, em todas as telas que usavam .empty com spinner; o texto “Carregando” continua para leitores de tela.')
put('Feito (bm-v129)',[447],'Rolador da ficha: o resultado vem primeiro, grande e centralizado; os dados, a fórmula e a dificuldade ficam em “Dados e detalhes”, recolhível, aberto por padrão (a escolha fica no aparelho). build/t_v147.py.')
put('Feito (bm-v129)',[449],'Rolagem de Sequência (uso de habilidade) mostra o símbolo do Caminho ao lado do resultado; rolagens comuns não.')
put('Feito (bm-v130)',[665],'Wiki da mesa: página “Só o Mestre vê por enquanto” fica em campaigns/{id}/gm/wiki (que só o Mestre lê pelas regras já existentes), com selo e “Revelar à mesa”; links [[ ]] para ela não abrem nada para os jogadores. Wiki saiu de camp.js para www/js/wiki.js. build/t_v148.py.')
put('Feito (bm-v130)',[666],'Diário da mesa na campanha (www/js/tjr.js): qualquer membro publica; todos leem; cada um apaga o seu e o Mestre apaga qualquer um, com confirmação. Coleção journal com regras e testes no emulador.')
put('Feito (bm-v130)',[180],'Diário da ficha: cada entrada é privada; na campanha, “Compartilhar com a mesa” manda uma cópia daquela entrada ao Diário da mesa e marca a entrada como compartilhada.')
put('Feito (bm-v131)',[605],'Convite com validade (24 h, 7 ou 30 dias, ou sem validade) e limite de jogadores, no painel “Convite” do Mestre; o convite vencido avisa “Este convite venceu”. As regras do Firestore exigem um convite válido da própria campanha (members.<uid>.k) para entrar, recusam vencido, de outra campanha ou com a mesa cheia; testado no emulador (build/rules_test). build/t_v149.py.')
put('Feito (bm-v131)',[606],'“Aprovar cada entrada”: com o convite, a pessoa cria um pedido (campaigns/{id}/req/{uid}) e vê “Aguardando aprovação do Mestre” sem ver a campanha; o Mestre aprova (entra em members) ou recusa (o pedido some); dá para cancelar o pedido.')
put('Feito (bm-v131)',[740,734],'Painel “Convite” do Mestre mostra numa linha quanto do limite de 1 MB do documento da campanha já foi usado (“Dados da campanha: 23 KB de 1.024 KB”), e avisa a partir de 75% com o que apagar.')
put('Feito (bm-v132)',[64],'Modo “Mestre definiu”: no painel Convite, o Mestre grava o Nível de partida (que define Sequência e pontos) e os Caminhos permitidos para fichas novas; o jogador cola o código no primeiro passo da criação guiada, os outros Níveis ficam desativados e só os Caminhos liberados aparecem, com aviso; “Criar sem as regras da mesa” desfaz. build/t_v150.py.')
put('Feito (bm-v133)',[855,727],'“Criar uma campanha de exemplo para testar o painel do Mestre” na lista de campanhas (www/js/demo.js): campanha marcada como exemplo, com aviso de sessão de teste, resumo, próxima sessão, três páginas da wiki, uma enquete e uma entrada no Diário da mesa; dá para mexer e apagar sem afetar mesa nenhuma. build/t_v151.py.')
put('Feito (bm-v133)',[608],'One-shot: no painel Convite, o Mestre marca quais personagens prontos valem; cada jogador escolhe um ao entrar (www/js/osh.js), a ficha é criada na conta dele já ligada à campanha e o pronto aparece como escolhido para os outros.')
put('Feito (bm-v134)',[149],'Forma de Criatura Mítica com retrato próprio (botão “Retrato para a forma” no cartão da forma, mesmo editor de enquadramento): enquanto a forma está ativa, ele entra no lugar do retrato no topo da ficha e nas rolagens enviadas à campanha. build/t_v152.py.')
put('Feito (bm-v134)',[161],'Aba Misticismo: “Fórmulas de poção conhecidas”, com Caminho e Sequência, ingredientes recolhidos e a marca “Poção no inventário” ou “Só a fórmula”, cruzando com o inventário; não repete a mesma fórmula.')
put('Feito (bm-v135)',[166],'Inventário da ficha em dois grupos, “Com o personagem” e “Guardado em outro lugar”, com contagem; arrastar pela alça ⠿ muda o item de grupo (o seletor de cada item continua para teclado e celular). build/t_v153.py.')
put('Feito (bm-v135)',[167],'Na campanha, cada item tem “Dar”: escolhe-se outro jogador; o item sai do inventário e fica no registro de quem deu (“Deu X para Y”); quem recebe vê em “De outros personagens”, aceita ou recusa, e o item entra com a origem e no registro. A entrega fica na própria entrada do jogador em members (tx), sem regra nova.')
put('Feito (bm-v136)',[378,249],'As 352 habilidades com “[Adaptation: …]” nos Volumes mostram a adaptação num bloco à parte, com selo “Adaptação”, separado do texto canônico: no compêndio e na aba Jogo da ficha (em português, o texto é traduzido antes de separar). build/t_v154.py.')
put('Feito (bm-v137)',[821],'As 34 artes (22 dos Caminhos, 10 dos capítulos e 2 capas) têm descrição curta da cena em PT e EN (artAlt em x.js), usada onde a imagem é conteúdo: compêndio, créditos, resultado do teste de Caminho e estados vazios; nos botões que já têm o nome, a arte segue decorativa (alt vazio). build/t_v155.py.')
put('Feito (bm-v138)',[484,928],'Crédito curto sob a arte, com link para Créditos: no topo de cada Caminho no compêndio (a do Paragon diz “autor a confirmar”) e na ilustração dos estados vazios, como a lista de campanhas sem mesa. build/t_v155.py.')
put('Feito (bm-v138)',[320],'Ficha com mais de um Caminho (troca por Permutabilidade): cada grupo e cada habilidade levam o símbolo do Caminho de onde vêm; com um Caminho só, nada muda.')
put('Feito (bm-v139)',[749],'“Excluir a conta” na página Conta: sugere baixar todas as fichas antes, pede a palavra EXCLUIR e confirma a identidade (senha para conta de e-mail, janela do Google para conta Google); apaga fichas da conta, vitrine, campanhas que a pessoa mestra (com convite e vitrine de recrutamento), a entrada nas campanhas em que joga, pedidos pendentes, perfil público e dados do perfil, e por fim o usuário. As fichas só do aparelho ficam. Privacidade atualizada. build/t_v156.py.')
put('Feito (bm-v140)',[93],'Ficha, “Múltiplos caminhos”: aviso com o custo da troca em jogo, citando a Lei adicional da Permutabilidade (cap. 6): rolagem de Determinação máxima dificuldade 10 (mostra a do personagem); na falha, +2 Pontos de Transgressão e um desarranjo; na Sequência 0 a troca é segura. build/t_v157.py.')
put('Feito (bm-v140)',[107],'Criação guiada: o primeiro uso de cada termo do Glossário essencial do Livro de Regras (Sequência, Atuação, Digestão, Efeito Beyonder, Autoridade, Artefato Selado etc.) vira um termo sublinhado que abre a definição do próprio livro, com a fonte; Esc fecha (www/js/gls.js).')
put('Feito (bm-v141)',[851],'Quando a gravação de uma ficha falha com a internet ligada (nuvem do Firebase fora do ar), aparece uma linha no topo dizendo que nada se perde e que a ficha sobe sozinha; ela some na primeira gravação que der certo. build/t_v158.py.')
put('Feito (bm-v141)',[215],'Painel do Mestre: caixa “Comparar” em cada ficha da campanha; com duas marcadas, “Abrir lado a lado” abre #/lado/a/b com as duas fichas, uma ao lado da outra no computador e uma embaixo da outra no celular, só leitura (nada é salvo).')
put('Feito (bm-v142)',[205],'Painel do Mestre: “Imprimir todas” abre #/imprimir com as fichas da campanha (até 12) na aba de impressão, cada uma com a altura inteira e sem o cabeçalho; o botão Imprimir só libera quando todas carregaram e sai uma ficha por página, sem o topo do site. build/t_v158.py.')
put('Feito (bm-v143)',[752],'Preferências da conta valem em qualquer aparelho (www/js/prefs.js, users/{uid}/meta/prefs, que a regra já restringe ao dono): idioma, tema, som, nomes em inglês, dicas, marca d’água, detalhes da rolagem, vibração e conteúdo avançado. Ao entrar, o lado mais recente ganha; depois, cada mudança sobe sozinha, sem gravar se nada mudou. build/t_v159.py.')
put('Feito (bm-v143)',[782],'Compêndio: habilidade sem texto no idioma da pessoa mostra o texto do outro idioma com o selo “Ainda sem tradução” (e lang certo para leitores de tela); hoje todas as 2.085 têm os dois idiomas, e o teste simula a falta.')
put('Feito (bm-v143)',[958],'Compêndio → Livros: “Por onde começar a ler”, com trilhas para Jogador, Mestre e quem cria homebrew, ligando direto aos capítulos do Livro de Regras e aos Volumes III e IV que já estão no site.')
put('Feito (bm-v144)',[951],'Treino de regras abre com “Seu primeiro teste, passo a passo”: monta a parada (Atributo + Habilidade), escolhe a dificuldade com o nome de cada faixa e rola; cada dado vem explicado (sucesso, 10 vale dois, 1 anula, não alcançou) e o resultado usa as mesmas contas da ficha, com a Falha Catastrófica (Livro de Regras, cap. 2). build/t_v160.py.')
put('Feito (bm-v145)',[848],'Tour opcional da ficha, 5 passos (abas, Construção, Jogo, Diário, Opções): na primeira abertura aparece só um convite discreto no topo, nunca um pop-up sozinho; cada passo destaca a área e o painel é não modal; Esc fecha; “Agora não” ou terminar não volta a perguntar. build/t_v160.py.')
put('Feito (bm-v146)',[675],'Mesa ao vivo: o Mestre põe o link https de uma imagem de cena e o crédito; todos da mesa veem a imagem junto da cena atual, com descrição para leitor de tela e “Crédito: …” (ou o aviso de crédito não informado). O site não hospeda a imagem e o campo lembra: nada de arte gerada por IA. build/t_v161.py.')
put('Feito (bm-v146)',[708],'Documento revelado: o Mestre marca “Revelar no começo da próxima sessão”; ele fica escondido dos jogadores até o Mestre marcar “Nova sessão” em Presença, quando aparece sozinho para a mesa.')
put('Feito (bm-v146)',[707],'Painel do Mestre, “Avanços pendentes”: fichas da campanha com a poção digerida (100) e a Sequência para onde vão; “Aprovar” manda ao jogador, pela entrega do Mestre, o aviso de que pode beber a próxima poção, e a ficha sai da fila até mudar de Sequência (advOk).')
put('Feito (bm-v147)',[884,885,690,973],'Uso offline em Conta e #/versao: tamanho da cópia, Caminhos para guardar e limpar só o cache (off.js); #/obs/<campanha> com fundo transparente; #/caminhos/<nome>/sequencia-N (t_v162.py)')
put('Feito (bm-v148)',[862,866,409,930],'Imagens de destaque do início só quando chegam perto da tela (461 KB comprimidos na primeira visita); sym.json em coordenadas relativas (204→115 KB, 79→39 KB comprimido); t_v163.py mede a ficha e captura 15 rotas nos dois idiomas, guardadas como artefato do CI')
put('Feito (bm-v149)',[891,483],'Ficha aberta sozinha no celular: abas numa barra no rodapé com alvos de 48 px (dentro do site a barra do site continua e as abas ficam no topo); Cartas dos Caminhos filtradas pelo perfil e pelo atributo primário do livro (t_v164.py)')
put('Feito (bm-v150)',[833,723,729,985,879],'Excluir a campanha apaga rolagens, diário, notas, pedidos e registro, e o jogador vê um aviso até dispensar (gone em users/{uid}/camps); painel do Mestre sem rolagem lateral em 768–1180 px; registro de mudanças (campaigns/{c}/log, só o Mestre lê); relatórios anônimos de erro e desempenho em diag/, desligados por padrão (tel.js); regras novas no emulador (t_v165.py, t_v166.py)')
put('Feito (bm-v151)',[652,681],'Orçamento do encontro pelo Livro de Regras, cap. 10, Calibrando a dificuldade (Valor de Ameaça = 1 + pontos de Sequência; fácil metade, mortal 1,5×), com a Sequência marcada em cada ameaça; ações declaradas na própria entrada de members, fila na ordem de iniciativa para o Mestre (act.js) (t_v167.py)')
put('Feito (bm-v152)',[669,670,954],'Exportar a campanha num JSON (wiki, notas, ameaças, plano, diário; sem jogadores, convite nem contas) e importar como campanha nova, com o diário virando página da wiki (xcamp.js); guia Seu primeiro Mestre com o Cenário 1 do Livro de Regras; pedido de rolagem a um jogador só, a pedido do dono (t_v168.py)')
put('Feito (bm-v153)',[695,699,572,573],'Sessão zero guiada com tom, horror, linhas, véus e o que o jogador aceita com aviso, privada entre jogador e Mestre (secret, kind s0) (s0.js); notas pessoais e destaques no compêndio, nas regras e nos guias, na conta (users/{uid}/meta/notes) ou no navegador, com #/notas (notes.js) (t_v169.py, t_v170.py)')
put('Feito (bm-v154)',[744,668,655,659,537],'Perfil público com símbolo de Caminho como avatar e, se a pessoa marcar, as campanhas em que joga; galeria da campanha com crédito obrigatório (imagens de cena entram sozinhas, retratos de NPC pelo Mestre) (gal.js); mapa a partir de imagem com crédito e marcadores ocultos até revelar (map.js); lista de itens e Artefatos revelados (t_v171.py, t_v172.py)')
put('Feito (bm-v155)',[753,754,976],'Selos de apoiador e de errata no perfil público, só com a pessoa na lista data/selos.json e a opção ligada por ela; endereço antigo redireciona com 301 as páginas públicas (/caminhos, /en, /discord, /ver, sitemap), mantendo o app lá para Levar meus dados e ir (t_v171.py)')
put('Feito (bm-v156)',[762,763,648,588,929,235],'Cópias na nuvem das 10 últimas versões de cada ficha (users/{uid}/meta/bk-<ficha>, no máximo uma a cada 30 min) com página #/copias/<ficha> e restauração como ficha nova (bk.js); ameaça ajustada à Sequência pelo método dos blocos do Livro de Regras, cap. 10, com opção de desligar; histórico de mudanças de cada Caminho tirado das Erratas; guia de estilo interno #/estilo; aviso quando o Caminho foi revisado depois da última edição da ficha (rv.js) (t_v174.py)')
put('Feito (bm-v157)',[997,578,877],'Pergunta de satisfação opcional, anônima e uma vez só, depois de 5 dias com campanha, dentro da lista de campanhas (sat.js, diag k sat); termos do Glossário essencial viram botões com a definição nas páginas do Livro de Regras e do Volume III, gerados dos dados do glossário (gls.js); rolagem rápida sem redesenhar a ficha antes: 352 → 128 ms com CPU 4× mais lenta (t_v175.py)')
put('Feito (bm-v158)',[601,201,306,319],'Configuração inicial da campanha no próprio formulário de criar (nível, Caminhos permitidos, idioma), que já vai para o convite (cnew.js); QR no canto de cada ficha impressa apontando para a ficha online (vendor/qr.js, qrcode-generator MIT, creditado); botão “Cena completa na forma” soma 1 Ponto de Transgressão (Livro de Regras, Cap. 5); retirada da Dádiva pelo Doador com confirmação, mantendo Semelhança e Transgressões e forçando a reversão se estiver na forma (Volume IV, Cap. 3) (t_v176.py)')
put('Feito (bm-v159)',[308],'Caminhos não padrão na ficha, gerados do próprio Volume IV (build/gen_nsd.py): Habilidades da Dádiva ao lado das da característica (Cap. 15), Espiritualidade e Integridade pelo maior valor, perfis míticos, Qualidades e Fardos (Tabelas 4.4 e 4.5), e a Quimera com camadas de Caixas Míticas, Golpe Quimérico, corpos em disputa e o preço completo (Cap. 4) (t_v177.py)')
put('Feito (bm-v85)',[122],'Barra de atributos com dez pontos, bônus de Sequência e teto marcados nela (t_v115.py).')
# ---------- Já feito (existia antes desta lista) ----------
JF={
 112:'Ficha: as habilidades vêm do Caminho escolhido a cada desenho (segs/ABL), sem lista guardada; trocar de Caminho na criação já troca as habilidades',
 227:'Site, lista de fichas: o cartão de cada ficha já mostra Integridade, Espiritualidade e Determinação (miniStats) sem abrir',
 154:'Ficha: a Armadura da roupa e do equipamento cancela sucessos de dano antes do Vigor, na absorção da aba Jogo (armor(t))',
 789:'Site: erros do Firebase Auth traduzidos em PT e EN (util.js, auth/invalid-credential, auth/too-many-requests e outros)',
 369:'Temas Noite e Papel (bm-v93) com a auditoria de contraste de cor do axe nas rotas principais nos dois temas (t_v128.py).',
 401:'A ficha carrega as habilidades de cada Caminho só quando ele é aberto (data/abl/<Caminho>.json, ablNeed); ficha-data.js ficou em ~210 KB, só números.',
 402:'Textos longos das habilidades em data/i18n-long.json, carregados depois da ficha pronta (evento bm-trlong), separados dos números.',
 403:'Fontes locais em woff2 com subconjunto latino (16 a 26 KB cada, www/fonts), sem CSS de fontes externo.',
 408:'Service worker com cache versionado (bm-vN): os dados de Caminho baixados ficam no cache da versão e trocam a cada publicação.',
 874:'Firebase num pacote só com Auth e Firestore (vendor/firebase.js), baixado sob demanda só quando a pessoa entra ou abre campanha (t_lazyfb.py).',
 745:'O site mostra aos outros só o nome de exibição (conta, campanha, perfil público); o e-mail nunca aparece para outros jogadores.',
 755:'Perfil público desligado por padrão: só aparece com o link depois que a pessoa liga (soc.profilePanel, “Perfil público”).',
 357:'Cada automação da ficha escreve no registro o que fez e de qual capítulo veio a regra (descanso, olhar, Semelhança, conjunção, ajuste manual, distúrbios, poções).',
 351:'Arma equipada soma o modificador no ataque rápido; traje e escudo somam armadura e defesa e cobram a Força mínima (t_v75.py, t_v77.py).',
 236:'Numa campanha só o dono grava a ficha; o Mestre lê e entrega coisas pelo aceite do jogador (regras do Firestore, teste “Mestre não grava a ficha do jogador”); a última gravação mostra data e aparelho (t_v118.py).',
 237:'Mestre e jogador não se sobrescrevem: o Mestre não grava a ficha do jogador (regras do Firestore) e as entregas dele passam pelo aceite na própria ficha (t_v126.py).',
 396:'A ficha troca de campanha pelo seletor de campanha na página da ficha (e pelo “Minha ficha nesta campanha”), levando junto Diário, registro e histórico, que moram na própria ficha.',
 173:'Cartão de Artefatos Selados da ficha: cada artefato mostra se está acima do patamar de quem carrega e o que cada uso custa (teste de contaminação, Estabilidade dificuldade 8, 2 Pontos de Transgressão), com botão “Usar” que rola e cobra (Livro de Regras, Cap. 7).',
 784:'Páginas públicas com prefixo de idioma desde a bm-v21: /en/pathways/<caminho>/ e /caminhos/<caminho>/ com hreflang pt-BR, en e x-default (build/make_static.py)',
 733:'Retratos e brasões já são reduzidos e convertidos para WebP no aparelho antes de salvar (editor de retrato da ficha); a campanha não guarda imagens',
 268:'A rolagem de Sequência já desconta sozinha a Espiritualidade escolhida (−1 de dificuldade cada, até 3) e o custo do Efeito Conjuntivo (bm-v22 e bm-v101)',
 363:'Os tipos de dano só aparecem com cor na ficha, sempre pelas mesmas variáveis do tema (--B, --L e --A, ligadas aos tokens --bm-blue, --bm-ink e --bm-bad); o resto do site mostra o dano como número, sem tipo',
 924:'Três níveis de botão em todo o site: .btn (principal), .btn.ghost (secundário) e .link (texto), mais .btn.bad só para ação perigosa',
 683:'Reconexão sem perder estado: fila offline das fichas (bm-v22) sobe sozinha ao voltar a internet, o Firestore guarda cache no aparelho e as escutas da campanha retomam de onde estavam',
 684:'Leituras limitadas: toda escuta da campanha tem limite (20 a 60 documentos), as rolagens antigas só carregam a pedido (bm-v128), a ficha só grava quando muda e as preferências só sobem quando mudam',
 780:'A ficha compartilhada (/ver) abre no app, que usa o idioma de quem lê (escolhido no site ou o do navegador); só o que o jogador escreveu fica como escrito',
 955:'Cada Sequência no compêndio mostra o Método de Atuação tirado da obra (resumo da Sequência, “Método de atuação”), com aviso quando a obra não dá regra; a ficha mostra o mesmo em “Atuando agora”',
 956:'As habilidades em que o Volume compara o romance com a mesa trazem a nota “Adaptação” em bloco próprio (“o cânone dá X, mas não Y”), no compêndio e na ficha (bm-v136)',
 245:'A ficha monta o texto das habilidades a partir dos dados do build atual: quando a errata entra, o texto muda sozinho e as escolhas do jogador ficam',
 978:'Os links do Reddit, do Discord e do site já apontam para beyonders-mysteries.web.app; o endereço antigo só aparece na explicação da mudança',
 942:'As erratas já creditam quem relatou (ex.: “Relato de Kajmil”) na própria entrada',
 360:'Cada versão traz testes Playwright das regras automatizadas (build/t_v*.py), rodados no CI a cada envio',
 96:'O Grande Antigo fica na aba Jogo da ficha (“Grande Antigo”), nunca na criação guiada',
 359:'As Regras da casa da campanha aparecem para a mesa com selo próprio (hseal) no topo da campanha',
 358:'A ficha tem Desfazer e Refazer (bmUndo) que voltam qualquer mudança, inclusive as automáticas',
 901:'No tablet em paisagem (1180 px) a ficha já fica em duas colunas',
 786:'A ficha tem idioma próprio (EN/PT-BR na própria ficha), separado do idioma do site: dá para ler o site em português e os nomes de habilidade em inglês',
 875:'O código do Mestre (ameaças, entregas, registro, exportar) fica em módulos que só carregam para o Mestre (thr.js, give.js, clog.js, xcamp.js)',
 231:'O selo “Ficha válida” confere a ficha pelas regras de criação e mostra o que está fora, com a regra',
 995:'Cada pull request ganha um canal de pré-visualização do Firebase (item 984), que dá para mandar a testadores antes de publicar',
 368:'As Rolagens rápidas ficam no topo da aba Jogo e cada teste tem o botão de rolar ao lado',
 397:'“Duplicar” cria uma cópia pessoal da ficha, fora da campanha, para testar builds',
 63:'Há os dois caminhos: Personagens prontos e a distribuição sugerida do Caminho (rápido) e a criação guiada passo a passo (completo)',
 318:'A ficha sobe a Semelhança a cada Sequência recebida por Dádiva, a cada Dádiva de um segundo Doador e a cada Falha Catastrófica em rolagem de Sequência, e mostra os efeitos da Tabela 3.2 do Volume IV',
 934:'Nenhum botão genérico OK/Confirmar: os botões dizem a ação (busca no código, dez/2026)',
 322:'Ficha, aba Jogo: a dificuldade contra Perda de Controle soma diferença de Pontos de Sequência, Atuação, manutenção da Forma, poluição, âncoras, faixa de Estabilidade e Pontos de Transgressão, com teto 10 e piso 3 (M(d).lod).',
 334:'Ficha: o teste de Sequência, a Forma Mítica, a Autoridade, a fabricação e a supressão descontam a Espiritualidade sozinhos, com desfazer geral.',
 338:'Ficha: tetos de Atributo por Sequência e Caminho (ACEIL, Volumes I e II) aplicados nos pontos e no avanço.',
 386:'Campanha: cada ficha da mesa mostra Integridade, Espiritualidade e Determinação resumidas (miniStats)',
 125:'Ficha: “Desfazer a última poção” (S.prev) desfaz o avanço a qualquer momento, sem prazo',
 142:'Ficha, cartão da Forma Mítica: Autoridades do Caminho listadas na Sequência 3 a 0 com alcance, usos, custo e a regra do cap. 5',
 111:'Ficha: Espiritualidade e Integridade são derivadas do Caminho a cada desenho (D()), então trocar de Caminho na criação já recalcula',
 117:'Ficha: o idioma é uma camada de tradução sobre o que foi desenhado (sheet/v2/i18n.js); trocar PT/EN não muda o personagem',
 346:'Ficha, beber a poção: o diálogo já mostra o risco de beber sem digerir (Absoluta abaixo de 60; Ingestão Apressada com 4 Pontos de Transgressão)',
 341:'Ficha, rolagem de Sequência: Espiritualidade investida limitada pela reserva atual e por metade do máximo (Math.min no seqroll)',
 426:'Ficha, rolador: investimento de Espiritualidade na rolagem de Sequência, já descontado da reserva',
 126:'Ficha, aba Construção: compra com experiência mostra o custo da tabela do Livro (xpCost) no botão antes de confirmar (verificado em 05/12/2026)',
 127:'Ficha: compras com experiência guardadas (S.xph, lista "Comprado") e no registro, com desfazer',
 247:'Ficha, Perda de Controle: contador de Âncoras ativas (S.anch)',
 304:'Ficha: Forma de Criatura Mítica com estágio por Sequência (tabela STAGE), Dados Míticos e Caixas Míticas',
 305:'Ficha: assumir a forma (3 de Espiritualidade e teste), reverter (2 Contundente, −1d na cena) e reversão forçada (4 Contundente, −2d, teste de Perda de Controle)',
 314:'Ficha: card da próxima poção mostra o ritual de avanço canônico ou avisa que o Narrador define',
 337:'Ficha: descanso curto e longo recuperam dano, Espiritualidade, Exaustão e Sanidade pela regra',
 343:'Ficha: penalidade de reversão da forma (−1d ou −2d físicos) dura a cena (S.rev1)',
 347:'Ficha: falha na troca de Caminho aplica +2 Pontos de Transgressão',
 348:'Ficha: falha na troca de Caminho acrescenta o Distúrbio ao campo Distúrbios sozinha',
 371:'Ficha: habilidades com o texto dos Volumes I e II, agrupadas por Sequência',
 735:'Regras do Firestore: ficha só para o dono e o Mestre da campanha ligada (ou por link público, sem listar); campanha só para Mestre e membros',
 736:'Regras do Firestore: só o dono atualiza ou apaga a ficha',
 685:'A campanha aberta é a única escutada ao vivo (watchCampaign por id); a lista usa leitura única',
 674:'Reações no registro de rolagens (palmas, susto, dado, caveira, fogo), uma por membro',
 204:'Ficha, aba Imprimir: Vantagens, Artefatos e Laços só aparecem se preenchidos; o Diário não vai para o papel',
 186:'Notas do Mestre por campanha (campaigns/{c}/gm/notes), separadas do Diário dos jogadores',
 49:'Link de ficha compartilhada (/ver) abre a ficha primeiro, com o botão "Criar a minha" no topo',
 50:'Link de convite #/campanhas/<código> guarda o código, passa pelo login e entra na campanha sozinho',
 229:'Desligar o compartilhamento público apaga a vitrine e fecha o link (store.setPublic)',
 783:'lang do documento muda com o idioma; nomes no outro idioma marcados com lang no compêndio',
 48:'Tour de boas-vindas só na primeira visita, com passos e botão Pular (x.js tour)',
 640:'Modo sessão do painel esconde o menu, amplia os números e mantém a tela acesa: serve para o segundo monitor',
 820:'O site não usa captcha em nenhum fluxo',
 99:'Defeitos devolvem no máximo 7 pontos, já somados ao selo de customização restante',
 274:'Ficha, aba Jogo: botão Defender (Destreza + Esquiva + escudo) rola a defesa com os modificadores e a penalidade de ferimento',
 283:'Ficha, aba Jogo: ataque calcula os dados de dano pelos sucessos e pela arma, desconta Armadura e diz os níveis e o tipo de dano',
 472:'Compêndio: resumo da Sequência com Espiritualidade, Integridade, tetos e perfil',
 568:'Busca Ctrl+K procura no texto das habilidades: “agravado”, “paralis” e “aggravated” retornam habilidades (conferido em bm-v68).',
 871:'Imagens com width e height em todo o site (x.js art(), eng.js galeria, app.js ícones).',
 872:'Artes abaixo da dobra com loading="lazy" e decoding="async"; só o herói usa fetchpriority="high".',
 101:'Aba Equipamento: dinheiro em libras, sólidos e pence (1 libra = 20 sólidos = 240 pence), dinheiro inicial pelo antecedente Recursos.',
 905:'Auditoria do CSS: nenhum :hover mostra informação escondida; os quatro casos só aumentam a opacidade de algo já visível (bm-v71).',
 907:'O site não pinta fundos com cor de Caminho; o Caminho aparece pelo símbolo e pela arte (bm-v71).',
 469:'Rolagem de Sequência com os pontos de Sequência em botão próprio, separada das paradas de atributo (Jogo → Rolar dados).',
 440:'Combate: o Ataque rola o acerto e, se houver sucessos líquidos, rola o dano à parte.',
 381:'Ficha ligada a uma campanha manda cada rolagem sozinha para o registro da mesa (app.js onRoll → store.addRoll).',
 673:'Registro da sessão com rolagens e eventos em ordem, com cópia em texto para o Discord (camp.js feed e registro em texto).',
 367:'Nome oficial em inglês ao lado do nome em português na ficha e no compêndio, opcional (bm-v72, t_v102.py).',
 370:'Ficha sem rolagem lateral em 360 px, conferida em todas as abas (bm-v73, varredura de transbordo e t_v103.py).',
 10:'Artes e banners com srcset de 640 px para celular (x.js art(), eng.js banner()).',
 29:'Topo com o avatar e o nome da conta e o idioma atual (PT/EN) sempre à vista.',
 315:'Ficha, aba Misticismo: card "Atuando agora" com o método de atuação da Sequência, a Digestão e a perda de 10 por Ponto de Transgressão',
 617:'Painel de ameaças com iniciativa, ordenar, vez atual e rodada',
 504:'Tabelas do livro com busca e filtro por capítulo',510:'Planejador de Efeito Beyonder na ficha calcula a dificuldade (investimento, piso 3)',
 405:'Envio para a nuvem agrupado 1,2 s depois da última alteração',407:'Só a aba aberta é montada; Imprimir só é desenhada quando aberta',
 78:'Criação mostra Perfil, atributo primário e secundário do Caminho',88:'Passo da Sequência mostra as habilidades antes de confirmar',
 455:'Exportar o registro de rolagens (Copiar para o Discord, bm-v34)',
 463:'Rolador: dificuldade final com piso 3 no investimento de Espiritualidade (Math.max(3,dif-esp))',
 867:'Firebase Hosting entrega JSON, JS e CSS comprimidos (brotli/gzip) automaticamente',
 491:'Páginas públicas com hreflang PT/EN',492:'BreadcrumbList nas páginas de Caminho',493:'Open Graph com imagem e título do Caminho',
 827:'Sem medição de uso (regra do projeto; política de privacidade)',830:'Nenhum campo de idade ou data de nascimento',831:'E-mail nunca exibido (só o nome de exibição; política de privacidade)',856:'Tour de boas-vindas aparece uma vez (bm-tour-done)',
 811:'Layout testado a 360 px (equivale a zoom de 400% num monitor de 1440), sem rolagem lateral',813:'Campos com fonte de 1rem (16 px)',900:'Varredura e testes a 360 px de largura',
 797:'Varredura axe WCAG 2.2 AA (crawl.py): 0 violações de contraste em todas as rotas, 2 temas de idioma e 2 larguras',798:'Dourado sobre fundo escuro aprovado no axe (color-contrast)',804:'axe: todos os campos com rótulo (label)',807:'Ícones decorativos com aria-hidden; axe sem violações de imagem',808:'Símbolos de Caminho com o nome como rótulo (aria-label)',822:'axe: link-name sem violações',
 136:'Vantagens e Defeitos do livro mostram o efeito escrito na ficha (advRow)',
 395:'Sair da campanha mantém a ficha (leaveCampaign só limpa campaign/gm)',757:'Campo v (SV) em cada ficha, com migrateRec',759:'Fila offline enviada ao voltar a rede (bm-v22)',764:'Exportar/Importar todas as fichas em arquivo, sem conta (bm-v24)',766:'Retrato reduzido e em WebP antes de salvar',769:'Aviso de fichas só no aparelho em Minhas fichas e na Conta',
 639:'Painel mostra o degrau da Escada de cada ficha',899:'Tabelas com rolagem horizontal própria (.tw)',
 190:'Diário salva a cada tecla (data-iv)',193:'Impressão em fundo branco (@media print)',571:'Favoritar habilidades no compêndio',580:'Trocar idioma mantém a página',
 254:'Cada condição mostra o efeito ao lado (PHYS/MENT na ficha)',281:'Rolador explica a Falha Catastrófica (catNote)',442:'prefers-reduced-motion no rolador',443:'Sem som (regra do projeto)',461:'Rolador com motivo e explicação do resultado',462:'Dados 1 marcados no rolador',465:'Parada mínima 1 no rolador',772:'Trocar idioma mantém a rota',785:'Idioma do navegador só na 1ª visita, sem redirecionar',
 255:'Datas pelo idioma (fmtDate com pt-BR / en-GB, mês por extenso)',258:'Rota nova rola para o topo (scrollTo no render)',799:'Foco visível :focus-visible 2 px',802:'Link pular para o conteúdo',870:'font-display:swap nas fontes',897:'Wake Lock no modo sessão (sess.js)',940:'Nenhum pop-up abre sozinho (regra do projeto)',
 6:'Ponto de novidade no rodapé (eng.newsUnseen)',15:'Rodapé com Discord, Drive, créditos, privacidade',16:'Menu com 5 itens',17:'aria-current com sublinhado dourado',21:'Botão ← Fichas na ficha',22:'Atalho / abre a busca (x.js)',25:'Busca sem acento (fold)',
 34:'#/novidades',35:'#/creditos',36:'#/sobre',38:'/discord/',46:'Idioma do navegador na 1ª visita',47:'setLang grava bm-lang e bm-sheet-lang',52:'Aviso "Levar para a nuvem" em Minhas fichas',56:'Sessão persistente do Firebase',58:'Open Graph na home',60:'Atalhos no manifest (bm-v22)',
 61:'Passos clicáveis na criação guiada',62:'Rascunho bm-wiz a cada passo',65:'Barra de orçamento da criação',68:'Passo Revisão',70:'Botão Duplicar ficha',77:'Atributos com −/+ e teto',80:'Habilidades agrupadas',89:'Patamar de poder com pontos',90:'Habilidades das Sequências anteriores',91:'Permutabilidade com a regra do grupo do Senhor dos Mistérios',
 104:'Exemplo do livro (Elowen) e 22 personagens prontos',105:'Card "To fix" da ficha',114:'Retrato do personagem',116:'Código da ficha (exportar/importar)',121:'Card "Ganhos de atributo das habilidades"',128:'Digestão',130:'Transgressão e Convergência',131:'Card "Múltiplos caminhos"',139:'Bloco Pessoas no Diário',
 151:'Carga e espaços pela Força + Vigor',152:'Armas com dano e tipo',155:'Catálogo de armas do período',157:'Artefatos Selados na aba Equipamento',158:'Faixa de uso do Artefato (Volume III)',163:'Moeda em libras, soli e pence',176:'Sessões no Diário',181:'Pistas e perguntas em aberto',182:'Vínculos no Diário',
 191:'Aba Imprimir com prévia',219:'Lixeira de 30 dias',220:'Duplicar ficha',221:'Importar código',226:'Lista ordenada por edição',228:'Ficha pública por link (/ver)',239:'Fila offline (bm-v22)',240:'Estado da sincronização visível',
 261:'Rolagens rápidas',263:'Caixas de Integridade B/L/A',264:'Penalidade de ferimento nas rolagens',265:'Suprimir Dor',267:'Espiritualidade com gastar/recarregar',270:'Condições físicas e mentais',272:'Resistir com Determinação máxima efetiva',273:'Determinação temporária',287:'Registro de rolagens',288:'Descanso curto e longo',290:'Interlúdio',
 300:'Adivinhação',301:'Planejador de Efeito Beyonder (investimento, piso 3)',311:'Ritual com passos',313:'Próxima poção',321:'Escada da Perda de Controle',332:'Cards citam capítulo e seção (bm-v22)',333:'Penalidade automática',421:'Rolador da ficha conta sucessos e graus',422:'Dados coloridos por resultado',423:'Falha Catastrófica com texto',424:'Dificuldades em botões',425:'Dados bônus separados',
 444:'aria-live nas rolagens (bm-v18)',452:'Log de rolagens da campanha',458:'Rolador sem login',471:'Escada de Sequências no compêndio',481:'Criar a partir do Caminho (#/criar/<Caminho>)',482:'Comparar Caminhos',485:'Símbolos SVG (sym.json)',490:'Páginas estáticas /caminhos e /en/pathways',
 501:'Compêndio → Tabelas',502:'Tabelas HTML reais',511:'Coluna Grande Antigo corrigida',519:'Condições no Escudo do Narrador',616:'Campanha acompanha as fichas ao vivo',676:'Modo sessão (sess.js)',741:'Entrar com Google e e-mail; site inteiro sem conta',747:'Levar meus dados e ir (move.js)',765:'Ficha local preservada',771:'Troca de idioma sem recarregar',773:'Teste t_ptscan.py',
 796:'Axe nos testes (t_c4.py)',801:'Diálogos com foco preso (bm-v18)',806:'aria-live',809:'prefers-reduced-motion',810:'Alvos de 44 px',826:'Sem rastreadores',828:'#/privacidade',860:'#/novidades em linguagem de jogador',861:'Testes de carregamento (t_c3.py)',864:'data/cam/ por Caminho',869:'preload de fontes',873:'Firebase sob demanda (t_lazyfb.py)',
 881:'Service Worker com pré-cache',882:'Versão bm-vN',883:'Aviso de versão nova',886:'Manifesto',887:'Atalhos do app',888:'Abre offline',906:'tokens.css',908:'Escala de 7 tamanhos (bm-v22)',909:'Cinzel + EB Garamond',915:'Estados vazios (emptyState)',921:'favicon.svg',922:'img/og.jpg',925:'Toasts',
 943:'#/comunidade',947:'Contador do Discord',960:'Content-Security-Policy',961:'esc() em todo texto',965:'build/rules_test no emulador',968:'nosniff, Referrer-Policy, Permissions-Policy',969:'Páginas estáticas com título próprio',972:'/ver com noindex',53:'Selo Neste navegador nos cartões de ficha',28:'move.js no domínio antigo',289:'Nova cena (newscene)',448:'Copiar para o Discord (copyd)',253:'Copiar rolagem (copyd)',970:'sitemap.xml',971:'robots.txt',974:'/ver/?f= com OG (bm-v22)',979:'Suíte Playwright no CI',983:'GitHub Actions publica',989:'make_static.py',991:'Auditoria de 15 critérios',994:'DEPLOY.md'}
for n,e in JF.items():
  if n not in S:S[n]=('Já feito',e)
# ---------- Descartado / fora do código ----------
D={309:'O Livro de Regras não traz regra de Atender Preces com números (o Volume IV só remete a ela); um campo sem regra seria anotação, que o Diário da ficha já cobre',927:'A lista de Caminhos do compêndio usa os símbolos; as Cartas carregam a arte sob demanda (loading=lazy), porque mostrar a arte com crédito é a função delas',406:'O rolador é parte do código da ficha, sem arquivo próprio a adiar; a rolagem rápida ficou mais leve (877)',446:'As rolagens ficam no topo da aba Jogo e cada teste rola no próprio lugar; uma gaveta fixa disputaria espaço com a barra de abas do celular (891)',895:'Ver 446',97:'Os dados das Vantagens e dos Defeitos não trazem requisito de Sequência; filtrar seria inventar o requisito',505:'Os textos não marcam quais regras cada página usa; ligar por busca de palavras daria falsos vínculos. Os termos do glossário já levam à definição (578)',587:'Os livros são escritos no Google Docs pelo autor e o site é gerado deles; gerar os PDFs a partir do site mudaria o fluxo de escrita, decisão do autor',990:'Ver 587',589:'Não há registro de quem revisou cada página; marcar sem esse dado seria inventar',590:'Os relatos chegam pelo fórum do Discord, que o site não lê; a página Erratas já lista as correções por livro e Caminho',946:'As Novidades do site já saem em português e inglês; espelhar o webhook exigiria ler o Discord pelo navegador (regra: nenhum webhook no navegador)',957:'Não há fonte canônica de pronúncia dos nomes; escrever uma seria inventar',793:'Falta o link de cada canal; reabrir quando o dono enviar os endereços dos canais Announcements e Avisos',823:'Exige uma pessoa usando NVDA e VoiceOver; a criação guiada passa pelos testes automáticos de acessibilidade (axe) em cada envio',952:'Seria uma aventura nova escrita para o site; o treino de regras e o Cenário 1 do Livro de Regras (954) cobrem sem inventar conteúdo',73:'O livro não traz tabela de equipamento por época; mudar sugestões por época seria inventar',74:'O livro não traz lista de profissões com Habilidades; seria inventar sugestões',100:'Ver 74: kits por profissão não estão nos livros',103:'Os dados não trazem página do livro (ver 32); a regra de cada passo já aparece no próprio passo e no glossário embutido (gls.js)',118:'As ameaças dos Volumes são blocos de estatística, não fichas de personagem; converter exigiria preencher campos que eles não trazem',159:'Os limites de uso dos Artefatos estão em prosa no Volume III, sem campo próprio; disparar aviso pela leitura do texto não é confiável',202:'A ficha editável em PDF é arquivo do autor; gerar o mesmo formulário exigiria o arquivo-fonte do PDF',188:'O plano do Firebase não tem armazenamento de arquivos; imagens por link com crédito já entram na galeria da campanha (668)',234:'Não há fichas reais antigas no repositório (ficam no aparelho e na conta de cada pessoa); as migrações têm testes com fichas de cada formato',420:'Ver 234',770:'Ver 234',756:'Os três formatos têm migração automática e testes; unificar mexeria em todas as fichas salvas sem ganho para quem usa',758:'O Firestore cobra por escrita, não por tamanho; enviar só diferenças não reduz custo e aumentaria o risco de ficha partida',768:'Fichas arquivadas ocupam pouco e o navegador já comprime no envio',238:'A ficha salva com controle de revisão: se outra aba ou aparelho mudou antes, o site avisa em vez de sobrescrever; juntar campo a campo arriscaria misturar versões',760:'Ver 238',868:'Os arquivos já saem com no-cache e o service worker versionado (bm-vN) troca tudo a cada versão; nome por hash exigiria reescrever todos os imports sem ganho real',880:'As regras do site.css servem telas que carregam sob demanda; cortar pela cobertura de uma visita quebraria telas raras. O arquivo está dentro do orçamento',404:'A ficha recalcula em menos de um quadro; dividir em blocos traria risco às regras automatizadas sem ganho visível',917:'Sem especificação objetiva; as bordas e sombras saem dos mesmos tokens do tema',918:'O site usa um conjunto só de ícones em traço (sym e os ícones da ficha)',923:'Os separadores saem das mesmas regras de tema (var(--line))',935:'Os botões dizem a ação; os nomes das ações seguem o glossário da interface',936:'O site usa o title nativo do navegador, cujo atraso não dá para ajustar; dicas importantes ficam escritas na tela',579:'O compêndio não tem notas de rodapé',259:'Os campos da ficha são do livro; tirar os que um Caminho não usa esconderia campos que outro Caminho do mesmo jogador usa',252:'Os valores calculados mostram na dica os efeitos ativos que os mudam e só mudam por “Ajuste manual”, com motivo registrado no log da ficha; clique duplo conflitaria com editar o campo',649:'Uma linha de ameaça já representa um grupo (nome ×4, Integridade somada) com uma iniciativa só',705:'O Livro de Regras não traz regra de pesquisa em biblioteca com teste estendido; criar seria inventar regra',706:'O livro não define disponibilidade de ingredientes; o Mestre já entrega itens às fichas pelo painel',982:'Os testes das automações cobrem os casos de regra que não podem regredir (Suprimir Dor, Resistir com Determinação, Grande Antigo, Permutabilidade); os livros não trazem exemplos de mesa com números completos para todos',993:'A ficha atual (sheet/v2) não carrega código das versões antigas além da leitura de fichas antigas, que precisa ficar',171:'Depende do fluxo de homebrews (556), sem conteúdo no repositório; os ajustes manuais da ficha já ficam registrados com motivo',232:'Ver 171',528:'Ver 171',602:'Os Caminhos permitidos já são escolhidos pelo Mestre no convite (64); homebrews dependem de 556',613:'Exige reescrever todas as regras de acesso, que hoje dão o poder de Mestre a uma conta; fica para uma mudança de regras dedicada, com o dono',614:'Ver 613',686:'O site já lê só o que muda na campanha; desligar o ao vivo não economiza leituras e deixaria iniciativa e pedidos de rolagem desatualizados',689:'Para transmissões, a ordem de iniciativa para o OBS (690) mostra o que a plateia precisa sem precisar de conta na mesa',399:'O diário, os pedidos ao Mestre e as mensagens secretas cobrem; um chat exigiria moderação, e a mesa já conversa no Discord',244:'A ficha mostra as habilidades a partir do Caminho e da Sequência, com o texto do build atual; não há lista guardada de habilidades que possa ficar órfã',903:'As listas longas já têm busca e filtros e carregam 40 por vez; uma barra de letras não ajuda com nomes como “0-08” e “Artefato Selado 2-049”',372:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',373:'Os dados não ligam uma habilidade à outra; deduzir “aprimora X” do texto não é leitura confiável',376:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',377:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',478:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',479:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',480:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',494:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',495:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',496:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',514:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',517:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',518:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',599:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',647:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',651:'Depende do texto corrido dos Volumes I e II (o site guarda deles só as habilidades por Sequência); sem o texto no repositório não há fonte, e não se inventa. Reabrir quando o texto dos Volumes entrar nos dados',508:'O site guarda só o texto atual de cada habilidade, sem as versões anteriores marcadas; comparar versões exigiria o texto de cada edição dos livros',245:'O site guarda só o texto atual de cada habilidade, sem as versões anteriores marcadas; comparar versões exigiria o texto de cada edição dos livros',246:'O site guarda só o texto atual de cada habilidade, sem as versões anteriores marcadas; comparar versões exigiria o texto de cada edição dos livros',233:'O site guarda só o texto atual de cada habilidade, sem as versões anteriores marcadas; comparar versões exigiria o texto de cada edição dos livros',86:'“Que tipo de jogador gosta” é opinião, não está nos Volumes; o cartão já mostra perfil e atributos (483)',330:'Exige marcar quais trechos de cada habilidade tratam de cada tema; os dados não trazem isso, e marcar sem fonte seria inventar. Linhas e véus da campanha já existem',693:'Exige marcar as descrições gráficas de cada ameaça; os dados não trazem isso (ver 330)',694:'Os Volumes não marcam Caminhos como sensíveis; escolher quais seria opinião. Linhas e véus da campanha cobrem',911:'Decoração sem arte própria do projeto; o site usa os símbolos dos Caminhos e não usa arte gerada',914:'Sem a arte da ficha em PDF no repositório; a ficha segue o tema do site',920:'Já é assim fora do compêndio: o início usa o relógio e cartões com arte só onde há crédito',731:'A wiki vem no próprio documento da campanha, sem leitura a mais, e as ameaças são um documento só; adiar não economiza leituras e esconderia a iniciativa no meio da sessão',739:'As listas já leem só as 60 rolagens e as 40 entradas do diário mais recentes, então as antigas não custam leitura; o resumo de cada sessão já tem campo próprio',292:'Os Volumes trazem cada habilidade em prosa, sem campos de custo, teste, dificuldade, efeito por sucesso ou tipo de uso; separar isso pela leitura do texto não é leitura confiável (regra: automação só com leitura de alta confiabilidade)',293:'Os Volumes trazem cada habilidade em prosa, sem campos de custo, teste, dificuldade, efeito por sucesso ou tipo de uso; separar isso pela leitura do texto não é leitura confiável (regra: automação só com leitura de alta confiabilidade)',294:'Os Volumes trazem cada habilidade em prosa, sem campos de custo, teste, dificuldade, efeito por sucesso ou tipo de uso; separar isso pela leitura do texto não é leitura confiável (regra: automação só com leitura de alta confiabilidade)',295:'Os Volumes trazem cada habilidade em prosa, sem campos de custo, teste, dificuldade, efeito por sucesso ou tipo de uso; separar isso pela leitura do texto não é leitura confiável (regra: automação só com leitura de alta confiabilidade)',468:'Os Volumes trazem cada habilidade em prosa, sem campos de custo, teste, dificuldade, efeito por sucesso ou tipo de uso; separar isso pela leitura do texto não é leitura confiável (regra: automação só com leitura de alta confiabilidade)',87:'O livro não classifica os Caminhos por dificuldade; marcar “para iniciantes” seria inventar. As Cartas filtram por perfil e atributo primário (483)',9:'A abertura é o relógio com os 22 símbolos; a arte de cada Caminho, com crédito, aparece na Carta do dia e nos cartões do compêndio',32:'Os dados do site não trazem o número de página do PDF; sem ele, não se inventa a página',379:'Depende do número de página do PDF, que os dados não trazem (ver 32)',487:'Depende do número de página do PDF, que os dados não trazem (ver 32)',39:'O conteúdo dos homebrews do projeto não está no repositório; sem o material não há o que mostrar, e não se inventa regra. Reabrir quando os textos forem enviados',556:'O conteúdo dos homebrews do projeto não está no repositório; sem o material não há o que mostrar, e não se inventa regra. Reabrir quando os textos forem enviados',557:'O conteúdo dos homebrews do projeto não está no repositório; sem o material não há o que mostrar, e não se inventa regra. Reabrir quando os textos forem enviados',558:'O conteúdo dos homebrews do projeto não está no repositório; sem o material não há o que mostrar, e não se inventa regra. Reabrir quando os textos forem enviados',559:'O conteúdo dos homebrews do projeto não está no repositório; sem o material não há o que mostrar, e não se inventa regra. Reabrir quando os textos forem enviados',560:'O conteúdo dos homebrews do projeto não está no repositório; sem o material não há o que mostrar, e não se inventa regra. Reabrir quando os textos forem enviados',562:'O conteúdo dos homebrews do projeto não está no repositório; sem o material não há o que mostrar, e não se inventa regra. Reabrir quando os textos forem enviados',563:'Não há homebrew no site para esconder; reabrir junto com o 556',564:'O conteúdo dos homebrews do projeto não está no repositório; sem o material não há o que mostrar, e não se inventa regra. Reabrir quando os textos forem enviados',565:'O conteúdo dos homebrews do projeto não está no repositório; sem o material não há o que mostrar, e não se inventa regra. Reabrir quando os textos forem enviados',650:'O conteúdo dos homebrews do projeto não está no repositório; sem o material não há o que mostrar, e não se inventa regra. Reabrir quando os textos forem enviados',697:'O conteúdo dos homebrews do projeto não está no repositório; sem o material não há o que mostrar, e não se inventa regra. Reabrir quando os textos forem enviados',317:'O conteúdo dos homebrews do projeto não está no repositório; sem o material não há o que mostrar, e não se inventa regra. Reabrir quando os textos forem enviados',356:'O conteúdo dos homebrews do projeto não está no repositório; sem o material não há o que mostrar, e não se inventa regra. Reabrir quando os textos forem enviados',561:'Exige webhook ou bot (regra: nenhum webhook no navegador); o fórum do Discord é o fluxo (ver 941)',712:'Depende do 711 (mundo com várias mesas), descartado',713:'Depende do 711',714:'Depende do 711',715:'Depende do 711',718:'Depende do 711',719:'Depende do 711',720:'Depende do 711',841:'Exige envio de e-mail ou servidor; o site é estático, sem Cloud Functions. As notificações do site e os Eventos do Discord cobrem',794:'Condicional: hoje não há revisor nativo em inglês; os créditos listam quem existe',600:'Exige marcar cada fato com o volume do romance em que aparece; os dados não trazem isso e marcar sem fonte seria inventar',515:'Exige um mapa com licença e crédito; sem arte própria (regra: sem arte por IA), não há mapa para mostrar',
   819:'Não há tempo esgotado de sessão: o login do Firebase fica salvo no aparelho até a pessoa sair, então não há o que avisar',
   966:'Não há envio de arquivo ao servidor (sem Firebase Storage): as imagens são reduzidas e convertidas no aparelho e o Firestore limita cada documento a 1 MB',
   767:'Firebase Storage exige o plano pago (Blaze) para buckets novos; as imagens continuam reduzidas dentro da ficha',
   988:'Backups agendados do Firestore exigem o plano pago (Blaze) e configuração no Google Cloud pelo dono; o site já faz cópia diária das fichas no aparelho e exportação de tudo em Conta',
   742:'Entrar com Discord exige servidor para gerar token personalizado do Firebase (o Firebase Auth não tem provedor Discord); o site é estático, sem Cloud Functions',743:'Depende do login com Discord (742)',750:'Sair de todos os aparelhos exige o Admin SDK (revogar tokens) num servidor; o site é estático',751:'A lista de sessões ativas não existe no SDK do cliente do Firebase; exigiria servidor',962:'As regras do Firestore não escondem campos de um documento; quem lê a ficha pública recebe o documento inteiro. O link usa o id da ficha, não o do usuário',975:'Hospedagem estática não gera a prévia (Open Graph) por campanha; a prévia é a do site',394:'O Mestre não edita a ficha do jogador: a regra do Firestore só deixa o dono escrever, então não há edição do Mestre para avisar',119:'Mede tempo por passo: conta como rastreio; restrição "nenhum rastreador"',222:'Ler campos de PDF exige pdf.js (~400 KB) só para importar',847:'Vídeo precisa ser gravado pelo dono, fora do site',964:'App Check usa reCAPTCHA de terceiros; conflita com "sem captcha" e "sem rastreador"',
   996:'Organização da comunidade, não é código',999:'Processo do dono (revisão trimestral)',1000:'Regra de triagem, aplicada a todos os itens',948:'Evento da comunidade, organizado no Discord',949:'Agenda da comunidade, organizada no Discord'}
for n,e in D.items():S[n]=('Descartado',e)
# Itens G: decididos em 05/12/2026 (ver docs/decisoes-G.md)
GD={945:('Já feito','Regra mantida: nenhum webhook no navegador'),451:('Descartado','Substituído por Copiar para o Discord (bm-v34), sem segredo nem servidor'),
 941:('Descartado','Fórum de erros do Discord é o fluxo; formulário aberto traria spam ao canal'),963:('Descartado','Depende do 941'),
 610:('Descartado','Substituído pela próxima sessão no fuso de cada jogador (bm-v33) e pelos Eventos do Discord'),838:('Descartado','Exige bot e token; Eventos do Discord cobrem'),
 687:('Descartado','Exige hospedagem e token; reavaliar se a comunidade pedir'),688:('Descartado','Exige bot; o link público da ficha já mostra o resumo'),
 671:('Descartado','Campanha já acompanha as fichas ao vivo dentro da cota gratuita'),711:('Descartado','Custo alto e novas regras de acesso entre campanhas'),
 832:('Descartado','Risco de perder o Diário com senha esquecida (regra de nunca perder dado)')}
for n,v in GD.items():S[n]=v

os.makedirs(os.path.dirname(OUT),exist_ok=True)
with open(OUT,'w',newline='',encoding='utf8') as f:
  w=csv.writer(f);w.writerow(['Nº','Item (resumo)','Área','Subárea','Estado','Onda','Evidência / motivo'])
  for n,txt,sec,sub in items:
    st,ev=S.get(n,('A fazer',''));w.writerow([n,txt,sec,sub,st,'' if st.startswith(('Feito','Já','Descartado')) else onda(n),ev])
from collections import Counter
c=Counter(v[0] for v in S.values());c['A fazer']=1000-sum(c.values())
print(dict(c))
