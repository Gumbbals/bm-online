# B&M Online: histórico de versões

Cada versão corresponde ao nome do cache do service worker (`www/sw.js`). As novidades para jogadores ficam em `#/novidades` (lista `NEWS` em `www/js/eng.js`).

## bm-v162 (2026-12-30)

- Dom Sobrenatural (Livro de Regras, Cap. 3), revisão completa na ficha e na criação guiada:
  - sucesso automático em rolagem simples do atributo escolhido, dificuldade 4 ou menor (não vale em oposta, estendida, confronto ou alvo com cobertura), com “Rolar mesmo assim”;
  - trocar o atributo ou remover a vantagem devolve o 6º ponto de criação; antes ele ficava, sem custo;
  - a vantagem sai da lista depois de escolhida e fichas com ela repetida ficam com uma só; seletor de atributo na própria vantagem;
  - teto: 6 ou o teto geral da Sequência, o maior (antes somava os dois); o Aumento de Valor de Atributo para em 10 (antes chegava a 11);
  - aviso para 6 pontos de criação sem a vantagem; o + de criação não derruba mais o nível comprado com XP.
- `build/t_v179.py`.

## bm-v161 (2026-12-29)

- Apoio: o Ko-fi (ko-fi.com/arthuroluckys) substitui o Apoia.se nos botões do topo, rodapé, início e Apoiadores; aviso de que o link antigo continua valendo. LivePix segue só na interface em português.
- Convite do Discord em bm-online-invitation.web.app/discord, com página, prévia e imagem em inglês; os endereços antigos seguem funcionando.

## bm-v160 (2026-12-10)

- Ficha e criação guiada: botões “pontos” (+/−) de criação em cada atributo, contando nos 7 / 5 / 3 do grupo (até 5, ou 6 no Dom Sobrenatural); o “extra” ganhou dica e aviso de que não conta nos grupos. Relato de Kajmil (fórum Errors & Suggestions): ele distribuía pelo “extra” e o grupo ficava em 0/7, acusando os 15 pontos livres.
- `build/t_v178.py`.

## bm-v159 (2026-12-08)

- Ficha: os dez Caminhos não padrão do Volume IV, gerados do próprio livro (`build/gen_nsd.py` → `sheet/src/data/NSD.js` e `ABL.js`, com as traduções PT).
  - Habilidades da Dádiva, da Sequência 9 até a da Dádiva, ao lado das da característica (Cap. 15); Espiritualidade e Integridade pelo maior valor.
  - Forma de Criatura Mítica com os perfis, Qualidades e Fardos das Tabelas 4.4 e 4.5; Semelhança +1 na primeira vez na forma de cada Caminho.
- A Quimera (Volume IV, Cap. 4): dificuldade 8, 1 sucesso por forma, 5 de Espiritualidade; Dados Míticos somados até 5 por parada; Caixas Míticas em camadas (a de fora à escolha); Golpe Quimérico; corpos em disputa (exceto vizinhos da Tabela 15.1); cena, manutenção e reversão pelo número de formas (308).
- `build/t_v177.py`.

## bm-v158 (2026-12-07)

- Criar campanha já com nível de partida, Caminhos permitidos e idioma, passados ao convite (`cnew.js`) (601).
- QR no canto das fichas impressas (`vendor/qr.js`, qrcode-generator, MIT; creditado em Créditos) (201).
- Ficha: “Cena completa na forma” (+1 Ponto de Transgressão, Livro de Regras, Cap. 5) (306); retirada da Dádiva pelo Doador com confirmação (Volume IV, Cap. 3) (319).
- Triagem: todos os 1000 itens com destino.
- `build/t_v176.py`.

## bm-v157 (2026-12-07)

- Pergunta de satisfação opcional e uma vez só (`sat.js`, regra `diag` aceita `k: 'sat'` e `n` de 1 a 5) (997).
- Termos do Glossário essencial com definição nas páginas de regras (578).
- Rolagem rápida da ficha sem redesenho prévio: 352 → 128 ms com CPU 4× mais lenta (877).
- `build/t_v175.py`.

## bm-v156 (2026-12-07)

- Cópias na nuvem das 10 últimas versões de cada ficha e restauração como ficha nova (`bk.js`, `#/copias/<ficha>`) (762, 763).
- Ameaças: Integridade pelo método dos blocos (Livro de Regras, cap. 10) ao marcar a Sequência, com opção de desligar (648).
- Histórico de mudanças de cada Caminho a partir das Erratas (588); aviso na ficha quando o Caminho foi revisado depois da última edição (`rv.js`) (235).
- Guia de estilo interno em `#/estilo` (929).
- Triagem: 55 itens fechados com motivo (já feitos ou sem fonte nos livros/dados).
- `build/t_v174.py`.

## bm-v155 (2026-12-07)

- **Correção crítica:** quem chegava pelo início e tocava em Entrar via “o login não está configurado neste site” enquanto o Firebase ainda carregava (só baixa quando precisa). A página Entrar agora espera a conta carregar; se o Firebase não carregar (internet, bloqueador), explica e oferece tentar de novo. O estado de login não prende mais o site se demorar (8 s).
- Selos opcionais no perfil público (`data/selos.json`) (753, 754).
- Endereço antigo: 301 das páginas públicas para o novo (976).
- `build/t_v173.py`.

## bm-v154 (2026-12-07)

- Perfil público: símbolo de Caminho como avatar e campanhas em que joga, se a pessoa marcar (744).
- Galeria da campanha com crédito obrigatório e retratos de NPC (`gal.js`) (668, 655); lista de itens e Artefatos revelados (`rev`) (537).
- Mapa da campanha com marcadores (`map.js`) (659).
- `build/t_v171.py`, `build/t_v172.py`.

## bm-v153 (2026-12-07)

- Sessão zero guiada e registro de consentimento, privados entre jogador e Mestre (`s0.js`, `addS0`) (695, 699).
- Notas pessoais e destaques no compêndio, nas regras e nos guias; `#/notas` (`notes.js`, `getMetaDoc`/`setMetaDoc`) (572, 573).
- Triagem: 27 itens descartados por depender do texto corrido dos Volumes I e II, de versões antigas das habilidades ou de marcações que os dados não trazem.
- `build/t_v169.py`, `build/t_v170.py`.

## bm-v152 (2026-12-07)

- Pedir rolagem: escolher “Todos” ou um jogador só (`req.to`, `req.tn`); os outros veem para quem é, sem o botão de rolar (pedido do dono).
- Exportar e importar campanha em JSON (`xcamp.js`, `getCampaign`, `listJournal`) (669, 670).
- Guia “Seu primeiro Mestre” com o Cenário 1 do Livro de Regras (954).
- `build/t_v168.py`.

## bm-v151 (2026-12-07)

- Ameaças: Sequência de cada ameaça (`sq`) e orçamento do encontro pelo Livro de Regras, cap. 10, Calibrando a dificuldade (652).
- Ações declaradas antes da rolagem enquanto a ordem de iniciativa está à mostra (`act.js`, `members.<uid>.act`) (681).
- `build/t_v167.py`.

## bm-v150 (2026-12-07)

- Excluir a campanha apaga também rolagens, diário, notas, pedidos e registro; o jogador vê um aviso até dispensar (`dismissGone`) (833).
- Registro de mudanças da campanha, só para o Mestre (`clog.js`, `campaigns/{c}/log`) (729).
- Relatórios anônimos de erro e desempenho, desligados por padrão, em Conta (`tel.js`, coleção `diag`); Privacidade atualizada (985, 879).
- Painel do Mestre conferido em tablet (723).
- Regras do Firestore: `log` e `diag` (precisam ser publicadas no console).
- `build/t_v165.py`, `build/t_v166.py`.

## bm-v149 (2026-12-07)

- Ficha aberta sozinha no celular: abas numa barra no rodapé (`theme.css`, fora de `bm-embed`, `bm-auto` e `bm-wiz`) (891).
- Cartas dos Caminhos: filtro por perfil e atributo primário (483).
- Triagem: 6 itens descartados por depender de campos que os Volumes não trazem.
- `build/t_v164.py`.

## bm-v148 (2026-12-07)

- Início: imagens de destaque carregam só perto da tela; primeira visita com 461 KB comprimidos (862).
- `data/sym.json` com coordenadas relativas e uma casa decimal: 204 → 115 KB (866).
- `build/t_v163.py`: tempo até a ficha responder (`perf-ficha.json`) e capturas de 15 rotas nos dois idiomas, guardados como artefato do CI (409, 930).

## bm-v147 (2026-12-07)

- Uso offline neste aparelho em Conta e `#/versao`: tamanho da cópia, Caminhos para guardar e limpar só o cache (`off.js`) (884, 885).
- Ordem de iniciativa para o OBS com fundo transparente, `#/obs/<campanha>` (`obs.js`) (690).
- Endereços legíveis `#/caminhos/<nome>/sequencia-N` (973).
- Triagem: 27 itens descartados com motivo (homebrews sem conteúdo no repositório, páginas de PDF que os dados não trazem, itens que dependem do 711).
- `build/t_v162.py`.

## bm-v146 (2026-12-07)

- Mesa ao vivo: imagem de cena com crédito (`sceneImg`, `sceneCr`, `okImg`) (675); documento agendado para a próxima sessão (`handNext`, `att.js`) (708); fila de avanços pendentes (`advq` em `give.js`, `advOk`) (707).
- `build/t_v161.py`.

## bm-v145 (2026-12-07)

- Ficha: tour opcional de 5 passos, só por convite (`stour`, `bm-stour`) (848).

## bm-v144 (2026-12-07)

- Treino de regras: tutorial interativo de um teste (`tut` em `quiz.js`) (951).
- `build/t_v160.py`.

## bm-v143 (2026-12-07)

- Preferências da conta em qualquer aparelho (`www/js/prefs.js`, `getPrefs`/`setPrefs`) (752); compêndio avisa texto ainda sem tradução (782); trilha de leitura por papel (958).
- `build/t_v159.py`.

## bm-v142 (2026-12-07)

- Imprimir várias fichas da campanha (`www/js/prt.js`, rota `#/imprimir`, modo `autoH` da ficha embutida) (205).

## bm-v141 (2026-12-07)

- Linha de aviso quando a nuvem não responde com a internet ligada (`bm-cloud-down` e `bm-cloud-up`, `#cdown`) (851).
- Duas fichas lado a lado para o Mestre (`www/js/side.js`, rota `#/lado`) (215).
- `build/t_v158.py`.

## bm-v140 (2026-12-07)

- Ficha: aviso do custo da troca de Caminho em jogo (93). Criação guiada: glossário inline do Livro de Regras (`www/js/gls.js`) (107).
- `build/t_v157.py`.

## bm-v139 (2026-12-07)

- Conta: excluir a conta (`deleteAccount` e `isPw` em `store.js`, `www/js/acct.js`, que também recebeu o painel de fichas da conta que estava em `app.js`) (749).
- `www/vendor/firebase.js` reconstruído a partir de `build/fb-entry.js` (firebase 10.12.2, esbuild 0.21.5) com `deleteUser`, `reauthenticateWithPopup`, `reauthenticateWithCredential` e `EmailAuthProvider`.
- `build/t_v156.py`.

## bm-v138 (2026-12-07)

- Crédito sob a arte do Caminho e das ilustrações de estado vazio (`artCredit`) (484, 928); símbolo do Caminho em cada habilidade de quem tem mais de um (`pSym`) (320).

## bm-v137 (2026-12-07)

- Acessibilidade: descrição curta das 34 artes (`artAlt`, opção `desc` em `pathArt` e `sceneArt`) (821).
- `build/t_v155.py`.

## bm-v136 (2026-12-07)

- Compêndio e ficha: “[Adaptation: …]” separado do texto canônico, com selo (`adp` em `comp.js`, `ablTx` na ficha) (378, 249).
- `build/t_v154.py`.

## bm-v135 (2026-12-07)

- Ficha: inventário em grupos com arrastar (166); dar item a outro personagem da campanha (`giveItem` em `give.js`, `txIn` em `camp.js`, `bmGaveItem` na ponte) (167).
- `build/t_v153.py`.

## bm-v134 (2026-12-06)

- Ficha: retrato da Forma de Criatura Mítica (`S.picM`, `S.icoM`) (149); fórmulas de poção conhecidas (`S.kf`, `kfCard`) (161).
- `build/t_v152.py`.

## bm-v133 (2026-12-06)

- Campanha de exemplo (`www/js/demo.js`) (855, 727); one-shot com personagens prontos (`www/js/osh.js`, campo `oneshot`, `members.<uid>.pg`) (608).
- `build/t_v151.py`.

## bm-v132 (2026-12-06)

- Criação guiada: “Mestre definiu” (`www/js/wcfg.js`); o Mestre grava `cfg` (Nível e Caminhos) no convite pelo painel Convite (64).
- `build/t_v150.py`.

## bm-v131 (2026-12-06)

- Campanha: convite com validade, limite e aprovação (`www/js/inv.js`, `codes/{k}` com `exp`, `max`, `ap`, `cn`), pedidos em `req/{uid}` (605, 606).
- **Regras novas do Firestore**: entrar exige convite válido (`canJoin`), pedidos de entrada e edição do convite pelo Mestre.
- Uso de dados da campanha numa linha, com aviso perto de 1 MB (734, 740).
- `build/t_v149.py`.

## bm-v130 (2026-12-06)

- Campanha: wiki em `www/js/wiki.js`, com páginas só do Mestre em `gm/wiki` e “Revelar à mesa” (665).
- Diário da mesa (`www/js/tjr.js`, coleção `journal`); **regra nova do Firestore** (666). Diário da ficha compartilha uma entrada com a mesa (`jrshare`, `onShare`) (180).
- `build/t_v148.py`.

## bm-v129 (2026-12-06)

- Ficha, rolador: resultado grande e centralizado, dados em `details.rdet` (`bm-rdet` no aparelho) (447); símbolo do Caminho na rolagem de Sequência (`rSym`) (449).
- `build/t_v147.py`.

## bm-v128 (2026-12-06)

- Campanha: o Mestre anula rolagem com motivo (`vd`, `voidRoll`); **regra nova do Firestore** em `www/firestore.rules` (454).
- Registro de rolagens paginado (`olderRolls`, 60 por vez) (732); guarda contra consultas que exigiriam índice composto (738).
- Esqueleto de carregamento nas listas, só CSS (916).
- `build/t_v146.py`.

## bm-v127 (2026-12-06)

- Criação guiada: Desfazer no passo de Atributos (`bmUndo` na ponte) (83).
- Compêndio: data da última revisão de cada Caminho (`rev`, `docs/cam-rev.json`, `split_caminhos.py` agora no `release.sh`) (497).
- Página “Sem conexão” (`offHTML` em `util.js`) e service worker sem `/__/` (889, 890); separador de milhar (778).
- `build/t_v145.py`.

## bm-v126 (2026-12-06)

- Central de notificações das campanhas (`www/js/notif.js`, `bm-ntf` no aparelho) (836, 837, 839, 840, 842, 843, 844, 845).
- `build/t_v144.py`.

## bm-v125 (2026-12-06)

- Artefatos: calculadora de risco de uso (`riskH`, `riskGo` em `art.js`) (535).

## bm-v124 (2026-12-06)

- Compêndio: Volume III, capítulos de regras (`www/data/v3/`, aba `vol3`, `build/rb_to_site.py ... v3`).
- Gerador: criar Artefato Selado com Grau e Limpeza da Selagem do Volume III, e mandar para a ficha (526, 527).

## bm-v123 (2026-12-06)

- Campanhas recrutando: vitrine pública (`www/js/rec.js`, rota `#/recrutamento`, coleção `recruit/{c}`) com painel do Mestre (611, 716, 717, 835, 944).
- **Regras do Firestore mudaram** (`match /recruit/{c}`): colar `www/firestore.rules` no console do Firebase.
- `build/t_v143.py`; testes de regras novos em `build/rules_test/test.mjs`.

## bm-v122 (2026-12-06)

- Campanha: ficha validada pelo Mestre com data (`valid` na campanha) (224).

## bm-v121 (2026-12-06)

- Rastreador: fichas de NPC para imprimir em meio A4 (`#npcpr`, `body.prnpc`) (108, 250, 653).

## bm-v120 (2026-12-06)

- Ficha: versões automáticas a cada avanço, com comparação e restauração (`S.vers`, `verAdd`, `verDiff`) (145, 146).

## bm-v119 (2026-12-06)

- Aba Jogo: ordem dos cartões por ficha (`S.cord`, `cardOrder`) (213).

## bm-v118 (2026-12-06)

- Ficha: deslizar entre abas (893); campo em foco visível com o teclado aberto (902).

## bm-v117 (2026-12-06)

- Celular: barra inferior de 4 ícones (`#bnav`) no lugar do menu de três traços (30); `t_v86.py` passa a testar o menu em 800 px.
- `build/t_v142.py`.

## bm-v116 (2026-12-06)

- Próxima poção: ingredientes no inventário e “dá para preparar?” (160, 162).
- `make_ficha.py` tira os comentários de linha inteira do arquivo publicado (−13 KB).

## bm-v115 (2026-12-06)

- Selos de bônus/Defeito aplicáveis com um clique (353); ícones por tipo de item (170).

## bm-v114 (2026-12-06)

- Efeitos com duração em rodadas (`S.efd`, `efxTick`) (298, 336).
- Interruptor geral de automação de regras (`S.auto`, `autoCalc`, `autoFx`) (331).

## bm-v113 (2026-12-06)

- Diário: prévia com formatação mínima e @menções (`jrFmt`) (178, 184).
- Distúrbios em `data/drg.json`, baixados sob demanda (ficha de volta abaixo de 420 KB).

## bm-v112 (2026-12-06)

- Compêndio: aba Livro de Regras (`www/js/rb.js`, `www/data/rb/`, `build/rb_to_site.py`), com seções linkáveis, exemplos recolhidos e busca no capítulo (506, 534, 910).
- Busca global com as seções do Livro de Regras (`g` em `busca.json`).
- `build/t_v141.py`.

## bm-v111 (2026-12-06)

- Ficha: ajuste manual com motivo para Integridade e Espiritualidade máxima (`S.ovr`), selo amarelo (143, 144).
- `build/t_v140.py`.

## bm-v110 (2026-12-06)

- Ficha entra no modo Combate quando o Mestre mostra a iniciativa (`bmCombat`) (679).
- Campanha: quem está online (`members.<uid>.on`, `gmOn`), com teste de regras (672).

## bm-v109 (2026-12-06)

- Campanha: esconder o degrau da Escada dos jogadores (`hideR`, `bmHideR` em `build/bridge.js`) (698).
- Dádiva: lembrete de Linhas e Véus do Volume IV (696).
- Triagem: itens de desempenho já atendidos conferidos (401, 402, 403, 408, 874).
- Orçamento de `camp.js` 48 KB.

## bm-v108 (2026-12-06)

- Ficha: marca d’água do Caminho (desligável), retrato com moldura e símbolo, campo de marcas físicas (138, 148, 212).
- `build/t_v139.py`.

## bm-v107 (2026-12-06)

- Rastreador: ameaças do Volume IV (Tabela 17.1) com um clique, atrás de Conteúdo avançado (`thr.js`) (618, 641).

## bm-v106 (2026-12-06)

- Campanha: Copiar como modelo (`copyCamp` em `give.js`) (607).

## bm-v105 (2026-12-06)

- Entrar/criar conta: erro por campo, ligado e anunciado; e-mail mantido (818, 926, 939).
- Âncoras internas com rolagem suave respeitando “reduzir movimento” (938).

## bm-v104 (2026-12-06)

- Perfil e Conta com abas (`pacTabs`, `app.js`) (43).
- Compêndio: aba Por livro (`books`, `comp.js`) (31).
- `build/t_v138.py`.

## bm-v103 (2026-12-06)

- Distúrbios do livro com efeito e cura (`DRG`, EN e PT dos dois Livros de Regras) (324).
- Autoridade: supressão e conflito de Autoridades (310).
- Ficha com patamar desconhecido volta para Sequência Baixa em vez de quebrar.

## bm-v102 (2026-12-06)

- Forma Mítica: Proficiência Mítica nas Habilidades-assinatura (`MYS`) e Transbordo com dados que explodem (307, 342).
- Fabricar item místico (Cap. 7) com parcelas de Espiritualidade (156, 312).
- `build/t_v137.py`; orçamento de `ficha.html` 420 KB e `i18n-ui.json` 320 KB (regras novas da ficha).

## bm-v101 (2026-12-06)

- Rolador: efeitos múltiplos e conjuntivos (Cap. 5), Sequências Vantajosas (Cap. 8) (302, 303, 340).
- Cartão do olhar das Divindades Exteriores (Cap. 6) (328, 329).
- Descansos registram a cura por tipo de dano (266).
- Regras conferidas no Livro de Regras do Drive (`1pTejc57…`).
- `build/t_v136.py`.

## bm-v100 (2026-12-06)

- Ficha: Vantagem Dádiva Não Padrão (Volume IV, Cap. 3) com custo, Semelhança inicial, condição e trava de Determinação; trilha de Semelhança 0–10 na aba Jogo/Mente com os degraus da Tabela 3.2 e selo de Receptor (95, 132, 133, 354, 548).
- Compêndio, Volume IV: calculadora do ritual de Dádiva, trilha interativa e seletor de pontos, lendo as próprias tabelas (543, 544).
- Artefato Selado do compêndio vai ao cartão de Artefatos da ficha; Defeito destacado; item místico sem espaço (174, 197).
- Criação guiada: Atributos e Habilidades citados pelos poderes 9–7; explicação de Espiritualidade e Integridade (79, 81, 106).
- `build/t_v134.py`, `build/t_v135.py`.

## bm-v99 (2026-12-06)

- Busca global: Artefatos (`r` em `busca.json`, `build/make_search.py`) e as fichas da pessoa (23).
- Página Parceiros (`#/parceiros`, `info.js`) (37, 950).

## bm-v98 (2026-12-06)

- Compêndio: aba Não padrão (`www/js/np.js`, `www/data/np-{en,pt}.json` gerados por `build/vol4_to_np.py` a partir do Volume IV no Drive), atrás de `bm-adv` (94, 512, 541, 542, 545–547, 549–555).
- `build/t_v133.py`.

## bm-v97 (2026-12-06)

- Compêndio: aba Artefatos (`www/js/art.js`, carregado sob demanda; `www/data/art-{en,pt}.json` gerados por `build/vol3_to_art.py` a partir do Volume III no Drive) (521–525, 529, 530, 532, 533, 536, 538–540).
- `build/t_v132.py`.

## bm-v96 (2026-12-06)

- Ficha: modo turno no Combate (`turnH`, `S._tu`) (279); lápide (`S.rip`, ações `rip`/`dorip`, `.ripc`) (218).
- Site: tempo de leitura nos guias (`.rtime`) (576).
- `build/t_v131.py`; `t_v117.py` confere o modo turno.

## bm-v95 (2026-12-06)

- Ficha, Imprimir: “Ficha em branco” (`S._pblank`, `printBlank`) (194).
- `build/qa_abilities.py` e `docs/qa-habilidades.md` (585, 586).
- `build/rules_test/test.mjs`: o “estranho” dos testes novos é `mallory` (a `alice` entra na campanha num teste anterior); o job `rules` do bm-v94 falhou por isso e segurou a publicação.
- `build/t_v130.py`.

## bm-v94 (2026-12-06)

- Regras do Firestore (precisam ser coladas no console): subcoleções `secret` (rolagens secretas: autor e Mestre), `xcard` (Cartão X sem uid: só o Mestre lê) e `asks` (perguntas e ações de interlúdio: autor e Mestre; só o Mestre responde). Testes novos em `build/rules_test/test.mjs`.
- Campanha: área do Mestre com Cartão X, rolagens secretas e perguntas (`gmExtras`), área do jogador “Falar com o Mestre” e “Tocar no Cartão X” (`player`), em `give.js`; respostas ao pedido de rolagem passaram para `give.js` (orçamento do `camp.js`).
- Ficha: “Rolagem secreta” no rolador (`S._sec`, prefixo 🔒 no registro, enviado a `secret` por `app.js`); Mestre: “Secreta: só eu vejo” no rolador da campanha (390, 431, 453, 622, 692, 703, 704).
- CI: job `rules` (emulador, 737) antes da publicação; canal de pré-visualização em pull requests (984).
- `build/t_v129.py`.

## bm-v93 (2026-12-06)

- Site: tema Papel (`html.paper` em `www/css/tokens.css`, tokens claros incluindo `--p-*` e `--bm-*-rgb`) e botão Tema no rodapé (Noite, Papel, Sistema; `bm-theme`), aplicado antes do primeiro desenho em `index.html` (912, 913).
- Site: página Termos de uso (`#/termos`, `info.js`) (791); `auth.languageCode` no e-mail de recuperação (790).
- `build/t_v128.py` (contraste do axe nos dois temas).

## bm-v92 (2026-12-06)

- Ficha: selo “máx. N” com o motivo da trava em Misticismo, Ocultismo e Cosmologia (82); “O que você bebeu” no Avanço (102); descrição das Vantagens e Defeitos no `title` das opções (98).
- `build/t_v127.py` (seis abas em 360 e 1280 px, 980); `build/changelog_draft.py` (987).

## bm-v91 (2026-12-06)

- Campanha: entregas do Mestre (`give[uid]` na campanha; `www/js/give.js`, carregado só para o Mestre); a ficha mostra “Do Mestre” com Aceitar/Recusar (`giveH`, `applyGive`, `S.gotG`; `bmGive` em `build/bridge.js`) (382, 383, 391, 392, 625, 634, 635, 637, 344).
- Campanha: “Montar o resumo pelo registro” no recapitulado (`recap` em `give.js`) (632, 633).
- `build/t_v126.py`.

## bm-v90 (2026-12-06)

- Ficha, rolador: “Rolar de novo” (`roll.last`, ação `reroll`) (428) e regra de casa do 1 (`S.h1`) (467).
- Campanha: respostas ao pedido de rolagem lado a lado para o Mestre (`rqRes`, `.rqgrid`) (432).
- Campanha: trava da Construção durante a sessão (`lockB` na campanha → `bmGmLock` em `build/bridge.js` → `window.BM_gmLock`) (388).
- `build/t_v124.py`, `t_v125.py`; `t_v114.py` confere as respostas.

## bm-v89 (2026-12-06)

- Ficha: nome honorífico (`S.hon`, `authCard`) da Sequência 3 em diante (141).
- Ficha: o diálogo de beber mostra o que muda (Integridade, Espiritualidade, habilidades da Sequência) (124).
- `build/t_v123.py`: os 22 Caminhos, Sequência 9 à 0, com Integridade e Espiritualidade conferidas contra `data/cam/*.json` e tetos que não diminuem (241, 242, 243).

## bm-v88 (2026-12-06)

- Criação guiada: o Próximo só barra com erro de regra do passo atual e abre a lista de pendências (66); aviso de Vantagens e Defeitos opcionais (67); “Por que este Caminho?” (`why`) vira a primeira entrada do Diário ao criar (113).
- Ficha, Construção: “Paradas comuns agora” no cartão de Habilidades (84).
- `build/t_c6b.py` sobe a Determinação até a Sequência antes de avançar. `build/t_v122.py`.

## bm-v87 (2026-12-06)

- Ficha: condições físicas do cap. 8 em `mods()` (Caído, Imobilizado, Cego) e Paralisado bloqueando `roll`/`seqroll` (350).
- Ficha: lembrete da cura de dano Agravado (cap. 2) na Integridade (349).
- Ficha: beber com a digestão incompleta pede a permissão do Mestre (`#d_gm`) (345); testes que bebem (`t_v41`, `t_nxp`, `t_v111`, `audit/flows.py`) marcam a permissão.
- Ficha: selos de dados por situação também para Vantagens e Defeitos (`bonuses`, `ADV`), negativos em vermelho (352).
- Ficha: a explicação dos selos em PT redesenha quando chegam os textos longos traduzidos (evento `bm-trlong` em `build/make_ficha.py`), em vez de esperar com `setInterval`.
- `build/t_v120.py`, `t_v121.py`.

## bm-v86 (2026-12-06)

- Ficha, aba Jogo: modos de cena em Rolagens rápidas (`S._qm`, `QM`): Combate (Destreza + Iniciativa, Briga, Armas Brancas, Armas de Fogo, Esquiva, Percepção + Iniciativa), Exploração, Social; o Combate esconde Interlúdio e Avanço (284, 285, 286, 439).
- Ficha: ações em combate do cap. 8 (`CACT`) e proteção do alvo no rolador (`CVR`, `S._cv`): cobertura soma na dificuldade, camuflagem rola um d10 à parte; Mirar +2 dados no próximo ataque (`S._aim`) (277, 278).
- Ficha: dificuldade da rolagem de Sequência pela tabela do cap. 5 (`SQD`, `S._sqd`) (339, 466).
- Ficha: gastar Determinação no rolador não apaga mais o resultado da rolagem (o `render()` depois da rolagem trocava o `#out`).
- Site: barra da ficha na nuvem mostra data e aparelho da última sincronização (`devName`, campo `dev`) (761).
- `build/t_v117.py`, `t_v118.py`, `t_v119.py`.

## bm-v85 (2026-12-06)

- Campanha: enquetes entre jogadores (`store.addPoll`, documento `rolls` com `kind:'poll'`, voto pela reação do próprio jogador) para data da próxima sessão e próximo destino (667, 701).
- Campanha: pedido de rolagem do Mestre (`req` no documento da campanha) para um ou todos, com parada sugerida; o botão na mesa ao vivo abre a ficha embutida e rola por `bmRoll` (`build/bridge.js`) (389, 621).
- Ficha, Construção: atributos com dez pontos (`attrDots`), bônus de Sequência e teto marcados na barra, pontos acima do máximo de criação desativados (122); no celular o subtítulo dos cartões vai para a linha de baixo.
- Ficha: dados de bônus por situação (`bonuses`): “+Nd on/to <nomes> rolls/tests” lido do texto das habilidades já obtidas, em todos os Caminhos e trechos de Permutabilidade, só quando todos os nomes são atributos ou habilidades válidos; selo “+Nd” com explicação ao passar o mouse ou focar (frase traduzida em PT), fixa no rodapé no celular. Corrige a falta de `ablNeed` (os textos das habilidades carregam sob demanda).
- `build/t_v113.py`, `t_v114.py`, `t_v115.py`, `t_v116.py`.

## bm-v84 (2026-12-06)

- Ficha, aba Imprimir: cartões das habilidades da Sequência atual (`S._pcards`, `.pcard` 63 × 88 mm na impressão, texto a 9 pt e altura que cresce para não cortar) e “Só os cartões” (`S._ponly`) (195, 196).
- Roteiro: o `fetch` do `roadmap.json` tenta de novo uma vez; `t_v81.py` espera as linhas da tabela, não a barra de leitura.
- `build/t_v112.py`.

## bm-v83 (2026-12-06)

- Singular e plural certos nas contagens que ainda falhavam: fichas importadas/exportadas, sessões antigas da presença e membros do Discord (777).
- Ficha: prévia `.nxpv` com os nomes das habilidades das duas próximas Sequências do Caminho atual, fechada por padrão e sem o texto completo (374, 375). Teste em `t_v111.py`.

## bm-v82 (2026-12-06)

- Ficha: entradas automáticas no Diário (`auto:1`) ao beber a poção (`doDrink`) e ao descer na Escada (`rungLog`), traduzidas com `BM_tr` no idioma da ficha; na primeira pintura, a entrada da Escada é traduzida assim que a tradução carrega, se não foi editada (177).
- `build/t_v111.py`.

## bm-v81 (2026-12-06)

- Acessibilidade: “Alto contraste” (`html.hc`, `bm-hc`) (814) e “Fonte de leitura fácil” com Atkinson Hyperlegible hospedada no site (`fonts/atkinson-*.woff2`, licença OFL em `fonts/ATKINSON-OFL.txt`; `html.easyf`, `bm-easyf`) (815); aplicados antes de desenhar a página, sem piscar. Tecla G abre o glossário fora de campos de texto (858). Página de Acessibilidade atualizada.
- `build/t_v110.py`.

## bm-v80 (2026-12-06)

- Ficha: cada aba é calculada dentro de `try`; se falhar, só ela mostra o aviso com o erro, e as outras seguem (411). `fromRaw()` limpa listas com entradas vazias e campos de tipo errado, que derrubavam a ficha inteira (`inv:[null]`, `attr:null`, `bg:'x'`…).
- Ficha: desfazer/refazer da ficha inteira com 20 estados (`UND`/`RED`, Ctrl+Z, Ctrl+Y, botão Desfazer) (209); “Travar construção” `S._lock` desliga os campos da aba Construção (210); indicador “Salvo há N s” `#svst` (208); idioma da impressão `#ppl` troca, imprime e volta (203).
- `bm-test-fail` (só testes) força a falha de uma aba. `build/t_v109.py`.

## bm-v79 (2026-12-06)

- Rastreador do Mestre: marcar ameaças e aplicar dano/cura em grupo (619); efeito com rodadas `ef`/`er` que conta a cada rodada nova e some com aviso (620); Desfazer com histórico de 30 passos (728); atalhos N, P e Ctrl+Z fora de campos de texto (722). No celular, o nome da ameaça ocupa a linha inteira em vez de ficar com duas letras.
- O rastreador saiu do `camp.js` para `thr.js`, carregado só para o Mestre (o `camp.js` tinha passado do orçamento de peso).
- `build/t_v108.py`.

## bm-v78 (2026-12-06)

- Campanhas: `plan.js`, “Planejamento do Mestre” em `campaigns/{c}/gm/plan` (só o Mestre, regra atual): cenas com estado (624), pistas com quem sabe (660), fios soltos (661), artefatos com quem está (662), dívidas e favores (663), lugares (656), organizações com relação (658), linha do tempo ordenada pela data do jogo (657), NPCs com comportamento em uma linha, tags e contador de aparições (643, 644, 645), Pontos de Transgressão com motivo e soma por jogador (636). Busca em todas as listas. `store.getGm`/`setGm`.
- `build/t_v107.py`.

## bm-v77 (2026-12-06)

- Campanhas: total de sessões `A.n` da presença espelhado em `sessN` e mostrado como “Sessão nº” (398); NPC “Oculto dos jogadores” fora da ordem publicada (654); “Pausar a mesa” congela a vez e aparece para todos (682); “É a sua vez” quando a ficha ligada é a da vez, na campanha e na ficha (680); botão “Estou pronto para a sessão” no registro da mesa, com a regra atual (393).
- Já existiam: rolagem da ficha ligada vai sozinha para o registro da campanha (381); registro da sessão em ordem, com exportação em texto (673).
- `t_v84.py` sem depender do tour aparecer antes do clique. `build/t_v106.py`.

## bm-v76 (2026-12-06)

- Peso: as Novidades além das 20 mais recentes saíram do `eng.js` (111 KB → 71 KB) para `data/news-old.json`, carregado só na página Novidades e guardado no pré-cache. `check_news.js` confere as duas partes. Orçamento do `camp.js` passa a 44 KB (cresceu com a mesa ao vivo).
- `release.sh`: o portão do `t_data.py` no modo rápido não barrava falhas (o `grep -q` saía cedo e o `pipefail` engolia o resultado); agora guarda a saída e para se houver `FAIL`.

## bm-v75 (2026-12-06)

- Campanhas, “Mesa ao vivo” (`liveH`, `okMusic` em `camp.js`): cena atual `scene` (385), regras da casa `house` com selo (603), música por link `music` só de YouTube/Spotify, sem tocar nada na página (678), documento `hand`/`handT` revelado por `handOn` em papel envelhecido (626, 627). Aparece na campanha e na ficha ligada (`campNote`). Tudo no documento da campanha, que só o Mestre escreve: regras do Firestore sem mudança.
- Rastreador de iniciativa do Mestre: “Mostrar a ordem aos jogadores” espelha só nomes, iniciativa, rodada e vez no campo `ord` da campanha; dano e notas ficam no documento privado do Mestre (387, 677).
- `build/t_v105.py`.

## bm-v74 (2026-12-06)

- Redes sociais oficiais: `SOCIAL` e `socialRow()` em `util.js`; linha “Siga o B&M” no rodapé (`.fsocial`) e no painel da comunidade da página inicial (`.hsocial`), um botão por rede, abrindo em outra aba com `rel="noopener me"`; também no mapa sem JavaScript. Pinterest e Reddit ficam de fora até o endereço público ser confirmado.
- CI: Actions atualizadas pelo Dependabot (setup-python 7, setup-node 7, cache 6). Teste do roteiro espera as 10 linhas em vez de contar logo depois do primeiro elemento (falha intermitente vista no PR do cache).
- `build/t_v104.py`.

## bm-v73 (2026-12-06)

- Novidades: as entradas do bm-v68 ao bm-v72 tinham os itens como `[PT, EN]` em vez de `[[PT, EN], ...]` e apareciam como letras soltas; corrigidas. As datas das Novidades e do CHANGELOG estavam adiantadas (até 10/12) e passaram à hora real do commit; quem guardou uma data adiantada como vista volta para a mais nova real. Guardas novas em `t_data.py` (`build/check_news.js`): formato, ordem e nenhuma data no futuro, também no CHANGELOG.
- Ficha no celular (≤ 700 px): botão “Opções” guarda Números grandes, Botões grandes, Regras e idioma; a faixa fixa caiu de ~240 para ~190 px.
- Ficha em PT: traduções que faltavam em armas (notas, alcance, tiros), Forma Mítica (estágios, linha de dados Míticos reescrita em partes), combate social, modificadores (Exaustão, Sobrecarga, Sustentando), “Nenhum dado.”, rolagens sem dados no registro e patamar sem poção. `i18n.js` traduz “rótulo (mod, mod)” por partes.
- `build/t_v103.py`.

## bm-v72 (2026-12-06)

- Ficha: `mods()` devolve `my` (dados da Forma Mítica); `roll()` marca esses dados com `.d.my` e uma linha `.myl` (427).
- Ficha e compêndio, interface PT: nome oficial em inglês ao lado da habilidade (`.oname`), opcional e compartilhado entre os dois (`bm-ennames`, classe `ennm`) (787).
- Correção: os grupos Novas/Aprimoramentos usam `h3` (ou `h4` com vários Caminhos), para não pular nível de título (pego pela suíte completa local, `t_v90.py`).
- `build/t_v102.py`.

## bm-v71 (2026-12-06)

- Ficha, Combate: munição da arma de fogo no item do inventário (`am`, `amx`), ligada por `S._ammo` (desligada por padrão); Ataque gasta 1 e recusa sem munição; botões −1 e Recarregar (153, 282, 335).
- Site: a dica da ficha recém-criada ganhou “Compartilhar ficha” (quando há `#pub`) e “Enviar ao Mestre (entrar numa campanha)” lado a lado (120).
- Ficha, aba Imprimir: o bloco do botão de impressão usava `noprint` junto de `u-flex`, e o `u-flex` vencia; agora o `noprint` envolve o bloco e nada dele sai no papel (pego pelo `t_v72.py` no CI do bm-v70).
- `build/t_v101.py`.

## bm-v70 (2026-12-06)

- Ficha, habilidades da Sequência: grupos “Habilidades novas” e “Aprimoramentos” (`.abgrp`) (291); “Visão curta” (`bm-absum`, classe `absum`) recorta o texto em 3 linhas só com CSS, para a tradução continuar achando o texto inteiro; clique ou Enter abre (296, 380).
- Dinheiro inicial em libras, sólidos e pence com a conversão já existia na aba Equipamento (101).
- `build/t_v100.py`.

## bm-v69 (2026-12-06)

- Ficha: condições ativas, Exaustão, Envenenado e Doente como etiquetas em `#vit` (364); botão “Botões grandes” (`bm-bigb`, classe `bigb`, 48 px) para tablet (362); papel A4 ou Carta na aba Imprimir (`bm-paper`, `<style id="pgsz">`) (192); cor da ficha `S.tint` só nos detalhes (nome, faixa e títulos) (211).
- CLS medido abaixo de 0,1 em 390 e 1280 px nas páginas principais e guardado em teste (876). Imagens já tinham `width`/`height` e `loading="lazy"` (871, 872).
- `build/t_v99.py`.

## bm-v68 (2026-12-06)

- Ficha, rolador: linha `.fml` com a conta da parada (itens 450 e 464); teste oposto `S._ro` com resultado líquido (275, 429); teste estendido `S._xon`/`S._xg`/`S._xa` com meta e recomeço (276, 430). Empate e Falha Catastrófica no estendido ficam com o Narrador.
- Ficha, combate: `S._rx` “Reação gasta nesta rodada” e botão “Nova rodada” (280).
- Ficha: `save()` deixa de falhar calado; `#szw` avisa quando o navegador recusa salvar e quando a ficha passa de 1 milhão de caracteres (416).
- Busca (Ctrl+K): conferido que o texto das habilidades acha tipo de dano e condição (568). O servidor de teste (`build/audit/serve.js`) passou a comprimir com brotli 5 e guardar o resultado: o `caminhos.json` levava ~10 s por pedido e atrasava os testes.
- `.github/dependabot.yml` para as Actions (967).
- `build/t_v98.py`.

## bm-v67 (2026-12-06)

- Ficha: `S.svis` liga e desliga a Visão Espiritual (registro e indicador no botão e em `#vit`); sem custo automático, que fica com a regra da habilidade.
- `build/t_v97.py`.

## bm-v66 (2026-12-06)

- Compêndio: `.sqbar` (seletor de Caminho e Sequências) fixa sob o topo em telas a partir de 900×600; no modo leitura, no topo da página.
- `build/t_v96.py`.

## bm-v65 (2026-12-06)

- Ficha, Construção: linha "Gastos" com `D().spent` por categoria e `disR` (Defeitos, até 7), a mesma conta do selo "Customização restante".
- `build/t_v95.py`.

## bm-v64 (2026-12-06)

- Ficha: `S.sst` conta rolagens, sucessos e Falhas Catastróficas da sessão; `<details>` fechado no card da sessão, atualizado ao abrir; zera no Interlúdio.
- Ficha: "Vibrar ao rolar" (`bm-vib`, desligado por padrão, `navigator.vibrate(25)`).
- `build/t_v94.py`.

## bm-v63 (2026-12-06)

- Rodapé: versão dos livros (`LINKS.booksVer`) com link para as Erratas.
- `build/t_data.py`: toda imagem de `img/art` e `img/gal` precisa estar no índice da pasta, e todo retrato de Caminho em `ARTKEY` (créditos); arquivo sem registro barra o deploy.

## bm-v62 (2026-12-06)

- Campanha: `pcol(uid)` (FNV-1a com ângulo áureo) dá a cada jogador a mesma cor no registro de rolagens, nos membros e nas fichas do painel.
- Início: a seção "Hoje" só chama `eng.today` quando entra na tela (IntersectionObserver), poupando o Caminho do dia no primeiro carregamento do celular.
- `build/t_v92.py`.

## bm-v61 (2026-12-06)

- Início: `eng.newsSince()` e a linha "Desde sua última visita" (só para quem já viu alguma novidade); `homeContinue` passou a ser assíncrona.
- `site.css`: transições da interface e a entrada das páginas em até 200 ms; efeitos que a pessoa dispara (dados rolando, cartas, cerimônia de avanço) mantêm a duração própria e respeitam "reduzir movimento".
- `build/t_v91.py`.

## bm-v60 (2026-12-06)

- Títulos: cartões de Guias como `h2`; ficha com `h1` visualmente escondido (`.vh`); axe `heading-order` e `page-has-heading-one` sem violações nas rotas conferidas.
- Ficha, Construção: origem (`S.origin`: Loen, Intis, Feysac, Feynapotter, Lenburg, Masin, Segar, Arquipélago Rorsted, Continente Sul, outra) e exemplo de conceito no campo "Quem é".
- `build/t_v90.py`.

## bm-v59 (2026-12-06)

- Ficha, Construção: fé opcional (`S.faith`) com as sete igrejas ortodoxas (Deusa da Noite Eterna, Senhor das Tempestades, Deus do Vapor e Maquinário, Mãe Terra, Sol Ardente Eterno, Deus do Conhecimento e da Sabedoria, Deus do Combate) ou outra.
- Retrato: aviso de crédito para arte de terceiros.
- `build/t_v88.py`, `build/t_v89.py`.

## bm-v58 (2026-12-06)

- Menu: fecha ao tocar fora, com Esc e ao trocar de página.
- Botões só de ícone recebem `title` a partir do `aria-label` (observador único no `body`).
- Diário: contagem de palavras num `<details>` fechado.
- Publicação mais curta, mesmo portão: `release.sh` com `FAST=1 ONLY="..."` (dados e suítes ligadas à mudança), pacote do plano B só com `PACK=1`; `run_tests.py` com `BM_ONLY` e jobs pelo número de CPUs; CI com a suíte dividida em 4 máquinas (`BM_SHARD`, uma suíte por vez em cada uma, para não haver disputa de CPU), cache do Playwright e cancelamento do run antigo quando chega push novo. Detalhes em `DEPLOY.md`.
- `build/t_v53.py` sem espera fixa; `build/t_v86.py`, `build/t_v87.py`.

## bm-v57 (2026-12-06)

- Ficha: botão "Números grandes" (`bm-big`, classe `bigv`) amplia os títulos de Integridade, Espiritualidade e Determinação.
- `#/avancar`: guia de avanço em cinco passos (`info.js`), com link na página de Guias.
- Rodapé: "Desligar as dicas" (`bm-notips`, classe `notips` aplicada antes da primeira pintura) marca tour e tarô como vistos e esconde `.help`, `.hintro` e `.newtip`.
- Interlúdio: conta as Atuações registradas desde o último Interlúdio (`S._lint`) ou pergunta se o jogador atuou o papel.
- `build/audit/run_tests.py`: suítes em paralelo (`BM_JOBS`, padrão 3).
- `build/t_v83.py` a `build/t_v85.py`.

## bm-v56 (2026-12-06)

- Início: frase de apresentação (`home.intro`, também no pré-render do herói) com link para a nova pergunta "O que é um Beyonder?" (`faq.json`, chave `beyonder`).
- Livros: pastas da versão 1.2 por idioma (`LINKS.booksPT`, `LINKS.booksEN`) em Sobre e nas Perguntas frequentes.
- `#/acessibilidade` e `#/roteiro` (`www/js/info.js`); `build/make_roadmap.py` gera `data/roadmap.json` da triagem a cada release.
- Compêndio: leitura em sépia (`data-rse`, em `bm-read`); tabelas com mais de 15 linhas ganham altura máxima e cabeçalho fixo.
- Gerador: clima e hora do dia em Backlund (2d10).
- `fmtDate` com o mês por extenso.
- `build/t_data.py`: links relativos das páginas estáticas conferidos.
- `build/t_v79.py`, `build/t_v81.py`.

## bm-v55 (2026-12-06)

- `www/js/names.js`: nomes reais da época por região (Loen, Intis), sem personagens da obra; Gerador do compêndio sorteia 6 e copia ao clicar; criação guiada sugere um nome de Loen.
- Inventário: "Equipar" nas armas (`S._wi`).
- `#/treino` (`www/js/quiz.js`): dez perguntas sobre regras que a ficha automatiza, com explicação; link na página de Guias.
- `build/t_v76.py` a `build/t_v78.py`.

## bm-v54 (2026-12-06)

- Correção: "guardado em outro lugar" (bm-v46) gravava em `inv[i].w`, o mesmo campo do índice da arma. Arma carregada saía da carga e item guardado entrava na lista de armas. Agora o guardado é `st`; `fromRaw` migra `w:'home'` para `st:1`; `weapons()` só aceita índices válidos de `WPN`. Teste `build/t_v75.py` e `build/t_v46.py` atualizado.
- Inventário: origem do item (`inv[i].o`), incluída na busca.
- Dinheiro: campo "Para quê" e livro-caixa (`S.mny`, até 50, valor em pence com sinal e data), também para a renda semanal.
- `build/t_v73.py` a `build/t_v75.py`.

## bm-v53 (2026-12-06)

- Painel do Mestre: presença por sessão em módulo próprio (`www/js/att.js`, carregado só para o Mestre), documento `campaigns/{c}/gm/att` (`store.getAtt/setAtt`), até 60 sessões.
- Ficha: `addTrans(n,motivo)` guarda a origem em `S.trl` (até 30); lista "De onde vieram os pontos" sob o contador.
- Ficha: `rungLog()` no início de cada render registra descidas na Escada em `S.rgl` (até 20) com a última linha do registro como motivo, ou "Mudado à mão".
- Ficha, impressão: rótulos de 9–11 px sobem para 12 px (9 pt) no papel.
- `build/t_v69.py` a `build/t_v72.py`.

## bm-v52 (2026-12-05)

- Ficha: faixa fixa com nome, Integridade, Espiritualidade e Determinação quando o topo sai da tela (`#vit`, IntersectionObserver); destaque de 0,5 s em `[data-v]` quando um desses valores muda.
- Ficha, card de Avanço (aba Jogo): registro de Atuações (`S.actl`, até 40, data e aprovação do Mestre).
- Painel do Mestre: selo de Digestão (`data.dig`), "Pronto para avançar" em 100 e contagem de Atuações sem aprovação.
- Campanha: resumo da última sessão (`recap`, 1500 caracteres) e Linhas e Véus (`lines`, `veils`, 600 cada), editados pelo Mestre e mostrados a todos os membros; regra atual já permite (o Mestre muda tudo menos `code`).
- Apagar campanha: botão travado até digitar o nome; aviso de que as fichas ficam com os jogadores.
- Notas do Mestre: "Marcar a hora" insere `[hh:mm]` numa linha nova.
- `index.html`: mapa do site em `<noscript>` no rodapé (compêndio estático PT e EN, Discord, sitemap.xml).
- Orçamento de `js/camp.js` passou de 35 KB para 40 KB (módulo carregado só nas rotas de campanha).
- `build/t_v62.py` a `build/t_v68.py`.

## bm-v51 (2026-12-05)

- Ficha: blocos recolhíveis (`foldCards`, botão `.fold` no título, estado em `bm-fold` por aba e título; escondido no assistente e na impressão).
- Minhas fichas: etiquetas livres (`store.setTags`, até 6, sem mexer em `rev`) e filtro por etiqueta.
- Compêndio: trilha de navegação (`#crumb`, com `aria-current`) e modo leitura (`data-rfo`, guardado em `bm-read`): esconde topo e rodapé e limita o texto a 70ch.
- Modo sessão: lembrete de pausa (`bm-pause`, 0 por padrão), por aviso na tela, sem som.
- Criação guiada: aviso de nome repetido no último passo (lista consultada uma vez por criação).
- Ficha: grupo de Integridade com nome acessível e caixas com o tipo de dano por extenso, PT e EN.
- `docs/nao-regredir.md`: recursos que não podem regredir e o teste de cada um; `build/t_v59.py` cobre Permutabilidade (Tolo na Seq. 3, demais na Seq. 4), Suprimir Dor e Resistir com a Determinação máxima efetiva, Grande Antigo fora da criação e "Levar meus dados e ir".
- `build/t_data.py`: varredura de segredos em `www/` (webhooks do Discord, tokens, chaves privadas).
- `build/t_v54.py` a `build/t_v61.py`.

## bm-v50 (2026-12-05)

- Campanha, painel do Mestre: busca (`#cq`) que filtra as fichas da mesa, as ameaças e as páginas da wiki (título e texto), reaplicada a cada redesenho (`cardsHook`); modo compacto (`#ccmp`, lembrado em `bm-gmcmp`) que esconde detalhes, barras extras e notas.
- Início: linha "Sua próxima sessão" lida de `bm-next` no aparelho (gravado pela lista de campanhas, pela página da campanha e pela ficha numa campanha), sem carregar o Firebase no início.
- Campanha: o Mestre arquiva e reabre (`archived:true`, permitido pela regra atual: o Mestre muda tudo menos `code`); arquivadas ficam num bloco "Arquivadas (n)" na lista; nada é apagado.
- Criação guiada: a ficha nova abre na aba Jogo (`tab:'play'` na ponte) com uma dica dispensável, só na primeira abertura (`sessionStorage bm-new`).
- `build/t_v50.py` a `build/t_v53.py`.

## bm-v49 (2026-12-05)

- Campanha: nota do Mestre por personagem (`store.getPNotes/setPNotes`, documento `campaigns/{c}/gm/pnotes`, já restrito ao Mestre pela regra `gm/{doc}`), salva 0,9 s depois de digitar; o painel não redesenha o campo enquanto ele está em uso.
- `build/t_v49.py`.

## bm-v48 (2026-12-05)

- Campanha, painel de ameaças: "Do Caminho…" (Caminho + Sequência, de `cam/idx.json`) cria a ameaça com nome da Sequência, Integridade como máximo e a Espiritualidade na nota.
- `build/t_v48.py`.

## bm-v47 (2026-12-05)

- Guias `mundo` (premissa, palcos, facções, patamar de poder), `ameacas` (método de blocos, arquétipos, descontrolados, criaturas grandes, calibrar dificuldade, ameaças sem combate, fraquezas) e `seguranca` (tabela do Cap. 10 + link externo ao TTRPG Safety Toolkit; campo `ext` no guia).

## bm-v46 (2026-12-05)

- Ficha, Equipamento: `inv[i].w` ("Com o personagem" / "Guardado em outro lugar"); itens guardados ficam fora da carga, dos espaços extras de recipiente e do aviso de Força mínima.
- `build/audit/flows.py`: o clique em "Próximo" da criação tenta de novo se o botão for redesenhado (falha intermitente sob carga).
- `build/t_v46.py`.

## bm-v45 (2026-12-05)

- Ficha, Diário: relação em cada pessoa (`npc[i].r`) e bloco Organizações (`S.org`: nome, cargo, relação).
- `build/t_v45.py`.

## bm-v44 (2026-12-05)

- `build/scan_pt.js`: procura frases em inglês da ficha sem tradução (T, B, A ou N, inteiras ou por frase). 29 traduções novas em `pt_min.json` (ritual, Escada da Perda de Controle com o nome do degrau, cura de dano Agravado, condições, códigos). Criação guiada: os grupos de Caminhos (`fd.json`) são baixados ao abrir a criação, sem redesenhar o passo no meio de um clique (falha intermitente do teste de fluxos). Restam 2 prefixos montados em tempo de execução ("Drank the potion:"), que o tradutor resolve frase a frase.

## bm-v43 (2026-12-05)

- Ficha, Rolagens rápidas: ★ fixa a parada (`S._qp`, até 8) no topo; `qrList` junta fixas + últimas sem repetir.
- PT: traduções que faltavam no aviso de Conhecimento sem pontos e em "(untrained skill +1)".
- `build/t_v44.py`.

## bm-v42 (2026-12-05)

- `#/guia/ritual` (Cap. 6: Os seis passos, O alvo do ritual, Nomes honoríficos, Sacrifício, Suspender um ritual) e `#/guia/artefatos` (Lei da Indestrutibilidade; Cap. 7: itens místicos, origem, graus de perigo, Anatomia). Sete guias ao todo.

## bm-v41 (2026-12-05)

- `#/guia/altas`: Escalas de alcance (Cap. 4), Ativação, duração e reversão, Autoridades, Escopo da Autoridade por Sequência (Cap. 5), Campanhas longas de ascensão (Cap. 10).
- Ajuda contextual (`a.help`): Compêndio → guias; Minhas fichas → FAQ "Minha ficha sumiu"; campanha → guia Para o Mestre.
- `build/t_v42.py`.

## bm-v40 (2026-12-05)

- Ficha: `S.mil` registra cada poção (Sequência, Caminho, sessão, data); card "Marcos" no topo do Diário. O retrato salvo antes da poção não tem o marco, então "Desfazer" o remove.
- `build/t_v41.py`.

## bm-v39 (2026-12-05)

- Campanha: wiki da mesa (`C.wiki`, até 40 páginas de 4.000 caracteres) no próprio documento da campanha, que o Mestre já edita (sem mudança nas regras do Firestore). Lista em ordem alfabética, página com `[[Título]]` virando link (ou "página ainda não escrita"), edição e exclusão com confirmação só para o Mestre. Item 664, aprovado em `docs/decisoes-G.md`.
- `build/t_v40.py`.

## bm-v38 (2026-12-05)

- Criação guiada, passo Caminho: cartões em 9 grupos (`fd.json` G, carregado sem travar o passo); vizinhos e Permutabilidade (Seq. 4; grupo do Tolo, Seq. 3) no painel do Caminho escolhido.
- `build/t_data.py`: orçamento de peso por arquivo (falha se algum passar do limite).
- Decisões dos 12 itens "G" registradas em `docs/decisoes-G.md`.
- `build/t_v39.py`.

## bm-v37 (2026-12-05)

- Páginas estáticas dos Caminhos (`make_static.py`): botão de imprimir; `@media print` com fundo branco, sem cabeçalho, rodapé, índice e atalhos, uma Sequência por página e habilidades sem quebra. Arte com `height=451` (proporção real, sem pulo de layout).
- `build/t_v35.py`: rolagens com instantes distintos (a ordem não depende de empate de horário).
- `build/t_v38.py`.

## bm-v36 (2026-12-05)

- `#/privacidade` (PT e EN): cita a cópia de segurança diária no navegador, a ausência de cookies de rastreio (motivo de não haver aviso de cookies), o que o navegador guarda e que relatórios de erro só saem quando a pessoa os copia.
- `#/campanhas`: próxima sessão de cada campanha (`nextLine`).

## bm-v35 (2026-12-05)

- Início: terceiro botão "Sou Mestre" (`#/campanhas`) e o link para os guias também no herói pré-renderizado (`prerender_hero.py` lê `cta3` e `guide` de `util.js`). Antes, o link da v28 só aparecia quando o herói não vinha pré-renderizado.
- `#/guia/mestre`: tabelas do Cap. 10 (O ciclo da sessão, Amarrando as fichas à trama, Conduzindo interlúdios, Recompensas e consequências, Fechando arcos).
- `build/t_data.py` não confere `erratas.json` (que registra a própria troca de termo).

## bm-v34 (2026-12-05)

- Campanha: botão "Copiar para o Discord" no registro da mesa (`feedText`): cabeçalho com campanha e data, rolagens da mais antiga para a mais nova (traduzidas em PT), cortando as mais antigas para ficar abaixo de 2.000 caracteres.
- `data/erratas.json`: item planejado para os Volumes I e II em PT ("selamento" → "selagem").
- `build/t_v35.py`.

## bm-v33 (2026-12-05)

- Campanha: campo `next` (instante em ms, UTC) marcado pelo Mestre (`datetime-local`); `nextLine` mostra a data por extenso no fuso do aparelho de quem vê, no topo da campanha e da ficha vinculada. Some 3 h depois do horário.
- Acessibilidade: as áreas de tabela com rolagem lateral (`.tw`, `.tblw`) recebem foco pelo teclado (`tabindex=0`, `role=region`, rótulo). Com isso, a varredura axe (WCAG 2.2 AA) dá 0 violações em todas as rotas, em PT e EN, a 360 e 1440 px.
- `build/audit/crawl.py` cobre também `#/faq`, `#/guia`, `#/glossario`, `#/erratas`, `#/versao`, tabelas, escudo e novidades.

## bm-v32 (2026-12-05)

- Ficha, aba Jogo: card "Usos e cargas" (`S.ctr`: nome, atual, máximo, recarga por cena/dia/nenhuma). "Nova cena" recarrega os de cena (registrado no log); `rest()` recarrega os de cena e, no descanso longo, também os de dia. Só contagem, sem aplicar regra.
- `build/t_v33.py`.

## bm-v31 (2026-12-05)

- Paragon: retrato `img/art/pw_paragon-{320,640}.webp`, a partir da carta enviada pelo dono (Reddit): recorte dentro da moldura e acima do título, restos de ornamento nos cantos removidos por inpainting clássico (OpenCV, sem IA generativa), contraste local leve, nitidez e vinheta. `ARTKEY` e `make_static.py` incluem o Paragon. Crédito atualizado em `#/creditos` (autor ainda não confirmado).
- Campanha: campos `notice` (até 400 caracteres) e `link` (só `https://discord.com|discord.gg|discordapp.com`), editados no painel do Mestre com salvamento automático; `campNote` mostra os dois no topo da campanha e da ficha vinculada (`watchCampaign`). Sem mudança nas regras do Firestore.
- `build/t_v32.py`.

## bm-v30 (2026-12-05)

- `toast(m,{label,fn})`: aviso com botão (7 s). Arquivar e excluir em Minhas fichas oferecem "Desfazer" (desarquiva / restaura da lixeira).
- Compêndio: A−/A+ (−1 a +2) e "Linhas espaçadas" no texto das habilidades (`bm-read`).
- `build/t_v31.py`.

## bm-v29 (2026-12-05)

**Ficha**
- Aba Jogo: card de sessão logo abaixo das rolagens rápidas (que seguem visíveis sem rolar no celular), com nota (`S.snote`, vai para o campo do Interlúdio e é limpa ao concluir), número da sessão e contador de rodadas (`S.rnd`, zera em "Novo combate" e no Interlúdio). Não imprime.
- Diário: títulos novos no idioma da ficha (`sessT`, "Sessão N" / "Session N").
- Equipamento: busca no inventário com mais de 12 itens (`#invq`).

**Site**
- Minhas fichas: ordenar por editadas por último, nome (com `localeCompare` do idioma) ou Sequência (`bm-lsort`).

**Testes**
- `build/t_v29.py`, `build/t_v30.py`.

## bm-v28 (2026-12-05)

- `#/guia` e `#/guia/<pocao|perda|troca>` (more.js): intro curta + tabelas do Livro de Regras achadas por capítulo e título em inglês (não por posição). Link no início ("Novo no sistema?"), no rodapé e na busca. Rewrites do Hosting para `/faq` e `/guia`.
- Início: "Continuar lendo o compêndio" (`bm-lastread`).
- Tabelas: `th scope="row"` sem o estilo de cabeçalho (correção da v26).
- `build/t_v28.py`.

## bm-v27 (2026-12-05)

**Ficha**
- Diário: busca por título e texto (`#jrq`, filtro na tela), fixar entrada (`p:true`, aparece primeiro sem mudar a ordem guardada) e exportar em Markdown (entradas e pessoas).
- Perda de Controle: aviso no degrau 3 e, no 4, nota de que o personagem passa ao Narrador (Cap. 9). Nada é travado.
- Impressão: títulos não ficam sozinhos no fim da página e blocos não se partem.

**Site**
- Conta: fichas na conta e só no aparelho, com "Baixar todas as fichas (JSON)" no formato que Minhas fichas importa.
- Busca: "Wheel Of Fortune Pathway" ligado à chave "Wheel of Fortune" sem depender de maiúsculas. Antes, o resultado abria o Tolo.

**Conteúdo**
- "selamento" → "selagem" (termo oficial do sistema) em 352 trechos de `caminhos.json`, `cam/*.json`, `tables-pt.json`, `sheet.json` e `pt_min.json`, com concordância de artigo e adjetivo (`a selagem`, `selagens místicas`).

**Testes**
- `build/t_data.py` (sem navegador): Sequências 9 a 0 em ordem, Espiritualidade e Integridade crescentes, habilidades com PT e EN, paridade das tabelas PT/EN, termo proibido, índice da busca, fórmulas e grupos.
- `build/t_v27.py`.

## bm-v26 (2026-12-05)

**Fichas**
- Arquivar e desarquivar (`store.archiveSheet`, campo `archived`, local e nuvem, sem mexer em `rev` nem nos dados). Seção "Arquivadas" recolhida; Exportar todas inclui as arquivadas.
- Ficha pública mostra a data da última atualização.
- Ficha: atalhos 1 a 6 para as abas fora de campos de texto (`aria-keyshortcuts`).
- Ícone da aba do navegador com o símbolo do Caminho da ficha aberta.

**Compêndio e rolador**
- Tabelas do livro com `thead`/`tbody`, `th scope="col"` e `th scope="row"`; tabelas de 1d10 (Anatomia de Artefato, Beyonders descontrolados) com botão de rolar que marca a linha.
- Rolador: animação até ~350 ms, setas mudam a dificuldade, foco preservado; gerador usa `d10s` (crypto).

**Suporte**
- "Reportar erro" inclui versão (`bm-vN`), navegador e sistema, tela, Caminho da ficha aberta e os últimos 3 erros da página (`self.__bmErr`). Sem nome, notas ou conta.

**Testes**
- `build/t_v26.py`, com testes do rolador em dados fixos (10 vale 2 abaixo de 10, cada 1 tira um sucesso, Falha Catastrófica).

## bm-v25 (2026-12-05)

**Compêndio**
- Página do Caminho: poção da Sequência (método de atuação, ingredientes principais e suplementares, traduzidos item a item em PT) ou ritual de avanço, de `data/fd.json` (mesma fonte da ficha, Volumes I e II), num bloco fechado por padrão (spoiler). Link "Relatar erro deste Caminho".
- Grupo do Caminho com os vizinhos (links) e a Permutabilidade (Seq. 4; grupo do Senhor dos Mistérios, Seq. 3), a partir da tabela `GRP` da ficha exportada em `fd.json`.
- Nome da Sequência no outro idioma.
- Link por habilidade: `#/compendio/caminhos/<Caminho>/<Seq>/<slug>` rola até o card e o destaca; botão de copiar link.
- O tradutor do compêndio usa `i18n-ui.json` + `i18n-long.json` (em pré-cache), não o `i18n.json` inteiro: funciona sem internet.

**Busca (Ctrl K)**
- Índice leve `data/busca.json` (177 KB, gerado por `build/make_search.py`) no lugar do `caminhos.json` (2,6 MB). O texto das habilidades só é baixado se a busca precisar dele.
- Termo destacado nos resultados; "seq 5", "sequência 5" e "s5" filtram pela Sequência; resultados de habilidade levam direto ao card.

**Fichas**
- Cópia de segurança diária das fichas deste aparelho (IndexedDB `bm-backup`, 7 dias, estado da primeira visita do dia). Restaurar cria cópias com a data no nome.
- Aviso quando as fichas passam de 80% do espaço estimado do navegador.
- Nome do personagem no título da aba.

**Testes**
- `build/audit/cloud.py`: o teste de conflito espera as duas abas montarem a ficha (corrige a falha intermitente do CI na v23).
- `build/t_v25.py`.

## bm-v24 (2026-12-05)

**Ficha**
- Grande Antigo: opção "ritual revisado" (anúncio do autor no Discord, 02/12): meta 30, +1d por Âncora viva, Falha Catastrófica corta pela metade, custa Âncora e desce 1 degrau; botão "grande momento da história" libera outro teste. A regra do livro (50) segue como padrão.
- Sandbox: pula o ritual para testar fichas, registrado como sandbox no log.
- Aba lembrada por ficha (`bm-tab`); sem aba no endereço, ficha pronta abre em Jogo.
- Integridade na metade ou menos: cor de alerta e etiqueta em texto.
- Campos de número com `inputmode=numeric`; a roda do mouse não altera o campo focado.
- Dados da ficha com `crypto.getRandomValues` (`d10s`).

**Site**
- `#/faq`: 11 perguntas a partir das respostas do autor no Discord (`data/faq.json`); link direto `#/faq/<chave>`.
- Minhas fichas: Exportar todas (JSON), Importar arquivo ou texto com várias fichas (sempre como novas), filtro com mais de 6 fichas.
- Aviso ao fechar a aba com alteração de ficha na nuvem ainda não enviada.
- Tela de erro com a rota, link para a versão do site e para o Discord.

**Testes**
- `build/t_v24.py`.

## bm-v23 (2026-12-05)

**Início e navegação**
- "Continue de onde parou": última ficha aberta, até três recentes (`bm-recent`) e aviso da criação guiada inacabada (`bm-wiz`). Não carrega o Firebase.
- Endereços reais: `/fichas`, `/compendio/...` e as demais rotas caem no `index.html` (rewrites do Hosting) e viram a rota com `#`. Links antigos seguem iguais.
- Página 404 com busca e atalhos. Busca acha nomes nos dois idiomas e lembra as 5 últimas buscas (`bm-cmdq`), com botão de limpar.
- Instalar o app (PWA): botão no rodapé a partir da segunda visita, só quando o navegador oferece.
- LivePix aparece só na interface em português; Apoia.se nas duas.

**Consulta**
- `#/glossario`: glossário PT↔EN a partir do dicionário oficial da ficha (`N` de `i18n.json`) e dos termos do sistema.
- `#/erratas`: erratas dos livros (`data/erratas.json`), já aplicadas e planejadas.
- `#/versao`: versão publicada, espaço usado e conexão.
- Escudo do Narrador com 8 tabelas do Livro de Regras (dificuldade, modificadores, graus, meta, dano, descanso, moeda, Espiritualidade e Integridade). `#/referencia` leva até ele.
- Rolador do compêndio: `crypto.getRandomValues`, parada lembrada, motivo, Repetir, histórico de 50 no aparelho e dados comuns. `#/rolar` leva até ele.

**Desempenho**
- Ficha em português: a tradução foi dividida em `i18n-ui.json` (242 KB, rótulos e nomes) e `i18n-long.json` (textos longos, em segundo plano). A ficha PT aparece em ~1,6 s em vez de ~6 s, e não baixa mais os 3 MB antes de aparecer (`build/split_i18n.py`, chamado por `sheet/build.sh`).

**Testes**
- `build/t_more.py` (42 asserções). Suíte completa: 185 ok.

## bm-v22 (2026-12-01)

**Compêndio**
- Aba Tabelas: as 236 tabelas do Livro de Regras (PT e EN), por capítulo, com busca e filtro (`data/tables-*.json`, extraídas por `build/book_tables.py`). Sugestão da comunidade no Discord.

**Criação e mesa**
- 22 personagens prontos, um por Caminho (`www/js/pregen.js`), em Minhas fichas e a partir da criação guiada. A ficha preenche os pontos com a distribuição sugerida ao abrir.
- Fila de sincronização: sem rede, a gravação da nuvem fica no aparelho (`bm_q_<id>`) e sobe quando a conexão volta, com estado visível.

**Regras e nomes**
- Cada card de regra da ficha cita capítulo e seção do livro (19 cards, `v2/deco.js`).
- “Narrador”/“Narrator” em todo o site, como nos livros.

**Visual**
- Escala tipográfica única: o site passou de 27 tamanhos para 7 tokens (mais os títulos fluidos).
- Tokens de componente compartilhados (botões, bordas, raios); cores dos Caminhos movidas para `tokens.css`.
- Estilos inline da ficha: 88 → 45.

**SEO e PWA**
- `/ver/?f=<id>`: link de ficha compartilhada com cartão OG próprio.
- Manifest com atalhos, capturas de tela e ícones `any`/`maskable` separados.

**Manutenção**
- Código-fonte da ficha no repositório (`sheet/`), montado por `sheet/build.sh`.
- GitHub Actions roda a suíte de testes em todo push e pull request; publica só se passar.

## bm-v21 (2026-12-01)

**Manutenção**
- Publicação automática pelo GitHub Actions (`.github/workflows/deploy.yml`): todo push na `main` que mexe em `www/` publica nos dois domínios.
- A ficha é montada a partir de fontes separadas (`ficha/assemble.py`), com saída idêntica à anterior.
- 49 scripts de sondagem movidos para `arquivo/`.

## bm-v20 (2026-12-01)

**Identidade visual (ciclo 7)**
- `css/tokens.css` é a fonte única de cores, fontes, escala tipográfica e raios.
  - O site, a ficha (embutido no build) e as páginas estáticas usam os mesmos tokens.
  - As cores literais do tema da ficha caíram de 58 para 15.
- Estilos inline repetidos na ficha viraram classes utilitárias: 172 → 88. O visual foi conferido por comparação de capturas.
- Correção: "Teste de Sequência (1 dado)" no singular.

## bm-v19 (2026-12-01)
- Distribuição sugerida por Caminho.
- Múltiplos caminhos na criação guiada de Alta Sequência.
- Mais de 30 textos da ficha em PT que vazavam em inglês.
- Meta description e canonical na ficha.

## bm-v18 (2026-12-01)

**Acessibilidade (ciclo 4)**
- Todo campo da ficha tem nome acessível: rótulos soltos e títulos de card ligados por `aria-labelledby`, montado automaticamente em `v2/deco.js`.
- Resultados das rolagens anunciados por `aria-live`.
- Diálogos da ficha prendem o foco, fecham com Esc e devolvem o foco.
- Contraste de `--faint` subiu de 3,71:1 para 5,67:1.
- `summary` com 24 px de altura.

**Uso em mesa e mobile**
- Rolagens rápidas no topo da aba Jogo: as últimas 4 paradas e o teste de Sequência, em 1 toque.
- O relógio decorativo do cabeçalho não alarga a página.

**Impressão**
- A aba Imprimir sai em tinta escura sobre papel branco, em A4, numa página.

**SEO (ciclo 8)**
- 46 páginas estáticas do compêndio (`/caminhos/<caminho>/` e `/en/pathways/<path>/`), com canonical, hreflang, OG e breadcrumb.
- `sitemap.xml` com alternativas por idioma.
- Link no rodapé do site.

**PWA**
- Service worker gerado por `build/make_sw.py`, com pré-cache de 33 arquivos. Site e ficha abrem offline depois da 1ª visita.
- Aviso de versão nova com botão de recarregar.

**Manutenção**
- `build/audit/run_tests.py` roda 8 suítes (95 asserções) num comando.
- `build/release.sh` prepara uma versão.
- Backups antigos movidos para `arquivo/`.

## bm-v17 (2026-12-01): desempenho (ciclo 3)
- Herói da página inicial pré-renderizado no HTML (`build/prerender_hero.py`).
- Telas públicas não esperam o Firebase.
- Firebase só é carregado na 1ª visita quando a pessoa vai a uma tela de conta.
- `caminhos.json` (2,5 MB) dividido em índice + um arquivo por Caminho (`build/split_caminhos.py`).
- Fontes woff2 com subconjunto latino: 413 → 126 KB.
- Ficha: fontes compartilhadas com o site, habilidades baixadas por Caminho (`data/abl/`) e desenhos assíncronos.
- Correção do bug 24: a ficha embutida fica travada até os dados chegarem.

**Resultado (Lighthouse mobile)**

| | LCP | Nota |
|---|---|---|
| Início | 5,5 → 1,7 s | 98 |
| Ficha | 5,9 → 1,7 s | 99 |

A primeira visita caiu de 1,49 MB para ~450 KB.

## bm-v16 (2026-12-01): dados e segurança (ciclos 1–2)
- Esquema versionado (`v`, `rev`), com migração de fichas antigas.
- Gravação com detecção de conflito entre abas, local e na nuvem (transação).
- Lixeira de 30 dias.
- Cabeçalhos de segurança: CSP, nosniff, Referrer-Policy, Permissions-Policy, X-Frame-Options e COOP.
- 41 testes das regras do Firestore no emulador.
- Ganhos de atributo das habilidades aplicados automaticamente na ficha, com origem, opção de desligar e migração.
- Criação guiada no idioma do site, com aviso de pontos livres.

## bm-v12 a bm-v15 (2026-11)
- Troca de caminho a partir da Seq. 4 (grupo Senhor dos Mistérios: Seq. 3).
- Várias trocas na Seq. 0 e Grande Antigo.
- Beyonders de 2–3 caminhos na criação de Alta Sequência.
- Troca ao beber a poção de um caminho vizinho.
