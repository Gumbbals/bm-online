# Correções do lote A_RB1 (37 itens do Livro de Regras)

Saída completa em `correcoes_A_RB1.jsonl`. Toda citação e todo número de linha da `sugestao` foram conferidos por script contra `fontes/*.md` (busca normalizada do `q.py`); as citações da wiki, contra `wiki/`. Formato da sugestão: `[arquivo:linha] trocar “atual” por “novo”`, com o EN inteiro.

Legenda: **M** = mudou o mérito (regra, problema ou gravidade); **A** = mudou o alcance (mais lugares); **F** = só forma (EN completo, linha exata, citação conferida).

| id | tipo | o que mudou | por quê |
|---|---|---|---|
| RB-0001 | A | Citação EN literal (rb_en:364); entram a Nota do Narrador e “Cada rolagem” do V3 (l.339, 343), a abertura dos exemplos do V3 (l.792) e o Toque do Destino do Sortudo no V2 (l.1649). | O V3 repetia a conta antiga (média zero, 10 só vale 2 abaixo da dif. 10); a “novidade” do V2 vira regra geral. Números novos conferidos: 0,7 por semana e 27% de Falha Catastrófica com 7 dados na dif. 10. |
| RB-0005 | M | O teto pela parada fica, mas os testes longos com regra própria saem dele; o total negativo conta 0 (RB-0002); a Falha Catastrófica corta pela metade em vez de zerar. | O teto quebrava a selagem (cerca de 80% em 20 semanas caía para 4% em 7 rolagens) e contradizia a E03 e o §3.12 do efeitos-v2. |
| RB-0008 | F | Frase EN completa; o desempate cobre parada sem Atributo (pontos de Sequência ou Determinação). | A sugestão tinha reticências; o teste oposto admite paradas sem Atributo. |
| RB-0009 | F | EN escrito por extenso. | Estava “EN: same”. |
| RB-0014 | F | Frases completas PT e EN, com linha exata. | Sugestão com reticências. |
| RB-0015 | F | Frases completas; a isenção de quem detém a Sefirah vai marcada [Adaptação]. | A wiki local não traz o custo da Névoa para o dono do Castelo. |
| RB-0022 | M | Egoísta: só exclui a luta (“competição que não seja luta”); Sobrevivente e Aventureiro trocam o “sobreviver”; gravidade baixa. | O verificador mostrou leitura forçada do veto no Egoísta e falta de evidência no Aventureiro; o teto de 2 por sessão limita o dano. |
| RB-0024 | A | A exigência de Mentor 4 entra nos três lugares do Cap. 3 (l.914, 1434, 1848). | A mesma regra aparece três vezes. |
| RB-0025 | M | Corrida por tabela própria, convertida da escada de Destreza (km/h × 5/3), com exemplo da Destreza 7. | O “triplica o deslocamento” deixava a corrida até 3,7 vezes abaixo da escada. |
| RB-0026 | F | Citação completa do Cap. 8 (“conforme a Sequência”) e linhas novas escritas. | Evidência cortada; EN abreviado. |
| RB-0031 | A | Além da tabela, a caixa ERRO COMUM do Passo 5 recebe a frase (no fim, sem colidir com RB-0024). | A caixa dizia o contrário da nota. |
| RB-0032 | M | “num atributo, até 6”. | O Dom vale para um atributo só (rb_pt:2000). |
| RB-0033 | M | “Arcanista / Arcanist” em vez de “Hierofante”. | Hierofante não existe nos livros e é arcano do Tarô, usado como codinome no cenário. |
| RB-0035 | M | Linha inteira escrita (fica a cláusula dos dois testes prolongados); custo de 7 para 5. | Com o efeito menor, a vantagem ficava abaixo de Ego pelo mesmo preço. |
| RB-0036 | M | A linha de 7 pontos sai, e uma frase proíbe comprar característica de Sequência 1; fonte da wiki corrigida (Beyonders). | A sugestão anterior repetia “4 a 2”, já usada na linha de 5 a 6. |
| RB-0039 | F | Célula PT e EN completas. | Reticências. |
| RB-0040 | F | Frase completa; EN usa o nome do livro (Paramour). | Reticências. |
| RB-0044 | F | Frases completas, com as Sequências do custo. | Reticências. |
| RB-0045 | M | Teto por sessão sobe para 4 (não 3); EN usa Determination. | O dobro de 2 é 4, e o teto 3 cortava o próprio dobro; o rb_en não usa Willpower. |
| RB-0046 | A | Tabela EN inteira; 27 passagens dos Volumes I e II que repetem a tabela baixam 1 sucesso (PT e EN). | Os Volumes ficariam errados com a linha 0. Escalas próprias (Miniaturização, Restauração de Vestígios, Decreto Falsificado) ficam. |
| RB-0049 | A | O Volume III (parcelas da selagem, l.304) muda junto; o texto fica “metade da reserva”, como no livro. | O V3 repetia o arredondamento para baixo. |
| RB-0062 | F | Frases completas. | EN abreviado. |
| RB-0065 | M | Imperador Negro mantém a pelagem encaracolada; Abismo mantém “nunca visto duas vezes igual”; frases completas da Simbologia. | A wiki registra o babuíno encaracolado como escolha do autor; a Qualidade do Abismo depende do traço. |
| RB-0067 | F | Frases completas; EN usa “Convergence roll”. | Reticências. |
| RB-0068 | M | Sai o “impossível sem Sefirah ou Singularidade”; Escuridão Eterna e Calamidade viram vizinhos (Quarto Pilar); não adjacente usa a Transgressão Característica Incompatível; tabela das Leis e índice mudam junto. | Sem apoio na wiki; o cânone fala em loucura e caminhos-ponte. |
| RB-0069 | A | “se o grupo tiver um Grande Antigo” (a wiki diz “exists”); a tabela-resumo das Leis muda junto. | Fidelidade ao texto da wiki; a regra aparece em dois lugares. |
| RB-0070 | M | Problema e evidência refeitos com a regra 2.0 do 10 (média 1,5; 38,1% de rolagem sem sucesso); as duas linhas vêm por extenso com a E03. | A “média zero” usava a regra que RB-0001 elimina; a Acomodação não tinha texto pronto. |
| RB-0072 | M | A lacuna 4 mantém −4 dados; muda só a dificuldade (10 → 8) e a frase “6, 8 ou 10”; números refeitos. | O −3 da sugestão igualava a linha da lacuna 3 sem motivo. |
| RB-0073 | M | Parágrafo e tabela escritos: +2 para nome completo, +4 e Estabilidade dif. 8 para Grande Antigo, linha para nome errado; três versos no ritual. | Mantém a escala de bônus do livro e segue a wiki (um verso basta, mas o ritual usa três). |
| RB-0074 | M | Evidência com a célula inteira; gravidade baixa. | A célula já remetia à Tabela de Bloqueio: leitura confusa, não contradição. |
| RB-0077 | F | Linha da tabela completa; evidência com o exemplo do V3. | EN abreviado. |
| RB-0078 | F | Linha EN completa. | “EN: same”. |
| RB-0080 | M | Tabela por pontos livres só depois do primeiro nível marcado; penalidades “nos demais” ficam as do livro; Alienado sai também do parágrafo seguinte. | Sem a trava, quem tem Determinação máxima abaixo de 5 começaria toda cena com condição. |
| RB-0082 | F | Frase completa; o caminho é nomeado (Imperador Negro). | Reticências. |
| RB-0083 | M | Grau 0 “Sequência 2 e 1, ou fragmentos de Sequência 0 [Adaptação]”; EN linha a linha; Volume III pelos itens V3-0001 a 0004 e 0017 a 0019, agora ligados. | A wiki dá Anjo para o Grau 0; as faixas do V3 já têm itens aceitos. |
| RB-0084 | M | Remissão cita Artesão de Selagem e Lei da Similaridade; problema e evidência sem “nunca chega”; nota extra retirada. | O próprio Livro de Regras já tem duas reduções, e com RB-0001 a dif. 10 rende 0,1 por dado. |
| RB-0085 | M | “selador / sealer” em vez de “Alquimista de Sequência 4 do Paragon”. | A frase fala de quem sela, de qualquer caminho; o termo do V3 é “selador”. |

## Achados fora do lote
- “Autoridade do Selamento” (rb_pt:3048) e “Selamento Conceitual” (v1pt:239) usam “selamento”, termo vetado (o certo é “selagem”).
- Os textos EN citados mantêm o “he/his” do original; a troca fica com a errata E05.
- RB-0072 não resolve a lacuna 3 (média 10,5 contra meta 12 com parada base 10); a decisão já adia a revisão das metas.
