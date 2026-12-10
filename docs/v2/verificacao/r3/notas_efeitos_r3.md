# Notas do verificador, rodada 3 — `efeitos-v2.md`

Objeto: `docs/v2/efeitos-v2.md` no commit `7e2ae09` (10/12/2026, 13h31). Esse commit só tira a palavra "vizinhos" da §3.2 PT e EN; o resto do arquivo é o do commit `f79ed12` ("Sem foco de conjuração"). Também conferi os itens X-0019 a X-0022 de `verificacao/correcoes_L_efeitos.jsonl` e as amostras das pp. 88–89 (`motor/amostras.py`, função `p_criando`).

Sou verificador independente e não escrevi o texto. Não alterei nenhum arquivo fora de `verificacao/r3/`.

## 0. Como verifiquei

**Contas.** Usei cópias dos scripts da rodada 2, com o motor exato renomeado para `r3_motor.py`. As regras são as da 2.0:
- o 10 vale 2 sucessos em qualquer dificuldade;
- o 1 vale −1;
- Falha Catastrófica é nenhum dado na dificuldade com pelo menos um 1.

| Script | O que confere |
|---|---|
| `r3_secao5.py` | As 85 células da §5, lidas do próprio arquivo. A §5.4 usa o modelo novo: rolagens = a reserva. |
| `r3_exemplos.py` | Os 15 exemplos e os dois boxes Na Mesa da §3.8 (golem e Furto), dado a dado, com P, somas, resistências e rituais. |
| `r3_mesa_baixas.py` | Critério (f): as Sequências 9 e 8 sem Atuação e Preparo, comparadas com a 1.2 e com a 2.0 da rodada 2. |
| `r3_texto.py` | §3 PT × §3-EN, número por número; IDs internos; restos de foco, Atuação e Preparo; Anexo A × `rb_pt`/`rb_en`. |
| `r3_erratas.py` | Se as frases de E09 e E19 (versão r3) e de E10 e E17 (`erratas.jsonl`) que reescrevem o Cap. 5 estão no documento. |
| `r3_itensX.py` | Se as âncoras de X-0019 a X-0022 existem nas fontes, uma vez cada. |
| `r3_amostras.py` | Se as frases de regra das pp. 88–89 batem com a §3 PT. |

As saídas estão em `ferramentas_efeitos/saida_*_r3.txt`.

**Texto.** Li o documento inteiro e as fontes que ele toca:
- **Livro de Regras:**
  - Cap. 3: Arquétipo e Caminho;
  - Cap. 4: Escalas de Alcance, Quando a distância não conta, Espiritualidade por Sequência, Incremento no modificador de testes de habilidade;
  - Cap. 5 da 1.2 inteiro;
  - Cap. 6: Leis do Divino, Similaridade, Contágio, Magia Ritualística, Adivinhação;
  - Cap. 7: Itens místicos;
  - Cap. 8: manobra Furtar.
- **Volumes:**
  - toda redução de dificuldade escrita (busca por "−1/−2/−3 na dificuldade" nos quatro);
  - os poderes que copiam ou tomam poder alheio;
  - Quimera e Talismã Conferidor (V4);
  - as fichas do V3 que mexem no teste de Sequência.

**Busca de foco, Atuação e Preparo.** Procurei nos seguintes lugares:
- o documento;
- as amostras;
- `textos_novos_pt.md`;
- `erratas.jsonl`, `livros-1000.jsonl` e todos os `correcoes_*.jsonl`.

**Cânone.** Usei só a LotM Wiki (Fandom):
- *Laws of Mysticism* e *Acting Method*, nas cópias locais de `wiki/`;
- *Door Pathway* e *Door Pathway/Abilities*, lidas pelo Firecrawl e salvas em `r3/wiki_web/`.

A WebFetch foi recusada (a URL não estava na lista permitida). Li as mesmas páginas pelo Firecrawl.

**Histórico.** Li o `git diff` de `4a470fc` → `f79ed12` → `7e2ae09`.

## 1. Notas

| Critério | R2 | R3 | Por que o desconto |
|---|---|---|---|
| (a) a evidência confere | 80 | **88** | Todas as contas conferem: 85 células da §5, os 15 exemplos e os dois boxes, com 0 divergência. As premissas dos exemplos agora batem com os Volumes (Ex. 2, 5, 7, 11, 12, 13 e 14). O desconto vem de três afirmações que os livros desmentem: (1) a §8.2 e o §1.2 dizem que "atuação … não baixa a dificuldade", mas o Desempenho de Palco do V1 baixa (v1pt:173); (2) a §5.2 diz que a Espiritualidade "derruba esse risco pela metade ou mais", o que não vale nas Sequências 9 e 8, que só investem 1 ou 2; (3) o B.3 diz que "as leis do misticismo" baixam a dificuldade, mas só a Similaridade baixa. Há também um termo EN fora do `rb_en` ("object in regular use"). |
| (b) os problemas são reais | 90 | **90** | Os dois pedidos do autor e os 20 defeitos da R2 são reais. Continua o desconto antigo: Exposição por cidade e Massa respondem a queixas que a 1.2 não registra. |
| (c) resolve sem criar outro problema | 70 | **82** | Os 20 defeitos da R2 foram resolvidos, sem regressão nas contas. Ficaram quatro problemas: (1) a §3.5 nega o que ela mesma concede (objeto × boneca); (2) a assinatura pode trazer para o Teste de Sequência os descontos dos testes de Habilidade, até −3; (3) os poderes do próprio Caminho que copiam ou tomam poder de outro Caminho não têm regra na §3.7; (4) a frase do Contágio contradiz a Infusão de Sonhos. Há também lacunas menores: a Quimera só de Dádivas e o bônus de aliado. |
| (d) cânone, pedidos, termos, decisões | 70 | **84** | O pedido 2 está cumprido no Cap. 5, mas não no V1: o Desempenho de Palco faz a atuação baixar a dificuldade, sem item. O pedido 1 tem uma porta aberta: o efeito copiado ou tomado pode receber variação. Os termos fixos estão certos (Defeito/Flaw, Selagem/Sealing, Determinação/Determination, Dádiva/Boon, Recipient). Restam três pontos de decisões: a E10 EN aprovada difere do texto EN em duas frases; `erratas.jsonl` ainda traz a E19 antiga, com "Focos e modificadores", até a junção da r3; o X-0020 ainda cita a "Ligação mística da 2.0" no problema. |
| (e) pronto para aplicar | 75 | **88** | A §3 e a §3-EN estão completas. Dizem o mesmo nas 13 subseções, com os mesmos números, e não têm nenhum ID de item ou errata. Faltam três coisas: (1) a tabela do Anexo A, que vai ao livro, ainda tem "(V1-0035)" numa célula; (2) a frase de abertura da §3.5, PT e EN e nas amostras da p. 88, se contradiz e precisa ser reescrita; (3) a E10 EN precisa ser alinhada. |
| (f) jogável e equilibrado | 75 | **86** | Sem Atuação e Preparo, a oficina continua funcionando nas Sequências baixas, e melhor que na 1.2 em todas as células (§4 abaixo). Os exemplos rodam limpos. Há dois riscos de mesa: (1) se o narrador somar o Incremento no modificador de testes de habilidade à parada, a 2.0 ganha um "foco" de até −3 em toda conjuração e a §5 deixa de valer; (2) a §5.2 aconselha o Sequência 9 com um número que ele não alcança. |

## 2. Pedido 1 (10/12, de manhã)

> "Um Beyonder não pode conjurar efeitos de outro Caminho, e também não faz sentido um Beyonder portando um objeto que o ajude a conjurar coisas. Foque apenas em LotM, se inspirando em Mago: a Ascensão, porém nunca literalmente."

### 2.1 Veredito
**Cumprido no Cap. 5, com uma porta aberta (poder copiado ou tomado) e duas exceções de objeto que precisam do aval explícito do autor.**

### 2.2 O que está cumprido
| Parte | Situação | Onde |
|---|---|---|
| §1 e §2 | Cumprido | §1.1 e §1.8: o que vem de fora do Caminho fica como está escrito. §1.4: a restrição da Similaridade está dita como escolha da 2.0. §2: a linha do ritual tem raiz em LotM. |
| §3 PT e §3-EN | Cumprido | 3.2: "nenhum Beyonder age sobre domínio que o próprio Caminho não tenha". 3.3, pergunta 1: trava sempre. 3.7: "Só o próprio Caminho", com Artefato, Item, Dádiva, Receptor, Quimera, Ritual e Permutabilidade. 3.8: a variação que muda o verbo vira improviso. |
| §6 | Cumprido | Nenhum exemplo usa poder de outro Caminho nem objeto do conjurador. A fotografia do Ex. 1 é imitação do alvo, e o boneco do Ex. 10 é a Maldição escrita da Bruxa. |
| §7 | Cumprido | O construtor "mostra só os domínios do Caminho do personagem". O Receptor só com Dádiva não tem o construtor de improviso. |
| §8 | Cumprido | 8.1 lista o que deixa de existir; 8.4 lista o que muda fora do Cap. 5. |
| Anexo A | Cumprido | 22 linhas iguais às do RB PT e EN (`saida_texto_r3.txt`). |
| Anexo B | Cumprido | O B.3 põe fora as Esferas universais, a combinação de origens, os focos, o teto de Força de Vontade + Arete, a Arete, a coincidência por plausibilidade, o Paradoxo e a Quintessência. |
| X-0019 | Cumprido | Fecha o ritual dirigido a si mesmo com efeito de outro Caminho. As duas âncoras existem uma vez em `rb_pt` e `rb_en`. |
| X-0022 | Cumprido | O Golpe Quimérico passa a usar habilidades escritas. As âncoras PT e EN existem. |

### 2.3 Estrutura de Mago sem raiz em LotM
Não achei nenhuma nova. Continuam aceitáveis pelos motivos da R2:
- a Manifestação mede Exposição, não dificuldade;
- o contra-efeito tem base na RB-0064;
- a escada de verbos segue os patamares de LotM;
- o "+1 por rolagem vazia" do ritual tem como raiz a parede de espiritualidade do Cap. 6.

O teto de rolagens de Mago saiu (D14).

### 2.4 O que ainda deixa conjurar efeito de outro Caminho
**Poder copiado ou tomado por habilidade do próprio Caminho, sem regra na §3.7 (defeito A4).** Três habilidades escritas fazem o personagem usar efeito de outro Caminho:
- o Registro do Escriba (Porta, v1pt:193 / v1en:273): grava e reproduz "um efeito Beyonder" visto;
- a Imitação do Polímata (Torre Branca, v1pt:926 / v1en:1296): reconstrói um efeito analisado e o mantém "permanentemente disponível";
- o Sifonamento de Poderes (Erro, v1pt:337 / v1en:474): toma poderes de outro Beyonder.

As três são cânone (Replicação, Simulação e Roubo são domínios desses Caminhos), e o texto delas pode ficar. O problema é a §3.8: ela deixa variar qualquer habilidade escrita ("os sucessos extras compram mudanças nas tabelas"), e a §3.7 não diz nada sobre o efeito copiado. Com isso, o Escriba que registrou a Piroquinesia pode comprar mais área, mais alvos e mais dano num poder do Sacerdote Vermelho. Isso é conjurar efeito de outro Caminho além do que a cópia dá. → **C4**

### 2.5 O que ainda deixa objeto ajudar a conjurar
Nenhuma porta aberta no Cap. 5. Duas exceções de objeto ficaram por escolha do produtor e da R2. As duas têm raiz no cânone, mas o §8.5 não as pede ao autor:
1. **A Lei da Similaridade.** Dá −1 com o retrato ou a boneca do alvo (§3.5; X-0020). A raiz está na wiki *Laws of Mysticism*: a lei é base do misticismo de LotM e é usada por Beyonders ("The Demoness mirror curse is a utilization of the Law of Similarity and the Law of Contagion"). Mas é um objeto que o conjurador traz e que baixa a dificuldade, e a §7 prevê na ficha "Intermédios e imitações guardados".
2. **O Anel de Lilith.** Com o X-0021, ele dá "+1 dado … nos testes de Sequência de habilidades do Caminho da Lua". A raiz é a wiki: "increasing the wearer's condition and corresponding Beyonder abilities". Para um Beyonder da Lua, é um objeto que soma dados à conjuração das habilidades escritas.

Nenhuma das duas é defeito de texto. As duas precisam de uma linha no §8.5 para o autor confirmar no Portão 1. → **C9**

Fora da oficina, e coerente com o cânone, ficam os objetos da adivinhação e do ritual do Cap. 6:
- a adivinhação formal é "teste de Sabedoria + Ocultismo quando se usa carta, pêndulo, espelho ou chama" (rb_pt:3792), e não Teste de Sequência;
- a bola de cristal do Astrólogo, com −2 e +1d por hora de preparação (v1pt:182), vale nessa adivinhação, e a wiki confirma ("An Astrologer is able to use a Crystal Ball for Divination");
- os espelhos da Adivinhação Espectral (v2pt:1338) também valem nessa adivinhação;
- os componentes do ritual (rb_pt:3700) valem no ritual.

A §3.5 precisa dizer essa fronteira numa frase, para o narrador não ler a bola de cristal como foco. → **C1**

### 2.6 Regras dos livros que ainda abrem as portas, sem item
| Fonte | Texto | Porta | Correção |
|---|---|---|---|
| V1, Escriba, Registro (v1pt:193 / v1en:273); V1, Polímata, Imitação (v1pt:926 / v1en:1296); V1, Erro, Sifonamento de Poderes (v1pt:337 / v1en:474) | cópia e tomada de poder alheio | outro Caminho, por variação | C4 (só na §3.7; os Volumes não mudam) |
| V1, Mestre dos Truques, Desempenho de Palco (v1pt:173 / v1en:243) | "qualquer efeito seu usado como parte de um número encenado recebe −1 na dificuldade" | atuação como redutor | C3 (item novo X-0023) |
| V1, Ladrão de Sonhos, Infusão de Sonhos (v1pt:329 / v1en:463) | "−2 na dificuldade se possuir um objeto pessoal dele" | o Contágio baixa a dificuldade, contra a frase da §3.5 | C1 (exceção escrita; é elo com o alvo, coerente com §1.4) |
| RB, Cap. 4, Incremento no modificador de testes de habilidade (rb_pt:2441, 2520 / rb_en:2411); RB, Cap. 3, Arquétipo compatível e idêntico (rb_pt:1084–1085 / rb_en:1082) | −1 a −3 nos testes das Habilidades-assinatura; −1 ou −2 em "todo teste de Atuação" | pela assinatura na parada (§3.4), Atuação e Ocultismo viram redutores do Teste de Sequência | C2 (só na §3.4) |

## 3. Pedido 2 (10/12, 12h11)

> "Não existe 'foco de conjuração' em LotM."

### 3.1 Veredito
**Cumprido no Cap. 5 (PT, EN, exemplos, ficha, site, anexos) e nos itens X. Não cumprido no Volume I (Desempenho de Palco).** A frase de abertura da §3.5, que declara o pedido, contradiz o item seguinte.

### 3.2 O que está cumprido
- **§3.5 PT e EN:**
  - a seção virou "Modificadores", com só três itens: a Espiritualidade investida, a Lei da Similaridade e as reduções escritas;
  - a Atuação, o Preparo e a Ligação mística saíram;
  - o Contágio só faz a distância não contar, e a regra confere com rb_pt:3146, 3243 e 2600 ("Quando a distância não conta").
- **§3.1, §3.3, §3.7, §3.12:** "Focos" virou "modificadores" em todos os pontos.
- **§4:** saíram Foco, Atuação/Acting, Ligação mística e Preparo.
- **§6:** os exemplos foram refeitos sem focos e os números recalculados. Conferi todos:
  - Ex. 1: dificuldade 4 com Similaridade −1 e Espiritualidade −1; P 88% e 69%;
  - Ex. 2: dificuldade 6; P 62%;
  - Ex. 4: dificuldade 5; P 17%;
  - Ex. 6: dificuldade 8; Falha Catastrófica 9,0%; o efeito existiria 70% das vezes;
  - Ex. 7: P 17%;
  - Ex. 11: 6 sucessos; P 42%; o Bônus virou +2;
  - Ex. 13, lição: 99,8% com 2 pontos investidos e 10 rolagens.
- **§7:** "Não há caixa de foco"; a ficha passa a guardar "Intermédios e imitações".
- **§8.2 e §8.5:** os focos saíram.
- **Anexo B.3:** "Focos, instrumentos e paradigma" ficou entre o que não é LotM.
- **Amostras pp. 88–89:**
  - as frases de regra são as da §3 PT;
  - das 99 frases conferidas, 38 diferem só por remissão pelo nome da seção, aspas tipográficas, o texto de abertura da 1.2 e o box condensado;
  - o resumo diz "A Espiritualidade e a Similaridade reduzem a dificuldade até −3".
- **Busca automática (`saida_texto_r3.txt`):** na §3 PT e EN, a única ocorrência de foco e focus é a frase que nega o foco.
- **Itens X:**
  - X-0020 tira o desconto do gesto e do objeto que imita o efeito;
  - nenhum dos quatro itens cria redutor.

### 3.3 O que não está cumprido
1. **§3.5, frase de abertura, PT e EN, e amostras p. 88 (defeito A1).** A frase diz "nenhum gesto, objeto ou preparo torna o efeito mais fácil", e a linha seguinte dá "−1 com … o retrato ou a boneca". Um narrador lê as duas frases em sequência e não sabe qual vale. → **C1**
2. **Volume I, Desempenho de Palco (v1pt:173 / v1en:243; defeito A3).** O Desempenho de Palco dá −1 "a qualquer efeito seu usado como parte de um número encenado". É atuação como redutor de qualquer Efeito Beyonder, inclusive improvisado. A §3.5 o admite pela linha "reduções dos Volumes", mas o §1.2 ("Ele não torna uma conjuração mais fácil") e a §8.2 ("atuação, gesto e preparo não baixam a dificuldade") ficam falsos. O produtor diz que "Atuação … deixou de baixar a dificuldade", e isso vale só no Cap. 5. A wiki não dá esse desconto ao Trickmaster: os feitiços dele são "more about performing tricks than defeating enemies" (*Door Pathway/Abilities*). → **C3**
3. **Assinatura na parada (§3.4; defeito A2).** A assinatura pode carregar para o Teste de Sequência os descontos de "teste de Atuação" ou de "testes de habilidade". Veja C2.

### 3.4 Sem os redutores, a oficina funciona nas Sequências baixas? Sim.
Fonte: `saida_mesa_baixas_r3.txt`. Na Sequência 9 o investimento máximo é 1 em todos os perfis; na Sequência 8, é 2 no Místico e no Misto e 1 no Corpóreo.

| Caso, dificuldade da tabela | 1.2 | 2.0 atual, sem modificador | 2.0 atual, −1 Espiritualidade | 2.0 da R2, Atuação + Preparo grátis |
|---|---|---|---|---|
| Seq. 9, assinatura 2 (3 dados), própria Sequência (6) | 50% · 0,60 | 76% · 1,59 | 83% · 1,86 | 88% · 2,15 |
| Seq. 9, assinatura 3 (4 dados), própria (6) | 50% · 0,60 | 83% · 2,07 | 88% · 2,45 | 92% · 2,83 |
| Seq. 9, assinatura 3, uma acima ou torcido (8) | 30% · 0,40 | 65% · 1,35 | 75% · 1,71 | 83% · 2,07 |
| Seq. 8, assinatura 2 (4 dados), própria (6) | 67% · 1,10 | 83% · 2,07 | 88% · 2,45 (−2: 92% · 2,83) | 92% · 2,83 |

As células mostram a chance de o efeito existir e a média de sucessos líquidos.

- A 2.0 sem focos fica acima da 1.2 em todas as células.
- Na Sequência 8 dos perfis Místico e Misto, os 2 pontos investidos devolvem exatamente o que a Atuação e o Preparo davam.
- O custo real cai na Sequência 9: são 5 a 9 pontos de chance a menos e o gasto de 1 ponto de uma reserva de 1 ou 2.
- Pagar existência e mais uma linha (≥ 2) fica em 50% a 62% com 3 ou 4 dados.

É jogável e coerente com "o preço é a Espiritualidade". O único ajuste é a frase da §5.2: com −1, a Falha Catastrófica cai para 0,69–0,78 do valor na dificuldade 10 (3 e 4 dados), não "pela metade ou mais". → **C5**

## 4. D1 a D20

| # | Situação | Onde está a correção | Criou outro problema? |
|---|---|---|---|
| D1 | Resolvido | §3.3 PT e EN: "A primeira pergunta é uma trava e vale sempre"; amostras iguais | Não |
| D2 | Resolvido | Pergunta 3: "a primeira do patamar desse verbo" (9, 7, 4, 2, 0) | Não |
| D3 | Resolvido | Pergunta 2: "a da versão mais antiga". Ex. 9 em dificuldade 4 → 3, 9 sucessos, P 30% (conferido) | Não |
| D4 | Resolvido | §3.11 PT e EN pela distância entre as Sequências; tabela nova; §5.2 e §7, item 6, atualizados | Não |
| D5 | Resolvido | §3.8: E19 (3) versão r3, E10 (1)(2), box E09 r3; §3.10: E17 (1) título, abertura e três itens. Todas as frases PT conferem (`saida_erratas_r3.txt`) | Sim, menor: a E10 EN aprovada diz "buy changes **on** the tables" e "If the **v**ariation changes the verb, it stops being a **v**ariation"; o documento diz "from" e "Variation". → C7 |
| D6 | Resolvido | §3.7, Ritual; X-0019, com as âncoras existentes | Não |
| D7 | Resolvido de outro jeito | A Ligação mística saiu; a Similaridade virou modificador; o Contágio só tira a distância; X-0020 | Sim: a frase "nenhum … objeto" contradiz a boneca (A1); a frase do Contágio contradiz a Infusão de Sonhos e não remete às penalidades de intermédio (rb_pt:3249–3252). → C1 |
| D8 | Resolvido | §3.7: Artefato, Item místico, Talismã, "rola só os pontos de Sequência"; X-0021 | Sobra o poder de aliado (Máscara de Solomon, v3pt:5140; Notarização de Amplificação, v1pt:557): não está dito se conta como "de fora do Caminho". → C8 |
| D9 | Resolvido | §3.2, 1ª frase; §3.7, Receptor; §7; §1.1; §8.5, com a alternativa | Não |
| D10 | Resolvido | §3.7, Quimera; X-0022 | Sobra a Quimera feita só de Dádivas, que o V4 permite ("Dádivas de dois Doadores", v4pt:418) e que não tem "próprio Caminho". → C8 |
| D11 | Resolvido | §8.1, §8.4, §8.6 e l. 9 | A §8.2 ficou falsa pelo Desempenho de Palco (A3). → C3 |
| D12 | Resolvido na §3 | Nenhum ID na §3 PT ou EN | Sobra "(V1-0035)" dentro da célula da Escuridão no Anexo A, tabela que o próprio anexo manda para o livro. → C6 |
| D13 | Resolvido | §3.6, Alcance, com o nome completo da escala | Não |
| D14 | Resolvido | §3.12, teto pela reserva; §2; §5.4 ("Rolagens = a reserva"); B.3 | Não. A §5.4 confere: 91, 86, 63, 61 e 52% |
| D15 | Resolvido | "Defeito" / "Flaw" | Não |
| D16 | Resolvido | Ex. 2 (500 m), 5 (sala = 1), 7, 11, 12 (custo escrito; 87%), 13 (Pilar Estelar torcido; 86%), 14 (23/12/5%), conferidos nas fontes e no motor | Não |
| D17 | Resolvido | §1.1, §1.4 e B.3 dizem que é escolha da 2.0 | Menor: o B.3 diz "as leis do misticismo", e só a Similaridade baixa a dificuldade. → C9 |
| D18 | Resolvido | §3.10: "uma vez por natureza" (Ex. 9 coerente) | Não |
| D19 | Resolvido | (a) §3.2, sem "vizinhos" desde o `7e2ae09`; (b) Encobrir com Engano e Roubo; (c) "estudo de adaptação, princípio 12"; (d) Ex. 1; (e) Ex. 6 sem a sombra | Não |
| D20 | Resolvido | §3.7, Permutabilidade: "não contam como já passadas" | Não |

## 5. Contas refeitas
- **§5: 85 células, 0 divergência** (`saida_secao5_r3.txt`). A razão dif. 7 / dif. 10 da §5.2 confere: 0,42, 0,18, 0,05 e 0,01.
- **§6: 15 exemplos, 0 divergência** (`saida_exemplos_r3.txt`):
  - as faces das 25 rolagens dão o resultado escrito, com FC nos Ex. 6 e 13d;
  - todas as P conferem: 88/69, 62, 35, 17, 22, 9,0/70, 17, 50, 30, 49/89, 42, 54 e 41;
  - as alocações somam o total;
  - as resistências dos Ex. 4, 7, 9 e 14 batem com a tabela de rebaixamento;
  - Ex. 12: 87,0% em 6 rolagens; Ex. 13: 86,3%; na dificuldade 10, média 1,42 e 24,1% de FC; lição: 99,8%.
- **Boxes da §3.8:**
  - golem: 10 dados contra 6 dão 2 sucessos, e o custo escrito não baixa a dificuldade;
  - Furto: o Saqueador tira 4 contra 4 e o vigia 1 contra 3; sobram 3 líquidos;
  - "com 1 dado nunca 3" é verdade (máximo 2);
  - a parada do vigia e a dificuldade por piso conferem com rb_pt:4606 e 411;
  - os dados do golem conferem com v2pt:981.
- **Reservas usadas** (tabela de rb_pt:2492–2507): Ex. 1 (2), Ex. 6 (3), Ex. 12 (9), Ex. 13 (12) e as da §5.4 conferem; os investimentos máximos, arredondados para cima, também.

## 6. §3-EN × §3 PT
- **Números:** iguais nas 13 subseções.
- **Regras:** li as duas lado a lado, item por item, e não achei regra a mais nem a menos. As subseções novas desde a R2 (3.5, 3.8 "As written", os boxes e 3.12 "Modifiers") dizem o mesmo.
- **Termos do `rb_en` conferidos:**
  - Law of Similarity e Law of Contagion;
  - medium (rb_en:3215 e a tabela de rb_en:3221–3224);
  - When distance does not count;
  - Reduce the difficulty of a future roll;
  - Converting successes into bonuses;
  - Perception + Initiative e Steal (rb_en:4578);
  - Recipient (34 vezes no v4en), Boon, Flaw e Sealed Artifact;
  - Talisman Bestowal of the Western Continent;
  - Golem Creation e Artificial Life Creation.
- **Diferença de termo:** "an object in regular use" (§3.5 EN). O `rb_en` diz "an object of personal use" (rb_en:3213) e "An object of personal and constant use" (rb_en:3223). → C1

## 7. Defeitos novos

**A** impede 95; **B** é menor.

| ID | Grav. | Local exato | Defeito |
|---|---|---|---|
| A1 | A | §3.5 PT, 1º parágrafo (l. 86), e EN (l. 312); amostras `motor/amostras.py`, `p_criando`, frase "Todo modificador…" | "Nenhum gesto, objeto ou preparo torna o efeito mais fácil", e logo abaixo "−1 com … o retrato ou a boneca". Os dois textos se contradizem. A frase também não separa a conjuração das ferramentas da adivinhação e do ritual do Cap. 6 (bola de cristal, espelho, componentes), que os Volumes premiam. |
| A2 | A | §3.4 PT e EN (lista de quando a assinatura soma) | Nada impede que o que o livro dá aos testes da Habilidade-assinatura entre no Teste de Sequência que a soma: o Incremento no modificador de testes de habilidade (−1 na Seq. 7, −2 na 4, −3 na 1; rb_pt:2441, 2520); o Arquétipo compatível ou idêntico (−1 ou −2 em "todo teste de Atuação", rb_pt:1084–1085); os +Xd de habilidades em testes de Atuação (Palhaço, v1pt:45). Lido assim, Atuação e Ocultismo voltam a ser focos de até −3 em toda conjuração, e a §5 deixa de valer. A §3.3 ("na dúvida, a mais favorável ao conjurador") empurra o narrador para essa leitura. |
| A3 | A | V1, Mestre dos Truques, Desempenho de Palco (v1pt:173 / v1en:243); §1.2; §8.2; §8.4 | A atuação baixa a dificuldade de "qualquer efeito seu usado como parte de um número encenado". Não há item, o §8.4 diz que o resto dos Volumes não muda, e o §1.2 e a §8.2 afirmam o contrário. |
| A4 | A | §3.7 PT e EN (falta um item); §3.8, Variação | Os poderes do próprio Caminho que copiam ou tomam poder de outro (Registro, Imitação, Sifonamento) não têm regra. Pela §3.8, a variação deles amplia efeito de outro Caminho. |
| A5 | A | Anexo A, linha Caminho da Escuridão, coluna Domínios (PT) | "Corpo Espiritual (V1-0035)": ID de item numa tabela que o anexo manda para o livro. Fere o critério (e). |
| B1 | B | §5.2, 2º parágrafo | "derruba esse risco pela metade ou mais … com −3" vale só para quem investe 3 pontos, que é Místico ou Misto da Seq. 7 em diante ou Corpóreo da Seq. 6 em diante. Com −1 e 3 ou 4 dados, o risco cai para 0,69–0,78 do que era. |
| B2 | B | §3.5 PT e EN, frase do Contágio | Contradiz a Infusão de Sonhos (−2 com objeto pessoal do alvo, v1pt:329) e não remete às penalidades de intermédio (−1 e −3 dados). Na EN, "in regular use" deveria ser "of personal use". |
| B3 | B | `erratas.jsonl`, E19; `correcoes_erratas.jsonl`, E19; X-0020, campos "problema" e "porque"; `textos_novos_pt.md`, l. 40 | Restos de foco fora do Cap. 5: (1) a E19 antiga, "Focos e modificadores / Focuses and modifiers", fica em `erratas.jsonl` até o `juntar_correcoes.py` ler o lote r3; (2) o X-0020 diz "se somaria à Ligação mística da 2.0" e "tira da conjuração o desconto por objeto"; (3) o exemplo de `textos_novos_pt.md` usa "(Focos e modificadores)". |
| B4 | B | E10 EN (`erratas.jsonl`) × §3-EN 3.8, Variação | Duas frases diferentes entre textos aprovados. |
| B5 | B | §3.7, Quimera, PT e EN | Não cobre a Quimera feita só de Dádivas. |
| B6 | B | §3.7, "Só o próprio Caminho", PT e EN | Não diz se o poder de outro ser que age sobre o personagem (habilidade de aliado; Máscara de Solomon no rosto de outro) é "de fora do Caminho" e fica fora do efeito improvisado. |
| B7 | B | Anexo B.3, Focos; §1.4 | O B.3 diz "as leis do misticismo do Cap. 6", mas só a Similaridade baixa a dificuldade. O §1.4 diz "pedida pelo autor"; o autor pediu o fim do objeto que ajuda, e a restrição da Similaridade decorre disso. |
| B8 | B | §8.5 | A Similaridade com boneca ou retrato e o Anel de Lilith são as duas ajudas ligadas a objeto que sobram, e não estão na lista do que precisa do aval do autor. |

## 8. O que corrigir (texto pronto)

### C1 — §3.5, abertura, Similaridade e Contágio (A1, B2). PT, EN e amostras p. 88.
**PT.** Trocar a frase de abertura por:
> Todo modificador soma no mesmo teto do livro: no máximo −3, e nenhuma dificuldade abaixo de 3 (Apêndice A). Não existe foco de conjuração: o poder sai da característica, e nenhum gesto, preparo ou objeto torna o efeito mais fácil. A única exceção é a imitação fiel do alvo, que não ajuda quem conjura: só liga o efeito àquele alvo (Lei da Similaridade, abaixo). As ferramentas do misticismo (cartas, pêndulo, bola de cristal, velas e componentes) servem à adivinhação e ao ritual do Cap. 6, que não são Efeito Beyonder. Na conjuração, baixa a dificuldade só o que segue, e tudo cabe no mesmo teto:

Item Similaridade:
> - **Lei da Similaridade** (Cap. 6): −1 com uma imitação fiel do alvo, como o retrato ou a boneca que o representa. Vale só contra aquele alvo.

Item Reduções escritas, acrescentar ao fim:
> Cada redução escrita vale só onde a habilidade a põe.

Parágrafo do Contágio:
> A Lei do Contágio não baixa a dificuldade, salvo quando a habilidade escrita diz isso (como a Infusão de Sonhos): com intermédio (sangue, cabelo, objeto de uso pessoal, nome verdadeiro), a distância deixa de contar para adivinhação, sonho e comando (Quando a distância não conta, Cap. 4), com as penalidades de intermédio da Lei do Contágio (Cap. 6).

**EN.** Opening:
> Every modifier falls under the book's single ceiling: at most −3, and no difficulty below 3 (Appendix A). There is no casting focus: the power comes from the characteristic, and no gesture, preparation or object makes the effect easier. The only exception is a faithful imitation of the target, which does not help the caster: it only ties the effect to that target (Law of Similarity, below). The tools of mysticism (cards, pendulum, crystal ball, candles and components) serve the divination and the ritual of Ch. 6, which are not Beyonder Effects. In a casting, only the following lowers the difficulty, and all of it falls under the same ceiling:

Similarity:
> - **Law of Similarity** (Ch. 6): −1 with a faithful imitation of the target, such as a portrait or a doll that stands for them. It only works against that target.

Written reductions, add at the end:
> Each written reduction applies only where the ability places it.

Contagion:
> The Law of Contagion does not lower the difficulty, unless a written ability says so (such as Dream Infusion): with a medium (blood, hair, an object of personal use, the true name), distance stops counting for divination, dreams and command (When distance does not count, Ch. 4), with the medium penalties of the Law of Contagion (Ch. 6).

Aplicar o mesmo texto PT em `motor/amostras.py` (`p_criando`: o parágrafo "Todo modificador…", a lista `modificadores` e o parágrafo do Contágio). Na nota de termos do EN, trocar "an object in regular use" por "an object of personal use".

### C2 — §3.4, a assinatura entra só como dados (A2). Novo item, depois de "Os Dados de Sequência da Forma…".
**PT:**
> - A assinatura entra só como dados. O Teste de Sequência não vira teste daquela Habilidade: o que o livro dá aos testes dela (o Incremento no modificador de testes de habilidade, Cap. 4; o desconto do Arquétipo compatível ou idêntico em testes de Atuação, Cap. 3; os dados que uma habilidade dá a testes de Atuação, Ocultismo ou outra) não entra no Teste de Sequência.

**EN:**
> - The signature Ability adds dice only. The Sequence roll does not become a roll of that Ability: whatever the book grants to its rolls (the Increase in the ability roll modifier, Ch. 4; the Compatible or Identical archetype discount on Acting rolls, Ch. 3; the dice an ability grants to Performance, Occult or other rolls) does not enter the Sequence roll.

A §5 não muda, porque foi calculada assim. No construtor (§7, item 3), mostrar "a assinatura soma só dados".

### C3 — Volume I, Desempenho de Palco (A3). Item novo X-0023, e ajustes na §8 e na l. 9.
**X-0023**, V1 › Caminho da Porta › Seq. 8 Mestre dos Truques › Desempenho de Palco (v1pt:173 / v1en:243).
- PT: trocar "e qualquer efeito seu usado como parte de um número encenado recebe -1 na dificuldade, pois espectadores que acreditam estar vendo um truque não oferecem resistência consciente." por "e qualquer efeito seu usado como parte de um número encenado conta um degrau abaixo na Manifestação (Manifestação e Exposição, Livro de Regras, Cap. 5), pois os espectadores acreditam estar vendo um truque."
- EN: replace "and any effect of his used as part of a staged act receives -1 to the difficulty, since spectators who believe they are watching a trick offer no conscious resistance." with "and any effect of his used as part of a staged act counts one step lower on Manifestation (Manifestation and Exposure, Rulebook, Ch. 5), since the spectators believe they are watching a trick."
- A âncora EN ainda usa "his"; a E05 troca os pronomes depois, como ela mesma manda.
- O efeito que o item preserva é a ideia do Volume: o truque passa por número, como o Disfarçar da §3.9, sem teste. A atuação sai como redutor. O Ex. 3 não muda, porque a Queimadura ali não é número encenado.

**No documento:**
- §8.4: "Volume IV (Golpe Quimérico, l. 437), Volume III (Anel de Lilith) e Volume I (Desempenho de Palco), pelos itens X-0019 a X-0023 da lista".
- l. 9: "salvo o Golpe Quimérico (Volume IV), o Anel de Lilith (Volume III) e o Desempenho de Palco (Volume I)".

Se o autor preferir manter o −1, a alternativa é escrever no §1.2 e na §8.2 "salvo a habilidade escrita que o diga, como o Desempenho de Palco". Essa saída contraria o pedido de 12h11, e por isso não a recomendo.

### C4 — §3.7, poder copiado ou tomado (A4). Novo subitem de "Só o próprio Caminho", depois de Troca de Caminho.
**PT:**
> - **Poder copiado ou tomado** (o Registro do Escriba, a Imitação do Polímata, o Sifonamento de Poderes do Erro e afins): é habilidade escrita do próprio Caminho, e o efeito copiado ou tomado vale como essa habilidade diz. Ele não recebe variação nem serve de base para efeito improvisado ou conjuntivo. Quando a habilidade de cópia manda rolar o Teste de Sequência, a assinatura é a do Caminho de quem copia.

**EN:**
> - **Copied or taken power** (the Scribe's Recording, the Polymath's Imitation, the Error's Power Siphoning and the like): it is a written ability of the character's own pathway, and the copied or taken effect works as that ability says. It takes no Variation and is no basis for an improvised or conjunctive effect. When the copying ability calls for a Sequence roll, the signature Ability is that of the copier's pathway.

No §8.1, acrescentar à lista do que deixa de existir: "variação e improviso sobre efeito copiado ou tomado de outro Caminho".

### C5 — §5.2, segundo parágrafo (B1). Texto do documento, só em PT.
> Num efeito duas ou mais Sequências acima (dificuldade 10 da tabela), cerca de uma tentativa em quatro traz Ricochete com gatilho estrutural, em qualquer Sequência. A Espiritualidade investida baixa esse risco, porque a Falha Catastrófica é medida na dificuldade final. Com 3 a 5 dados, −1 o deixa em 0,6 a 0,8 do que era; −2, em 0,3 a 0,6; −3, abaixo da metade. Nas Sequências 9 e 8, o investimento máximo é 1 ou 2, e por isso esticar ali continua caro. É esse o motivo para investir antes de esticar.

### C6 — Anexo A (A5)
Na linha do Caminho da Escuridão, coluna Domínios (PT), trocar "Corpo Espiritual (V1-0035)" por "Corpo Espiritual". Na frase acima da tabela, acrescentar: "A Escuridão inclui Corpo Espiritual (V1-0035)."

### C7 — E10 EN (B4)
Registrar a E10 em `correcoes_erratas_r3.jsonl`, com o EN (1) igual ao do documento:

> Variation: the character rolls at the written difficulty. The first success pays for the package, and the extra successes buy changes from the tables (more targets, more duration, more damage). The ceiling of each casting is the usual set of locks (Locks that still apply): the Range Scales, the minimum Sequence of each condition, and the ability's verb. Within them, the Narrator may set a lower ceiling for an ability whose package is already large, and states it before the roll. If the Variation changes the verb, it stops being a Variation and becomes an improvised effect.

"Variation" com maiúscula segue a §4.

### C8 — §3.7, Quimera e poder de outro ser (B5, B6). PT e EN.
**Quimera.** Trocar "fora do Golpe, a Quimera conjura no próprio Caminho como qualquer Beyonder." por:
- PT: "fora do Golpe, a Quimera conjura no próprio Caminho como qualquer Beyonder; a Quimera feita só de Dádivas segue a regra do Receptor."
- EN: "outside the Strike, the Chimera casts in their own pathway like any Beyonder; a Chimera made only of Boons follows the Recipient rule."

**Poder de outro ser.** Depois de "ele rola só os pontos de Sequência.", acrescentar:
- PT: "O poder de outro ser que age sobre o personagem (a habilidade de um aliado, o artefato que outro porta, como a Máscara de Solomon) não é fonte do personagem: vale como o próprio texto diz, dentro do teto de −3."
- EN: "The power of another being acting on the character (an ally's ability, an artifact someone else bears, such as Solomon's Mask) is not the character's own source: it works as its own text says, within the −3 ceiling."

É uma escolha. Mantém o jogo em grupo da 1.2: a tabela de Bônus já dá dados a aliados. Se o autor quiser o contrário, troque "vale como o próprio texto diz" por "só vale em habilidade escrita".

### C9 — Texto do documento: §1.4, Anexo B.3, §8.5 e restos de foco (B3, B7, B8). Só em PT.
- **§1.4:** trocar "Esta é uma escolha da 2.0, pedida pelo autor" por "Esta é uma escolha da 2.0, que decorre do pedido do autor".
- **B.3, Focos:** trocar "e o que baixa a dificuldade é a Espiritualidade investida e as leis do misticismo do Cap. 6" por "e o que baixa a dificuldade é a Espiritualidade investida e a Lei da Similaridade (Cap. 6)".
- **§8.5, acrescentar:**
  - "as duas ajudas ligadas a objeto que ficam, ambas com raiz no cânone: a Lei da Similaridade (−1 com retrato ou boneca do alvo, só contra ele; a alternativa é deixá-la só no ritual e na adivinhação do Cap. 6) e o Anel de Lilith (+1 dado em habilidades da Lua, X-0021)";
  - "o Desempenho de Palco sem o −1 (X-0023)".
- **X-0020, campo "problema":** trocar "que se somaria à Ligação mística da 2.0" por "que se somaria à Espiritualidade investida". Campo "porque": trocar "tira da conjuração o desconto por objeto e por gesto" por "tira da conjuração o desconto por gesto e pelo objeto que imita só o efeito; fica só a imitação fiel do alvo".
- **`erratas.jsonl`:** rodar `scripts/juntar_correcoes.py` antes do Portão 1, para a E19 r3 substituir a antiga, que ainda diz "(Focos e modificadores)". Em `textos_novos_pt.md`, l. 40, trocar o exemplo "(Focos e modificadores)" por "(Modificadores)".

## 9. O que não verifiquei
- **As fontes de Mago do Anexo B.** Ficam fora do cânone de LotM.
- **O site e o Compêndio reais.** A §7 é especificação.
- **As outras linhas de `livros-1000.jsonl`.** Busquei foco, Atuação, Preparo e Ligação mística em todas; só li por inteiro as que citam `efeitos-v2` ou que o documento absorve.
- **A WebFetch da wiki.** Foi recusada por lista de URLs permitidas. As páginas *Door Pathway* e *Door Pathway/Abilities* vieram pelo Firecrawl; as outras, das cópias locais em `wiki/`.
- **O cânone do Escriba, do Polímata e do Sifonamento.** Conferi só o da Porta (Registro do Escriba). Para o Polímata e o Sifonamento me baseei no texto dos Volumes. A regra C4 vale para os três sem depender do cânone.

## 10. Arquivos
- `verificacao/r3/notas_efeitos_r3.md`: este arquivo.
- `verificacao/r3/ferramentas_efeitos/`:
  - `r3_motor.py`, `r3_secao5.py`, `r3_exemplos.py`, `r3_mesa_baixas.py`, `r3_texto.py`, `r3_erratas.py`, `r3_itensX.py` e `r3_amostras.py`: os scripts desta rodada;
  - `saida_*_r3.txt`: as saídas;
  - `r2_*.py`, `dados.py`, `efeitos_verif.py`, `exemplos_verif.py` e `q.py`: cópias das rodadas anteriores, não alteradas.
- `verificacao/r3/wiki_web/Door_Pathway.md` e `Door_Pathway_Abilities.md`: as páginas da wiki lidas pelo Firecrawl.
