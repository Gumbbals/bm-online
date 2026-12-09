# Relatório do verificador independente — B&M 2.0

Data: 09/12/2026. Escopo: 100 sugestões da amostra (`amostra_100.jsonl`), as 29 erratas (`erratas.jsonl`) e a proposta de Efeitos (`efeitos-v2.md`). Nenhum arquivo de produção foi editado; tudo o que escrevi está em `verificacao/`.

## Como verifiquei
- **Texto:** cada citação da evidência foi buscada nos manuscritos com uma busca normalizada própria (`ferramentas/q.py`, `ferramentas/citas.py`); depois li o trecho e o contexto de cada item, e conferi o resto do livro quando a correção podia deixar texto velho em outro lugar (busca por expressão nos dez arquivos).
- **Contas:** script próprio de probabilidade exata em frações (`ferramentas/dados.py`), com a regra 2.0 (10 = 2 sucessos em qualquer dificuldade) e, quando o item falava da 1.2, a regra antiga. Também: teste prolongado com teto de rolagens, fórmula de Compostura (6 a 20), ritual de efeito e os 15 exemplos de Efeitos dado a dado.
- **PDFs 1.2:** contagem de '[SEM ARTE]', medida das artes de abertura, cor de fundo, imagens repetidas por hash e páginas de fecho (PyMuPDF, `pdf12/`).
- **Cânone:** cópias locais da wiki (`wiki/*.c.md`) e a wiki Fandom de LotM pela web (Darkness, Justiciar, Abyss e Mother Pathway/Abilities). Nenhuma outra fonte.
- **Decisões já tomadas:** `livros-1000.jsonl` (itens aceitos citados em `liga` e vizinhos), `decisoes_2.0.md`, as erratas aceitas e o glossário.
- **Escala:** 100 = sem defeito; descontei por defeito com evidência; na dúvida entre duas notas, a menor. Afirmação que não pude conferir não foi tratada como defeito, mas não recebeu 100 em (a).

## Médias e mínimos

### Sugestões (100 itens)
| Critério | Média | Mínimo | Itens < 95 |
|---|---|---|---|
| (a) evidência confere | 97,2 | 40 (V2-0109) | 11 |
| (b) problema real | 93,8 | 50 (V2-0109) | 20 |
| (c) corrige sem criar outro problema | 90,2 | 45 (RB-0005) | 46 |
| (d) cânone, termos e decisões | 94,5 | 50 (V2-0109) | 25 |
| (e) pronto para aplicar | 88,5 | 60 (V2-0115, V4-0051) | 65 |

82 das 100 sugestões têm pelo menos um critério abaixo de 95; 18 passam em tudo. As 8 críticas: nenhuma passa em tudo (RB-0001, RB-0046, RB-0070, RB-0083, RB-0084, V3-0001, V3-0047, V4-0055).

### Erratas (29 itens)
| Critério | Média | Mínimo | Itens < 95 |
|---|---|---|---|
| (a) | 94,7 | 70 (E29) | 5 |
| (b) | 94,0 | 75 (E20) | 8 |
| (c) | 92,8 | 60 (E13) | 11 |
| (d) | 97,1 | 70 (E13) | 4 |
| (e) | 85,3 | 70 (E05, E09) | 20 |

20 das 29 erratas têm pelo menos um critério abaixo de 95; 9 passam em tudo.

### Efeitos (`efeitos-v2.md`, um documento: média = mínimo)
| Critério | Nota |
|---|---|
| (a) | 95 |
| (b) | 90 |
| (c) | 70 |
| (d) | 80 |
| (e) | 70 |
| (f) jogável e equilibrado | 70 |

Contas: refiz **toda** a seção 5 (85 células, todas iguais) e **os 15 exemplos** da seção 6 (faces, resultado e P de cada um, todos iguais). Os defeitos são de regra, não de conta: detalhes em `notas_efeitos.md`.

## Itens abaixo de 95 (com o motivo)

Abaixo de 95 em qualquer critério: **82 sugestões + 20 erratas + o documento de Efeitos (c, d, e, f) = 103 itens.** A evidência completa de cada um está em `notas_sugestoes.tsv` e `notas_erratas.tsv`.

| Item | Critérios < 95 | Motivo |
|---|---|---|
| RB-0001 | c 85, e 85 | c: V3 l.339 e l.343 mantêm 'sem crítico na dif. 10' e 'média zero'; e: citação EN a apagar não é a do texto (rb_en:364 'On a difficulty 10 roll…'). |
| RB-0046 | c 80, e 85 | c: ~20 passagens dos V1/V2 repetem a tabela antiga com números fixos (ex. v1pt:455, 478; v2pt:655, 802); e: EN com reticências. |
| RB-0070 | e 80 | e: a parte da Acomodação Sefirótica não tem texto pronto (só 'aplicar a E03'), nem PT nem EN. |
| RB-0083 | c 85, e 85 | c: as linhas 'Patamar de uso' do V3 ficam com as faixas antigas e V3-0001 não as cobre; e: EN 'same bands'. |
| RB-0084 | b 80, c 90, e 80 | b: o RB já dá −2 (Artesão de Selagem, Lei da Similaridade), e 'nunca chega' é falso com RB-0001; c: remissão só ao V3; e: 'EN: same.' |
| RB-0077 | b 90 | b: o passo 4 desenha 'o símbolo do desejo'; a contradição depende de ler isso como sigilo. |
| RB-0101 | c 90, e 75 | c: a frase do quadro apaga a diferença entre Marca comum e Marca permanente; e: quadro com reticências e 'EN: same'. |
| RB-0113 | e 70 | e: a tabela 6–20, o exemplo reescrito e o EN não vêm prontos (fórmula conferida por script: monotônica). |
| RB-0074 | a 85, b 85 | a/b: a citação corta 'nenhum, e ver a tabela de bloqueio' (rb_pt:3811), que já remete à outra tabela. |
| RB-0090 | e 80 | e: 'EN: same correction.' sem texto. |
| RB-0093 | c 90, e 75 | c/e: 'Tabela 8.x' é marcador sem número; o manuscrito não numera tabelas. |
| RB-0107 | b 60, c 65, d 75, e 80 | b/d: o V3 l.559 diz que a via da Ordem tem números melhores de propósito; c: unificar deixa o V3 errado; e: 'EN: same.' |
| RB-0005 | c 45, d 70 | c: o teto 'rolagens = Atributo + Habilidade' derruba a selagem do V3 de ~88% para 4% (7 dados) e conflita com a FC 'pela metade' (E03, efeitos §3.12) e com RB-0002; d: idem. |
| RB-0104 | e 80 | e: 'EN: same.'; troca em tabela e parágrafo de cada bloco não indicada. |
| RB-0114 | b 90, e 90 | b: o fim por exaustão já está escrito (rb_pt:4976); e: não diz que frases substitui. |
| RB-0136 | e 85 | e: ação de arte ('buscar o original'), não texto; PDF EN não medido. |
| RB-0026 | b 85, e 90 | b: o Cap. 3 dá 'referência' e o Cap. 8 deixa ao Narrador; é consulta dupla, não contradição; e: instrução 'copiar linhas'. |
| RB-0099 | d 70, e 85 | d: EN usa 'Willpower', que o livro não usa (é 'Determination'); e: reticências. |
| RB-0125 | c 90, e 80 | c/e: a célula 'Indestrutibilidade' da tabela-resumo (rb_pt:3142) continua dizendo 'única característica'. |
| RB-0031 | c 85, e 90 | c: a caixa ERRO COMUM do Passo 5 (rb_pt:914) continua dizendo 'param em 3 na criação'; e: idem. |
| RB-0022 | a 90, b 75, c 90 | a: muda o Aventureiro sem evidência; b: 'Vencer uma competição' e 'Sobreviver' não são 'ganhar luta'; c: idem. |
| RB-0035 | c 85, e 80 | c: corta a vantagem de 7 pontos sem rever o custo; e: não diz se a 1ª cláusula fica. |
| RB-0025 | c 85, e 90 | c: correr ×3 dá 32 km/h (Des. 5) e 162 km/h (Des. 10) contra 44 e 600 da escada; gera pergunta na mesa; e: sem exemplo. |
| RB-0100 | e 85 | e: não indica a frase que substitui (rb_pt:5698). |
| V1-0108 | b 90, c 75, d 80, e 70 | c: 'age na iniciativa dele' briga com a frase que fica ('personagem distinto para iniciativa'); d: limite de ações é desenho novo e EN 'his' contra E05; e: paráfrase. |
| V1-0055 | b 85, c 85, e 90 | b: a dificuldade já sai da regra aceita V2-0001; c: '1 por cena' contradiz 'volume elevado'; e: reticências. |
| V1-0091 | d 80, e 90 | d: regra nova sem [Adaptação] e EN 'him/he' contra E05; e: reticências. |
| V1-0081 | b 85, e 90 | b: 'nada surge do nada' admite leitura sem contradição; e: reticências. |
| V1-0006 | d 85 | d: EN 'below him' contra E05. |
| V1-0085 | c 90, d 90 | c: falta o tipo da carga de 'troca de favor'; d: regra nova sem [Adaptação]. |
| V1-0073 | a 90, c 80, e 85 | a: '16 vezes' subestima (36 em v1pt, 31 em v2pt); c: '2 por dado até 20' dá 20 sucessos a Seq. 4 e não foi conferido nos 67 usos; e: não diz em qual livro entra. |
| V1-0051 | b 90, c 90, e 85 | b: lê o teste oposto como parada do alvo (rb_pt:411 usa o atributo como dificuldade); c: mantém a forma 'contra X' que X-0004 manda trocar; e: reticências. |
| V1-0056 | b 85 | b: é ambiguidade ('satisfaz'), não contradição com o RB. |
| V1-0106 | c 90, e 90 | c: não diz se o 2 conta para a Falha Catastrófica; e: reticências. |
| V1-0053 | b 65, c 85 | b: 'de 3 a 10, um por sucesso' lê-se como mínimo 3; com a assinatura (RB-0048) 10 é alcançável; c: tirar o mínimo enfraquece sem razão. |
| V1-0035 | c 85, e 90 | c: os 7 domínios entram no sistema de Efeitos e 'Espiritualidade' cobre quase tudo; Anexo A não atualizado; e: reticências. |
| V1-0031 | c 55 | c: 1 ponto por 2 espíritos estoura na Seq. 4 (32 espíritos = 16 pontos numa reserva de 12, v1pt:1073). |
| V1-0124 | c 65, d 85, e 75 | c: deixa de fora o Deus do Trovão (5 por rodada, v1pt:737) e a frase 'elimina a limitação de recursos'; d: EN 'he' contra E05; e: '1 (2) ponto(s)'. |
| V1-0104 | c 90, d 85, e 90 | c: mistura dificuldade fixa e teste oposto (forma de X-0004); d: EN 'himself' contra E05; e: reticências. |
| V1-0122 | c 90, e 90 | c: mantém '0 rodada' para quem tira exatamente o exigido; e: reticências. |
| V1-0020 | a 90, e 90 | a: três nomes da wiki não conferidos (página inacessível); e: sem linhas EN. |
| V1-0058 | e 85 | e: instrução operacional, sem frase final por linha nem EN. |
| V1-0097 | e 90 | e: regra nova (dif. 8, por rodada) sem [Adaptação]. |
| V1-0074 | c 80, d 80, e 90 | c/d: manda usar 'o teste oposto do passo 4', que RB-0064 (aceito) tirou; 'só autoridade concorrente resiste' contraria rb_pt:3074; e: reticências. |
| V1-0118 | d 85, e 90 | d: EN 'he' contra E05; e: não diz que o resto da linha fica. |
| V1-0076 | c 80, d 85, e 85 | c: alinha ao Tolo (Fatal ou Agravado), não ao RB ('Somente dano Agravado', rb_pt:2922); d: EN 'she' para a forma; e: PT do Tirano solto. |
| V1-0015 | d 85 | d: EN 'his' contra E05. |
| V2-0115 | a 55, b 80, c 85, d 60, e 60 | a/d: as duas citações da wiki não aparecem na página Justiciar Pathway/Abilities (só 'attack by utilizing bolts of illusory lightning'); b: o problema interno (Seq. 6 estende o Açoite a armas) existe; e: 'EN: same.' |
| V2-0013 | d 90, e 90 | d: 'Lobisomem não canônico' sem citação; e: reticências. |
| V2-0121 | e 80 | e: formato 'Ritual de avanço' não existe no V2; 'EN: same move.' |
| V2-0028 | e 90 | e: reticências no PT e no EN. |
| V2-0049 | c 90 | c: '2 segundos' → 'fim da rodada' pode triplicar a duração. |
| V2-0040 | e 85 | e: 'os dois pontos do RB e do V4' sem linha (rb_pt:2300, 3438 ×2; v4pt:98). |
| V2-0005 | c 90, e 85 | c: inclui l.1371 sem evidência; e: EN só da primeira passagem. |
| V2-0008 | c 85, e 85 | c: a oração 'que lhe garante a imortalidade' passa a ligar a imortalidade à aparência humana; e: 'idem' sem texto. |
| V2-0023 | a 80, b 85, c 90, d 90 | a/b: o 'porque' diz 'exceção não marcada', mas a habilidade termina com [Adaptação]; wiki em paráfrase; c/d: idem. |
| V2-0002 | b 90, c 70, d 70 | c/d: usa o investimento antigo; com RB-0049 (aceito) a reserva 5 permite 3 pontos, e o '−3' original fica certo. |
| V2-0065 | e 90 | e: EN sem as frases. |
| V2-0014 | c 90, e 90 | c: '5 por aliado por cena' não é o limite do RB ('5 por efeito'); a aura de 1 dia cura muito mais; e: reticências. |
| V2-0076 | e 90 | e: reticências. |
| V2-0025 | c 90, d 90 | c/d: chances pela regra antiga do 10 (com RB-0001: 73% e 45%); tabela d10 sem [Adaptação]. |
| V2-0070 | c 85, e 90 | c: 'Vigor contra os pontos de Sequência dela' é a forma que X-0004 manda trocar; e: reticências. |
| V2-0044 | a 80, b 90, c 90, e 90 | a: as frases da wiki não são literais (a página diz 'lose control over the targeted emotion'); b/c/e: idem e reticências. |
| V2-0109 | a 40, b 50, c 60, d 50, e 90 | a/b/c/d: a wiki lista 'Combat Proficiency' (o nome que o EN já usa) e não tem 'Weapon Proficiency', 'Order Proxy' nem 'Illusory Torture Devices'; aplicar troca nome oficial por não oficial. |
| V2-0105 | e 85 | e: EN em molde, sem as três frases. |
| V2-0048 | a 85, b 85, c 90, d 85, e 85 | a/d: citação da wiki não conferida; corte grande de poder baseado só nela; b/c/e: EN 'e equivalentes'. |
| V2-0075 | d 85 | d: EN 'himself' contra E05. |
| V3-0001 | c 70, e 70 | c: faltam as dezenas de 'Patamar de uso' e as l.959, 995, 1891, 2259 do V3; e: 'EN: same.' e tabela l.71–74 sem texto. |
| V3-0047 | c 90, e 85 | c/e: o 'selo de lacre em código' é solução de diagramação nova, não está no GUIA; item é especificação. |
| V3-0010 | c 90, d 90, e 90 | c/d: 'na caixa dura meses' sem fonte e sem [Adaptação]; e: EN só da l.164. |
| V3-0039 | c 90, e 90 | c: a frase nova precisa se declarar exceção ao Teto da mesma linha; e: Leymano sem número de dados. |
| V3-0033 | c 90 | c: 'rompido, se manifesta na mesma cena' não diz que continua até o Protocolo voltar (V3-0006 aceito). |
| V4-0055 | a 70, e 80 | a: inverte a cor: #F2EADB é o token do GUIA, quase o bege do próprio V4; V1/V2 1.2 são névoa lilás (#ECE9F0); e: diretriz, não texto. |
| V4-0041 | d 80, e 90 | d: EN 'Vigor roll'; o EN do livro diz 'Stamina' (v4en:1653). |
| V4-0051 | d 90, e 60 | d: nomes não oficiais; e: duas saídas alternativas e nenhum nome PT para a tabela. |
| V4-0048 | e 85 | e: sem EN da linha 18 da Tabela 3.3; termo 'Unicidade' (V4) × 'Singularidade' (RB). |
| V4-0007 | c 85, e 85 | c: deixa duas listas de 'três' (a nova e a frase original que segue); V4-0008 muda a mesma tabela e não está em 'liga'; e: não diz o que substitui. |
| V4-0013 | e 85 | e: EN 'same changes'. |
| V4-0017 | c 60, d 80, e 90 | c/d: trocar o primário para Destreza contradiz o Perfil Mítico do Éon Eterno ('2 Dados Míticos em Vigor', v4pt:599) e a Atuação 'resistência'; a saída coerente é corrigir o Dançarino. |
| V4-0057 | e 85 | e: local incompleto: a checagem por hash acha outras repetições grandes ([10, 14], [21, 77], [22, 29], [30, 35] etc.). |
| X-0005 | a 85 | a: o PT também termina com a linha de versão ('Beyonders & Mysteries TTRPG 0.1'); a última linha não é o link. |
| X-0012 | b 80, e 90 | b: o GUIA 9.3.7 admite fechar com 'quadro de marcos'; é escolha de diagramação; e: ação, não texto. |
| E01 | c 85, e 80 | c: 'substituindo a da Seq. 9' apaga o resto do Pressentimento (v1pt:35); e: sem texto PT/EN. |
| E03 | c 80, e 85 | c: sozinha mantém a dif. 10, onde a meta 30 segue fora de alcance; só fecha com RB-0070; e: texto não escrito. |
| E05 | c 90, d 90, e 70 | c/d: lista de Caminhos com gênero sem fonte (o próprio V2 EN usa 'he' na Mãe); e: milhares de pronomes sem método; sugestões novas ainda usam 'he'. |
| E06 | a 80, b 85, e 80 | a/b: as caixas só existem no PDF; nos exemplos citados (Caçador, Provocador) caixa e texto batem; e: sem lista. |
| E07 | e 90 | e: correção descrita, sem texto. |
| E09 | c 75, e 70 | c/e: a regra provisória não está escrita e a 'revisão nos Efeitos 2.0' não aconteceu (efeitos-v2 não cita o Roubo). |
| E10 | c 85, e 75 | c/e: o 'teto por invocação' não está definido em lugar nenhum; falta o exemplo prometido. |
| E12 | e 90 | e: correção do site; livros remetidos à E06. |
| E13 | b 90, c 60, d 70, e 75 | b: pedido de desenho, não defeito provado; c/d: 'Tempo' dá reação extra por regra geral, o que a E14 proíbe; '+2d numa defesa' é dominado por '1 Determinação = 1 sucesso' (rb_pt:5459); e: sem texto. |
| E14 | b 90, c 85, d 80, e 80 | b: idem E13; c: Defesa Total sem piso de dados; d: conflito com a E13; e: sem texto. |
| E15 | b 90, e 80 | b: dúvida de leitura (o exemplo do sabre já usa Força); e: caixa não escrita. |
| E16 | a 80, b 85, c 90, e 80 | a/b: o RB já tem 'ERRO COMUM · A ARMADURA VEM ANTES DO VIGOR' (rb_pt:4651); c: duplicaria a caixa; e: sem texto. |
| E17 | a 90, e 75 | a: 'quatro capítulos' não conferido item a item; e: seção não escrita. |
| E18 | e 85 | e: frase e exemplo não escritos. |
| E19 | e 80 | e: tabela não escrita; grafia 'contra-teste' (o livro usa 'contrateste'). |
| E20 | a 85, b 75, e 90 | a/b: a coluna já se chama 'Ao fazer manobras'; falta só dizer quais. |
| E22 | c 90, e 80 | c: 'mais lento nas altas' sem número; e: tabela não escrita. |
| E23 | b 85, e 75 | b: o RB já resolve (À Beira, transbordo); é dúvida; e: exemplo não escrito. |
| E24 | c 90, e 80 | c: não lista as passagens dos Volumes que usam Lábia para persuadir sem mentir; e: sem texto. |
| E29 | a 70, b 90, c 80, d 90, e 80 | a/c: 'já aplicado' não confere para os nomes dos Grandes Antigos (Pai dos Demônios × Diabos; Deserto × Charneca do Conhecimento, ainda nos manuscritos); e: sem ligação a V2-0040 e X-0002. |
| efeitos-v2 | c 70, d 80, e 70, f 70 | c: onze lacunas e contradições (ritual × RB-0005; Anexo A × V1-0035; ponto obrigatório × E18; Ex. 14 junta improviso e pacote; Ex. 6 dá dano com 1 sucesso; Ex. 2 compra alcance com área; teto de massa sem coluna; foco no ritual; rolagem perdida; Ricochete de dificuldade escrita; condição rebaixada sem tabela); d: conflita com RB-0005 e V1-0035 aceitos; e: só PT, EN só no vocabulário; f: classificação lenta sem o site, muita contabilidade, e a assinatura 5 na Seq. 9 passa a Seq. 5 sem assinatura, contra a frase da §5.1. |

## Padrões que se repetem
1. **Correção que fica num livro só (c).** O item troca a regra num lugar e deixa a mesma regra velha em outro: RB-0001 (V3 l.339/343), RB-0046 (~20 passagens dos V1/V2 com custos de alvo e área), RB-0083 e V3-0001 (as linhas 'Patamar de uso' de quase todas as fichas do V3), RB-0031 (caixa do Passo 5), RB-0125 (célula da tabela-resumo), V1-0124 (Deus do Trovão), E29 (nomes dos Grandes Antigos). É o defeito mais caro: aplicado como está, o livro passa a se contradizer.
2. **Choque com outro item já aceito (c/d).** RB-0005 × RB-0002, E03 e a selagem do V3; V1-0074 × RB-0064; V2-0002 × RB-0049; V3-0033 × V3-0006; V4-0007 × V4-0008 (fora de 'liga'); V1-0051, V1-0104 e V2-0070 escrevem a forma 'contra os pontos de Sequência de X' que X-0004 manda eliminar; efeitos-v2 × RB-0005 e V1-0035. O campo 'liga' quase nunca lista esses vizinhos.
3. **EN incompleto (e).** 'EN: same', 'same correction', 'e equivalentes' ou reticências em dezenas de itens; o critério 'texto PT e EN completos' é o que mais derruba notas (65 sugestões com e < 95).
4. **EN novo com he/him contra a errata E05 aceita (d).** V1-0006, V1-0015, V1-0076, V1-0091, V1-0104, V1-0108, V1-0118, V1-0124, V2-0075. Outro termo errado no EN novo: 'Willpower' (RB-0099), 'Vigor roll' em vez de 'Stamina' (V4-0041).
5. **Cânone citado sem conferência literal (a/d).** V2-0109 e V2-0115 citam nomes e frases que a página Justiciar Pathway/Abilities não tem ('Weapon Proficiency', 'Order Proxy', 'Illusory Torture Devices', 'coat their weapons'); V2-0044 parafraseia como se fosse citação; V2-0023, V2-0048 e V1-0020 não puderam ser conferidos. Nos itens de cânone que conferi com a wiki (RB-0083, V1-0036, V1-0035, V2-0013, V3-0010, V4-0048, X-0002), a citação bateu.
6. **Evidência calculada pela regra velha do 10 (a/b).** RB-0070, RB-0084 e V2-0025 usam 'sem crítico na dificuldade 10' depois de aceitar RB-0001; o problema continua, mas os números da evidência não são os da 2.0.
7. **Problema maior no texto do item do que no livro (b).** RB-0107 (o V3 explica que a via da Ordem é melhor de propósito), V1-0053 ('de 3 a 10' lê-se como mínimo 3), RB-0022, RB-0074, RB-0026, RB-0114, E16 e E20 (a caixa ou o rótulo já existem).
8. **Regra nova sem [Adaptação] (d).** V1-0085, V1-0091, V1-0097, V2-0025, V3-0010; o livro marca adaptações e esses itens inventam número ou procedimento.
9. **Correção de valor que quebra noutra Sequência ou noutro subsistema (c).** V1-0031 (estoura a reserva na Seq. 4), RB-0005 (selagem cai de ~88% para 4%), V4-0017 (contradiz o Perfil Mítico), RB-0025 (velocidades de corrida em duas escalas).

## O que não consegui verificar
- **Fontes do Discord** de todas as erratas (respostas e aprovações do autor): só conferi o que elas afirmam sobre os manuscritos.
- **Site e Compêndio** (E12, E26, E27): fora do alcance daqui.
- **Wiki:** páginas Hanged Man, Black Emperor, Wheel of Fortune e Moon Pathway/Abilities não vieram na busca e o endereço direto foi bloqueado. Ficaram sem conferência: os nomes 'Cull of Spiritual Flesh', 'Shadow of Depravation' e 'Profane Language' (V1-0020), 'Magnify' e 'Commanding Presence' (V2-0109), o limite de três minutos do Reinício (V2-0048), o Doador da Vida (V2-0023), o Lobisomem (V2-0013) e a lista de Caminhos com gênero da E05. 'School of God Descent' (V4-0051) não está na cópia local da wiki.
- **PDF 1.2 EN** (RB-0136, V3-0047, V4-0055, V4-0057, X-0012): só medi os PDFs PT; a divisão por capítulo dos 82 '[SEM ARTE]' não foi conferida, e a comparação visual de identidade (V4-0055) foi feita por cor de fundo, não por folha de contato.
- **Contagens globais** que não refiz uma a uma: '328 ocorrências' (V3-0027 — conferi 328 linhas), 'quatro capítulos' (E17).
- As **406 linhas de `livros-1000.jsonl` fora da amostra** não foram avaliadas (só consultadas como decisões já tomadas); os padrões acima valem para a amostra.

## Arquivos
- `notas_sugestoes.tsv` — 100 linhas (id, a, b, c, d, e, defeito com evidência, correção proposta).
- `notas_erratas.tsv` — 29 linhas, mesmo formato.
- `notas_efeitos.md` — notas e contas do sistema de Efeitos.
- `ferramentas/` — scripts do verificador (`q.py`, `citas.py`, `dados.py`, `efeitos_verif.py`, `exemplos_verif.py`, `grava.py`).
