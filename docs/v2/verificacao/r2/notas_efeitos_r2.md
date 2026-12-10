# Notas do verificador, rodada 2 — `efeitos-v2.md`

Objeto: a versão do commit `a25643c` (10/12/2026, "Efeitos 2.0 refeitos a partir de LotM"). Sou verificador independente. Não alterei nenhum arquivo fora de `verificacao/r2/`.

## 0. Como verifiquei
- **Contas.** Escrevi um motor novo, `ferramentas_efeitos/r2_motor.py`. Ele conta os resultados com inteiros exatos (pesos em 10^n), não reaproveita o `dados.py` da rodada 1 e tem conferência por Monte Carlo. As regras são as da 2.0: o 10 vale 2 sucessos em qualquer dificuldade, o 1 vale −1, e Falha Catastrófica é nenhum dado na dificuldade com pelo menos um 1.
  - `r2_secao5.py` lê as tabelas da §5 direto do arquivo e refaz as 85 células.
  - `r2_exemplos.py` refaz os 15 exemplos dado a dado, com as chances, as somas e as resistências.
  - `r2_texto.py` compara os números da §3 PT e da §3-EN subseção por subseção, procura referências internas no texto de livro e confere o Anexo A com `rb_pt` e `rb_en`.
  - `r2_ricochete.py` mede o Ricochete nas habilidades escritas.
  - As saídas estão em `ferramentas_efeitos/saida_*.txt`. Usei os scripts da rodada 1 só como referência, sem alterá-los.
- **Texto.** Li o documento inteiro e as fontes que ele toca:
  - no Livro de Regras, os Caps. 4 (tabelas Os 22 Caminhos, Distribuição dos caminhos e Escalas de Alcance), 5, 6 (Leis, Permutabilidade, Magia Ritualística), 7 (Itens místicos e Artefatos) e 9 (Perda de Controle);
  - no Volume IV, l. 23–476 (Dádiva, Receptor, Quimera);
  - no Volume III, as fichas que mexem no teste de Sequência do portador;
  - nos Volumes I e II, cada habilidade citada nos exemplos.
- **Decisões.** Conferi todos os itens de `livros-1000.jsonl` e de `erratas.jsonl` que citam `efeitos-v2`, além de `decisoes_2.0.md` e `questoes-abertas.md`.
- **Cânone.** Usei só a LotM Wiki (Fandom): as páginas *Lilith's Ring* e *Solomon's Mask*, lidas pela web, e as cópias locais *Laws of Mysticism* e *Pathways*.
- **Histórico.** Li o `git log` e o `git diff` do arquivo, de `327c945` a `a25643c`.

## 1. Notas

| Critério | R1 | R2 | Por que o desconto |
|---|---|---|---|
| (a) evidência confere | 95 | **80** | Todas as contas conferem: 85 células da §5 e os 15 exemplos, com faces, resultado, P, soma das alocações e resistências. O que cai é a evidência de texto e de cânone. O Ex. 13 parte de uma premissa falsa (o Eremita tem a Ocultação Estelar). O Ex. 2 dá 50 m para a Percepção da Seq. 8, que é 500 m. O Ex. 5 usa a Piroquinesia anterior à RB-0046. Os Ex. 11, 12 e 7 descrevem errado a habilidade escrita (custo, oposição, pacote). Três afirmações de cânone não batem com a wiki: Similaridade, objetos que emprestam poder e Dádiva sem característica (D16, D17). |
| (b) problemas reais | 90 | **90** | O pedido do autor e os 10 itens da R1 são problemas reais, e o texto os ataca. Continua o desconto da R1: Exposição por cidade e Massa respondem a queixas que a 1.2 não registra. |
| (c) resolve sem criar outro problema | 70 | **70** | Os 11 problemas da R1 foram resolvidos. Mas a correção do item 7 criou o Ricochete pela dificuldade escrita, que pune o Seq. 0 por usar o próprio poder (D4). A mudança de 10/12 deixou o Receptor de Dádiva sem Caminho (D9) e o §8 falso (D11). A pergunta do domínio ficou inalcançável pela letra (D1). Faltam regras de desempate na classificação (D2, D3), o Alcance contradiz a Escada (D13) e o ritual para si mesmo e a Lei da Similaridade do Cap. 6 continuam valendo (D6, D7). |
| (d) cânone, pedido, termos, decisões | 80 | **70** | Quatro erratas aprovadas que reescrevem trechos deste mesmo texto não entraram: E09, E10, E17 e E19 (D5). O Ex. 5 contraria a RB-0046 aceita. O termo fixo Defeito/Flaw virou "efeito negativo" (D15). O pedido do autor está cumprido na oficina, mas não no livro (§2 abaixo). O teto de rolagens do ritual é Mago ao pé da letra (D14). |
| (e) pronto para aplicar | 70 | **75** | A §3-EN existe e diz o mesmo que a PT, número por número (13 de 13 subseções). Mas o texto de livro ainda carrega IDs da lista, das erratas e frases de bastidor (em nove das 13 subseções, nas duas línguas). Cita um "Anexo A" que o livro não tem, um "Índice de Habilidades" que não existe e um "procedimento de Autoridades" que não é nome do livro (D12). Faltam os textos que a regra nova exige fora do Cap. 5: Cap. 6, Volume IV l. 437, Volume III (C4, C5, C7, C8). Faltam também os textos das erratas E09, E10, E17 e E19. |
| (f) jogável e equilibrado | 70 | **75** | Melhorou: tabela de rebaixamento, regra de alcance, ritual completo e exemplos corretos na conta. Na mesa, o narrador ainda para em quatro dúvidas: qual Sequência do patamar vale, qual versão da habilidade conta, se o Seq. 9 age à distância e se várias condições pedem uma resistência só. O Ricochete cobra do Semideus e do Deus o uso do próprio poder (D4), e o Receptor de Dádiva perde a oficina (D9). |

## 2. O pedido do autor (10/12)

> "um Beyonder não pode conjurar efeitos de outro Caminho, e também não faz sentido um Beyonder portando um objeto que o ajude a conjurar coisas. Foque apenas em LotM, se inspirando em Mago, porém nunca literalmente."

### 2.1 Veredito
**Cumprido no texto da oficina; não cumprido no livro como um todo.**

Na §3 (PT e EN), nos exemplos, na ficha, no construtor e nos anexos, não há mais domínio emprestado nem foco de objeto. Mas três regras que o próprio documento manda aplicar continuam abrindo as duas portas que o autor quer fechar: o Cap. 6 do Livro de Regras (ritual de qualquer caminho e Lei da Similaridade), uma ficha do Volume III e o Volume IV, l. 437. Sobrou também uma peça de Mago copiada ao pé da letra (o teto de rolagens do ritual).

### 2.2 O que está cumprido

| Parte | Situação | Onde |
|---|---|---|
| §3 PT | Cumprido | 3.2 ("nenhum Beyonder age sobre domínio de outro Caminho"); 3.3, pergunta 3; 3.4 (saiu a assinatura do domínio emprestado); 3.5 ("Nenhum objeto entra como foco"; saiu o Instrumento do Caminho; o Preparo ficou sem objetos); 3.7 ("Só o próprio Caminho"). |
| §3-EN | Cumprido, igual à PT | 3.2, 3.3, 3.5, 3.7 ("There is no borrowed Domain"; "No object counts as a focus"). |
| §4 vocabulário | Cumprido | Saíram "Instrumento do Caminho", "Domínio emprestado" e "Escada de Verbos". |
| §6 exemplos | Cumprido | O Ex. 9 trocou a semente-instrumento por 1 de Espiritualidade. Nenhum exemplo usa objeto como foco: a fotografia (Ex. 1) e a sombra (Ex. 6) são elo com o alvo, e o boneco da Bruxa (Ex. 10) é a Maldição escrita do V2, l. 91. |
| §7 ficha e site | Cumprido | "Ligações guardadas" no lugar de focos guardados; o construtor "mostra só os domínios do Caminho do personagem". |
| Anexo A | Cumprido | 22 linhas iguais às do RB PT e EN (com V1-0035 e X-0001), conferidas por script. |
| Anexo B | Cumprido em parte | B.3 lista o que ficou de fora, mas ver 2.5 e 2.6. |
| Amostras (pp. 88–89) | Cumprido | Mesmo texto da §3 (`motor/amostras.py` no commit `a25643c`, l. 405–470; a árvore tem mudanças de leiaute ainda não commitadas, de outro trabalho, que mantêm o texto). O defeito D1 se repete ali. |

### 2.3 O que ainda deixa conjurar efeito de outro Caminho
1. **Ritual dirigido a si mesmo (Cap. 6).** O Cap. 6 diz: "Um ritual produz um Efeito Beyonder, pelas regras de Criando Efeitos (Cap. 5), e pode produzi-lo de qualquer Sequência e de qualquer caminho, inclusive de caminhos que o personagem não trilha" (rb_pt:3646; quadro rb_pt:3636; rb_en:3608 e 3618). "O próprio praticante" é um dos alvos de ritual da tabela (rb_pt:3685). A §3.7 só tira da oficina o ritual "que pede ajuda a um ser superior". O ritual para si mesmo continua produzindo efeito de outro Caminho, e quem age nele é o próprio personagem. A pergunta 3 ("nenhum … ritual muda isso") contradiz o Cap. 6 sem mudar o texto dele. → **C4**
2. **Golpe Quimérico (Volume IV, l. 437 PT e EN).** O texto diz "faz numa só ação um Efeito Beyonder de cada Caminho que carrega". O documento não traz o texto novo; a contradição ficou só em `questoes-abertas.md`. → **C8**
3. **Poder de outro Caminho rolado com a parada do portador (Volume III).** A Carta de pôquer (v3pt:7094: Frio dos Mortos do Zumbi e Possessão do Espectro, "teste de Sequência do portador") e a luva de Sharron (v3pt:7768, Caminho da Morte) rolam com os pontos de Sequência de quem porta. Pela §3.4 ("Vale para … habilidade escrita que peça teste de Sequência"), a assinatura e os focos do portador entrariam num poder de outro Caminho. → **C6**

### 2.4 O que ainda deixa objeto ajudar a conjurar
1. **Lei da Similaridade (Cap. 6).** "Quando o praticante monta uma imitação convincente da causa, o Narrador reduz em 1 a dificuldade do teste do efeito", com os exemplos "uma boneca que recebe o alfinete, um desenho que recebe o fogo" (rb_pt:3235–3237; quadro rb_pt:3145; rb_en:3207–3209 e 3117). É desconto por objeto na conjuração. Ele fica fora da §3.5 e se soma à Ligação mística, que cita a mesma lei. → **C5**
2. **Anel de Lilith (Volume III).** "+1 dado em testes sociais de Aparência e nos testes de Sequência" (v3pt:6437; v3en:7614). A §3.7 diz que o artefato "não abre domínio … nem reduz dificuldade", mas não fecha dados: o anel ajuda a conjurar qualquer coisa. A wiki diz só "increasing the wearer's condition and corresponding Beyonder abilities" (*Lilith's Ring*). → **C6, C7**
3. **Itens místicos e Talismã Conferidor.** Talismã, amuleto e "ferramenta mística" (rb_pt:4350–4351), os itens místicos do Volume III e o Talismã Conferidor (v4pt:264–270) não aparecem na lista da §3.7. "Ferramenta mística" não tem definição: um narrador pode lê-la como o foco que saiu. → **C6**
4. **Máscara de Solomon** (v3pt:5140, "+3 dados no próximo teste de Sequência" de um aliado). A wiki confirma "magnify effects of allied powers". Não é o portador ajudando a si mesmo: é o poder do artefato agindo sobre outro, como o de qualquer Beyonder. Fica a critério do autor; a regra C6 cobre o caso.

### 2.5 Estrutura de Mago que sobrou sem raiz em LotM
- **Teto de rolagens do ritual = Determinação máxima efetiva + pontos de Sequência (§3.12), mais "+1 na dificuldade" por rolagem vazia.** O próprio Anexo B.1 descreve a regra de Mago: "Máximo de rolagens = Força de Vontade + Arete; cada rolagem falha soma +1 na dificuldade". É a mesma regra com os nomes trocados. O B.3 diz que dos rituais ficou "só como ideia", e a §2 dá como raiz "Magia Ritualística (Cap. 6); errata E03", que não tem nem teto de rolagens nem dificuldade crescente. A saída é barata: tirar o teto não muda nenhum número, porque a reserva de Espiritualidade é o limite em todos os casos da §5.4 e nos Ex. 12 e 13 (`saida_secao5.txt`, linhas "sem o teto"). → **C12**
- **Aceitáveis, porque têm raiz declarada em LotM ou no livro:**
  - Manifestação discreta, visível e flagrante (0, +1, +2): a mesma forma do coincidente e vulgar de Mago, mas mede Exposição, não dificuldade nem Paradoxo, e a raiz é o sigilo e as Igrejas.
  - Contra-efeito: "cada sucesso cancela um" já existe no livro (RB-0064 e trava 2 de Imposição de condições).
  - Verbos por patamar: os cinco patamares são os de LotM, e os verbos não são os níveis de Mago.
- **Nota de termos EN:** "Foci: … é o plural usado em Mage: The Ascension". Justificar o termo por Mago é desnecessário (é o plural inglês comum), e a errata E19 aprovada usa "Focuses and modifiers". → **C3**

### 2.6 Afirmações de cânone que não batem com a wiki
- **§1.1:** "Todo poder de um Beyonder vem da característica … Não há … objeto que empreste poder." Falha em três pontos:
  - o Receptor não tem característica (v4pt:31; wiki *Pathways*: "Boons and Beyonder Characteristics from Neighbouring Pathways");
  - Artefatos Selados emprestam poder por definição;
  - o Anel de Lilith aumenta "corresponding Beyonder abilities".
- **§1.4:** "As Leis da Similaridade e do Contágio ligam o efeito ao alvo … O elo é do alvo." A wiki diz que a Similaridade é "an effect resembles its cause … One can produce any effect he desires merely by imitating it", e o RB segue a wiki (boneca, desenho, gesto). Só o Contágio é elo com o alvo.
- **Anexo B.3:** "Em LotM nenhum objeto conjura" tem o mesmo problema.
- A regra do autor pode e deve ficar. Só precisa ser dita como escolha da oficina, não como fato do cânone. → **C14**

## 3. O que ficou fora da oficina: coerência com o Livro de Regras e os Volumes

| Fonte | O que a §3.7 diz | O que os livros dizem | Situação |
|---|---|---|---|
| **Artefato Selado** (V3) | Faz o que a ficha diz, com custo e "efeito negativo"; não abre domínio nem reduz dificuldade. | V3: "Quem rola é o artefato: o portador não gasta Espiritualidade para baixar a dificuldade" (v3pt, O Efeito Principal em jogo). Mas o Anel de Lilith soma dados a todo teste de Sequência, e a Carta de pôquer e a luva de Sharron rolam a parada do portador. | Coerente na regra geral, com três brechas e o termo errado (Defeito). → C6, C7 |
| **Item místico** (Cap. 7; V3) | Não aparece. | "Um item místico é um Efeito Beyonder guardado em matéria" (rb_pt:4341); "ferramenta mística" sem definição. | Lacuna. → C6 |
| **Dádiva** (V4) | "Usam as habilidades escritas … Não servem de base para efeito improvisado." | Quem tem característica e Dádiva: coerente com o exemplo de Renata (v4pt:284). Quem só tem Dádiva: "Não há característica dentro do corpo" (v4pt:31); a Vantagem Dádiva Não Padrão dá "Todas as habilidades do Caminho" (v4pt:252). Os dez Caminhos do V4 não têm domínios (só a Tabela 4.4, com as assinaturas). | Lacuna: o Receptor puro fica sem Caminho próprio; a §1.1 e a §3.2 dizem que todo poder vem da característica. → C6 |
| **Quimera** (V4 l. 416–440) | Junta Dádiva e Quimera: só habilidades escritas. | l. 437: "um Efeito Beyonder de cada Caminho que carrega". O exemplo de Helena (l. 469) usa "uma maldição de Demoníaca e Trazer o Peso", duas habilidades escritas, o que combina com a leitura proposta em `questoes-abertas.md`. A l. 433 diz "Habilidades-assinatura: As de todos os perfis". | Contradição aberta no V4 e duas lacunas: se a Quimera conjura no próprio Caminho fora do Golpe, e qual assinatura vai em cada parada. → C6, C8 |
| **Ritual com entidade** (Cap. 6) | "Quem age é o ser invocado." | Coerente: "Ele não concede poder: ele pede emprestado, a alguém que tem" (rb_pt:3630). | Coerente com o ser invocado; incoerente com o ritual para si mesmo. → C4 |
| **Permutabilidade** (Cap. 6, RB-0068) | Conjura no Caminho atual; as habilidades do anterior valem como escritas, "sem improviso a partir delas". | "Mantendo os poderes originais" (rb_pt:3261, mantido pela RB-0068). | Coerente; a 1.2 deixava improvisar e a 2.0 não deixa, e o §8 não registra a mudança. Fica a dúvida se as Sequências do Caminho novo que o personagem não bebeu contam como "já passadas" na pergunta 1. → C6, C9 |
| **Talismã Conferidor** (V4) | Não aparece. | "Concede os poderes ligados à Sefirah da escola" (v4pt:270). | Lacuna menor. → C6 |

## 4. Pedidos da rodada 1

| # | Pedido | Situação | Prova | Criou outro problema? |
|---|---|---|---|---|
| 1 | Declarar a §3.12 como exceção à RB-0005 | **Atendido** | §3.12, 2º parágrafo; a RB-0005 aceita já cita "ritual de efeito, Cap. 5" entre as exceções | Deixou IDs internos no texto de livro (D12) |
| 2 | Anexo A com V1-0035 | **Atendido** | "Corpo Espiritual" / "Spirit Body", igual à V1-0035 aceita | Não |
| 3 | Ponto obrigatório × E18; Ex. 4, 9, 10, 14 | **Atendido** | §3.5; os quatro exemplos baixam 1 | Faltou a outra metade, o custo escrito, que a E19 aprovada já decide e o texto não incorporou (D5). Os Ex. 5 e 15 estão certos pela E19; os Ex. 11 e 12 não pagam o custo escrito (D16). |
| 4 | Ex. 14 e Ex. 6 | **Atendido** | Ex. 14 sem a cláusula dos mortais; Ricochete "com a força de dois sucessos" na §3.11 e no Ex. 6 | Ex. 14: frase da resistência imprecisa (D16) |
| 5 | Alcance e teto de Massa e Informação | **Atendido** | §3.6 "Alcance" e travas; §3.13 | O alcance gratuito contradiz a Escada no patamar baixo (D13); o Ex. 2 cita 50 m onde a tabela diz 500 m (D16) |
| 6 | Foco no ritual e rolagem perdida | **Atendido** | §3.12, itens Focos e Interrupção | Não |
| 7 | Ricochete na dificuldade escrita | **Atendido, mas a correção criou um problema** | §3.11 "a escrita na habilidade pronta e na variação" | A régua dos Volumes (8 nas Seq. 4–1, 10 na 0) passa a ser lida como "uma acima" e "duas acima": o Deus que usa o próprio poder tem 17–24% de gatilho estrutural por uso (D4) |
| 8 | Tabela de condição rebaixada | **Atendido** | §3.10, 23 condições em 18 linhas, nas faixas do RB (rb_pt Imposição de condições) | Falta dizer como se resiste a várias condições do mesmo efeito (D18) |
| 9 | Frase da §5.1 e média "com piso 0" | **Atendido** | §5.1 "a ordem pode inverter entre vizinhos"; "(com piso 0 …)" | Não |
| 10 | EN da §3 | **Atendido** | §3-EN completa; números iguais aos da PT nas 13 subseções (`saida_texto.txt`) | Herdou as referências internas (D12), e os textos EN das erratas E10, E17 e E19 não entraram (D5) |
| R1 §4 | Classificação lenta sem o site | **Em parte** | "Na mesa, a pergunta 1 é rápida…" | Remete a um "Índice de Habilidades do Volume" que não existe (D12) |

## 5. Contas refeitas
- **§5: 85 células, 0 divergências** (`saida_secao5.txt`):
  - 5.1: 40 células; P e média com piso 0, mais a média líquida entre colchetes;
  - 5.2: 16 células; a frase "com −3 cai para a coluna de dificuldade 7" confere (dif. 7 dividida por dif. 10: 0,42, 0,18, 0,05 e 0,01);
  - 5.3: 24 células;
  - 5.4: 5 rituais, com o modelo da §3.12: 91,1%, 86,3%, 63,1%, 60,5% e 51,8%; o Monte Carlo dá 91,1%, 86,4%, 63,3%, 60,7% e 51,5%.
- **§6: 15 exemplos, 0 divergências de conta** (`saida_exemplos.txt`):
  - as faces de todas as 23 rolagens dão o resultado escrito (FC nos Ex. 6 e 13d);
  - os P escritos conferem: 88/69, 72, 35, 26, 22, 4,7/80, 27, 50, 17, 49/89, 42, 54 e 41;
  - as alocações somam o total, e as resistências dos Ex. 4, 7 e 9 batem;
  - o Ex. 12 fecha em 9 rolagens com 92,6%, e o Ex. 13 com 86,3%; na dif. 10, média 1,42 e 24,1% de FC; com dif. 6, 99,8%.
- **Precisões de texto:**
  - §5.4 diz "uma em duas ou três"; as chances são 52% a 63%.
  - Ex. 14: dos 40% que tiram 2 ou mais, só 22,8% (exatamente 2) ficam Confusos; 12,0% (3) ficam Atordoados e 5,2% (4 ou mais) não dormem.

## 6. §3-EN × §3 PT
- **Números:** iguais nas 13 subseções (`r2_texto.py`).
- **Regras:** li as duas versões lado a lado, frase por frase; não achei regra a mais nem a menos.
- **Termos do `rb_en`:** todos conferidos (contagens em `r2_texto.py` e na busca da §0): Low Sequence, Mid Sequence, Demigod, Angel, twisted use, signature Ability, Pathway distribution, The 22 Pathways, additional Sequence dice, Converting successes into bonuses, Reduce the difficulty of a future roll, When distance does not count, spirituality wall, Preliminary rules, Effects beyond the tables, Subterfuge, Performance, Sleight of Hand, Nighthawks, Mandated Punishers, Stability roll, Sanity Penalty, structural trigger, effective maximum Determination, Stamina, Dexterity, Dodge, Casting Above the Sequence, Sefirotic Accommodation, Divine Medium, anti-divination e as 23 condições (com Grave → Serious).
- **Diferenças:**
  1. Na §3.6, a PT chama a escala de "Percepção" e a EN de "Perception, Communication and Divination". O nome do livro é "Percepção, Comunicação e Adivinhação" (rb_pt:2571 e 2578): a PT está incompleta.
  2. "Authority procedure" e "procedimento de Autoridades" não são nomes do livro; o nome é "Declaring an Authority" / "Declarando uma Autoridade" (rb_en:3041).
  3. Ambas trazem as mesmas referências internas (D12).

## 7. Defeitos novos, com local exato
Gravidade: **A** impede 95; **B** menor.

| ID | Grav. | Local | Defeito |
|---|---|---|---|
| D1 | A | §3.3 e §3-EN 3.3; amostras (`motor/amostras.py` l. 420–422) | "O Narrador responde, em ordem, e para na primeira resposta que decide." A pergunta 2 sempre decide, porque todo efeito tem verbo. Assim a pergunta 3 ("O domínio é do meu Caminho?"), que é a regra do pedido de 10/12, nunca é alcançada pela letra. |
| D2 | A | §3.3, pergunta 2 | "O patamar desse verbo … dá a Sequência do efeito", mas o patamar tem várias Sequências (7 a 5; 4 e 3; 2 e 1). Falta dizer qual vale; o Ex. 1 usa a primeira (9). |
| D3 | A | §3.3, pergunta 1; Ex. 9 × Ex. 14 | Não diz qual Sequência conta quando a habilidade é aprimorada em várias Sequências. O Ex. 14 usa a versão mais antiga (Poemas da Meia-Noite, Seq. 8). O Ex. 9 usa as do Druida (Seq. 5), embora a Catalisação de Sementes nasça na Seq. 7, com vinhas espinhosas que enredam (v2pt:948), e a Criação de Venenos na Seq. 6 (v2pt:966). Pela própria regra de "na dúvida, a mais favorável", o Ex. 9 partiria de 4. |
| D4 | A | §3.11 e §3-EN 3.11 (frase "medido pela dificuldade antes dos focos … a escrita na habilidade pronta"); §5.2; §7, item 6 | A régua dos Volumes dá 8 à habilidade das Seq. 4–1 e 10 à da Seq. 0 (V4, Referência rápida; ex.: Morte Conceitual, v1pt:1254). A tabela do Ricochete lê 8 como "uma acima" e 10 como "duas ou mais acima". Com isso, o Seq. 0 tem 17,1% (15 dados) a 24,1% (10 dados) de Falha Catastrófica por uso do próprio poder, cada uma com gatilho estrutural, e os Seq. 4–1 pagam Teste de Estabilidade 8 (`saida_ricochete.txt`). |
| D5 | A | §3.8 e §3.10, PT e EN | Erratas aprovadas que reescrevem este texto não entraram: **E19 (3)** (item "Como está escrita", com o custo escrito que não baixa a dificuldade); **E10 (1)(2)** (teto da Variação e box do golem); **E09 (2)** (box do Furto); **E17 (1)** (título "Resistindo a um Efeito Beyonder", frase de abertura e três itens finais). A E19 EN diz "Focuses and modifiers" e a §3-EN diz "Foci and modifiers". |
| D6 | A | §3.3, pergunta 3; §3.7; Cap. 6 (rb_pt:3636, 3646; rb_en:3608, 3618) | O ritual dirigido ao próprio praticante continua produzindo efeito "de qualquer caminho", e o Cap. 6 não muda (§2.3, item 1). |
| D7 | A | §3.5, Ligação mística; §1.4; Cap. 6 (rb_pt:3145, 3235–3237, 3815; rb_en:3117, 3207–3209, 3787) | A Similaridade do Cap. 6 dá −1 por objeto que imita a causa, se soma à Ligação mística e se contradiz dentro do próprio RB ("da causa" × "fiel do alvo"). A §3.5 também não diz se valem as penalidades de intermédio do Contágio (−1 dado para objeto de uso, −3 para objeto só tocado) quando a ligação faz a distância não contar. |
| D8 | A | §3.4; §3.7; v3pt:6437 / v3en:7614; v3pt:7094, 7768 | O artefato pode somar dados à conjuração (Anel de Lilith), e a parada do portador, com assinatura, rola poder de outro Caminho (Carta de pôquer, luva de Sharron). Item místico e Talismã Conferidor não aparecem na lista. |
| D9 | A | §1.1; §3.2, 1ª frase; §3.7, Dádiva; §7 (ficha e construtor) | O Receptor que só tem Dádiva não tem característica (v4pt:31) e fica sem Caminho próprio na oficina; os dez Caminhos do V4 não têm domínios. A §3.2 diz, como regra do livro, que o poder "vem da característica que ele bebeu". |
| D10 | A | §3.7, Dádiva e Quimera; V4 l. 433 e 437 | O texto do V4 contradiz a §3.7. Não está dito se a Quimera conjura no próprio Caminho fora do Golpe nem qual assinatura entra em cada parada. A proposta ficou só em `questoes-abertas.md`. |
| D11 | A | §8.1, §8.4, §8.6; l. 9 ("O que não muda") | "Todo efeito da 1.2 continua possível" e "Habilidades dos Volumes sem mudança de texto" ficaram falsos depois de 10/12. A lista de absorvidos não cita E09, E10, E17 e E19. |
| D12 | A | §3 PT e EN: 3.2, 3.3, 3.5, 3.6, 3.7, 3.8, 3.10, 3.12, 3.13; l. 3 | Referências que não são texto de livro: RB-0046, RB-0047, RB-0049, RB-0055, RB-0056, RB-0064, RB-0005, V2-0001, "errata E18", "errata E03", "como o autor decidiu", "que o autor aprovou", "aceitos na lista", "da 1.2". Mais: "Anexo A" (o livro não tem anexo, e o Apêndice A é a Classificação de Regras), "Índice de Habilidades do Volume" (não existe; a nota EN admite) e "procedimento de Autoridades". A l. 3 ainda diz que "o EN sai da tabela de vocabulário". |
| D13 | A | §3.6 "Alcance" × §3.2 (patamar baixo: "efeitos ao toque"; médio: "Projetar … levar o domínio à distância") | Um Seq. 9 que improvisa uma ação a 15 m tem dificuldade 6 pelo Alcance ou 10 pela Escada? A PT ainda tem o nome da coluna incompleto. |
| D14 | A | §3.12, Teto de rolagens e "Rolagem sem sucesso líquido"; §2, linha "Ritual de efeito"; §5.4, linha "Rolagens ="; Anexo B.3 | Mago ao pé da letra (§2.5). |
| D15 | A | §3.7 PT "com o custo e o efeito negativo dela"; EN "that sheet's cost and negative effect" | O termo fixo é Defeito/Flaw (rb_pt Cap. 7, "Efeito, Defeito e Protocolo"; "Flaw" aparece 333 vezes no v3en). |
| D16 | A | §6, Ex. 2, 5, 7, 11, 12, 13 e 14 | **Ex. 13:** a premissa é falsa. O Mestre das Constelações (Seq. 5) já tem a Ocultação Estelar: "céu falso", "adivinhações de fora falham automaticamente", até um bairro, dificuldade 6 (v2pt:301). O Misticologista a leva a uma cidade pequena "e nega adivinhação mesmo a Semideuses" (v2pt:311). Não é uso torcido nem pede ritual. **Ex. 2:** Percepção da Seq. 8 = 500 m, não 50 m (rb_pt:2580). **Ex. 5:** Piroquinesia com "sala com 2 sucessos", texto anterior à RB-0046 aceita (v1pt:1422 passa a "sala com 1 sucesso"). **Ex. 11:** chama de variação do Azar Imposto, mas não paga os 2 pontos escritos, troca o teste contra a Determinação do alvo por Esquiva e usa como pacote um acidente; o pacote escrito é uma cena de azar em até 2 alvos (v2pt:1695, 1705). **Ex. 12:** a Convocação cobra "1 ponto … por sucesso acumulado além do quinto" (v1pt:702), e o exemplo cobra só 1 por rolagem. **Ex. 7:** apresenta como "a Hipnose … dificuldade 6" o que é improviso; a Hipnose escrita é teste oposto, com 2 pontos, e 2 sucessos líquidos já adormecem (v1pt:437). **Ex. 14:** percentual da resistência (§5). |
| D17 | A | §1.1, §1.4, Anexo B.3 | Afirmações de cânone contrariadas pela wiki (§2.6). |
| D18 | B | §3.10 | Não diz se várias condições no mesmo efeito pedem uma resistência ou várias; o Ex. 9 rola uma vez e aplica a cada condição. |
| D19 | B | §3.2, 2ª frase; §3.9 "Encobrir"; §2 "princípio 12"; Ex. 1; Ex. 6 | (a) "nenhum Beyonder age sobre domínio de outro Caminho" pode ser lido como se a Porta não pudesse usar a Ocultação, que também é da Escuridão; o mesmo vale para Brechas (Erro e Imperador Negro) e Destino (Tolo e Roda). (b) Encobrir só com Mente, Sonhos ou Ocultação deixa de fora Engano (Tolo) e Roubo (Erro). (c) "princípio 12" remete a `estudo-adaptacao.md` §4 sem dizer. (d) O Ex. 1 diz "pela escada", mas as Artes de Adivinhação do Vidente (Seq. 9, v1pt:34) são habilidade escrita do mesmo tipo; a dificuldade dá 6 do mesmo jeito. (e) No Ex. 6, a sombra do alvo não está na lista da Ligação mística. |
| D20 | B | §3.7, Permutabilidade | Não diz se as Sequências do Caminho novo que o personagem não bebeu contam como "já passadas" (dificuldade 4). |

## 8. O que corrigir (texto pronto)

### C1 — §3.3, nova ordem e desempates (D1, D2, D3). Trocar a lista e a frase de abertura.
**PT:**
> O Narrador responde em ordem. A primeira pergunta é uma trava e vale sempre; das outras duas, vale a primeira que decidir.
> 1. **O efeito está num domínio do meu Caminho?** Se não está, o efeito não existe, e nenhum foco, objeto ou ritual muda isso. Se está, mas o domínio é usado para algo que ele não costuma fazer, é **uso torcido**: dificuldade 8, ou a das perguntas seguintes, se for maior.
> 2. **Alguma habilidade escrita do meu Caminho faz isto, ou algo do mesmo tipo?** A Sequência dessa habilidade é a Sequência do efeito. Se a habilidade aparece aprimorada em várias Sequências, conta a da versão mais antiga que já faz aquilo; o tamanho se compra nas tabelas. Uma Sequência já passada dá dificuldade 4; a própria, 6; uma acima, 8; duas ou mais acima, 10.
> 3. **Se não há habilidade escrita, qual é o verbo?** A Sequência do efeito é a primeira do patamar desse verbo na Escada dos Patamares: 9 para Perceber e Fortalecer, 7 para Manipular e Projetar, 4 para Transformar e Criar, 2 para Anular e Conceituar, 0 para Decretar.

**EN:**
> The Narrator answers them in order. The first question is a lock and always applies; of the other two, the first one that settles the matter counts.
> 1. **Is the effect within a Domain of my pathway?** If it is not, the effect does not exist, and no focus, object or ritual changes that. If it is, but the Domain is being used for something it does not usually do, it is a **twisted use**: difficulty 8, or that of the following questions if higher.
> 2. **Does any written ability of my pathway do this, or something of the same kind?** That ability's Sequence is the effect's Sequence. If the ability appears enhanced at several Sequences, use the earliest version that already does it; size is bought on the tables. A Sequence you have already passed gives difficulty 4; your own, 6; one above, 8; two or more above, 10.
> 3. **If there is no written ability, what is the verb?** The effect's Sequence is the first Sequence of that verb's tier on the Tier Ladder: 9 for Perceive and Strengthen, 7 for Manipulate and Project, 4 for Transform and Create, 2 for Nullify and Conceptualize, 0 for Decree.

Aplicar o mesmo texto em `motor/amostras.py` (lista `perguntas`). No §7, item 1, trocar "indica a Sequência de cada uma" por "indica a Sequência da versão mais antiga de cada uma". Com essa regra, o Ex. 15 continua certo: a Bala de Ar é "habilidade distinta" do Canhão (v1pt:58), então só o Canhão faz aquilo.

### C2 — §3.11, Ricochete pela distância, não pelo número escrito (D4)
**PT:** trocar "O peso do Ricochete depende do quanto o personagem esticou o poder, medido pela dificuldade antes dos focos: a da tabela no efeito improvisado, a escrita na habilidade pronta e na variação." por:
> O peso do Ricochete depende do quanto o personagem esticou o poder, medido pela distância entre a Sequência do efeito e a dele, como em Classificar em três perguntas. Na habilidade pronta e na variação, a Sequência do efeito é a da habilidade, qualquer que seja a dificuldade escrita.

Tabela, PT:

| Distância | Além do Ricochete |
|---|---|
| Sequência já passada, ou a própria | Nada. |
| Uma acima, ou uso torcido | Teste de Estabilidade, dificuldade 8; na falha, 1 de Penalidade de Sanidade. |
| Duas ou mais acima | Gatilho estrutural: teste contra Perda de Controle (Cap. 9). A característica responde ao abuso. |

**EN:** replace the sentence with:
> How heavy the Backlash is depends on how far the character stretched their power, measured by the distance between the effect's Sequence and theirs, as in Classifying with three questions. For a ready-made ability and a Variation, the effect's Sequence is the ability's, whatever its written difficulty.

Table, EN:

| Distance | On top of the Backlash |
|---|---|
| A Sequence already passed, or your own | Nothing. |
| One above, or twisted use | Stability roll, difficulty 8; on a failure, 1 Sanity Penalty. |
| Two or more above | Structural trigger: roll against Loss of Control (Ch. 9). The characteristic answers the abuse. |

Também:
- §5.2: trocar "Na dificuldade 10, cerca de uma tentativa em quatro traz Ricochete com gatilho estrutural, em qualquer Sequência." por "Num efeito duas ou mais Sequências acima (dificuldade 10 da tabela), cerca de uma tentativa em quatro traz Ricochete com gatilho estrutural, em qualquer Sequência."
- §7, item 6: "diz o nível pela distância entre as Sequências".

### C3 — §3.8 e §3.10, incorporar as erratas aprovadas (D5)
Colar, em PT e EN, os textos que já estão em `erratas.jsonl`:
- **E19 (3)**, no item "Como está escrita". PT: "Como está escrita: a habilidade do Volume usa o próprio texto e a própria dificuldade. O primeiro sucesso paga o pacote escrito. O custo de Espiritualidade escrito paga a habilidade e não baixa a dificuldade; cada ponto gasto além dele baixa 1, como em qualquer Efeito Beyonder (Focos e modificadores)." EN: igual à E19, trocando "Focuses and modifiers" por "Foci and modifiers", ou adotar "Focuses" nos dois lugares. É preciso escolher um só.
- **E10 (1)**, que substitui o item Variação, e **E10 (2)**, o box do golem.
- **E09 (2)**, o box do Furto com assinatura, no fim da §3.8.
- **E17 (1)**:
  - título da §3.10: "Resistindo a um Efeito Beyonder" / "Resisting a Beyonder Effect";
  - frase de abertura: "Esta é a regra única de resistência a Efeito Beyonder; os Caps. 3, 8 e 9 remetem a ela." / "This is the single rule for resisting a Beyonder Effect; Chs. 3, 8 and 9 refer to it.";
  - os três itens finais: Autoridade; Efeito mental de Sequência 4 ou mais avançada; Travas.
- Atualizar as remissões internas ao novo título: §3.1, etapa 5, "(…, 3.10)".
- Na nota de termos do EN, trocar "é o plural usado em Mage: The Ascension" por "plural inglês de focus".

### C4 — Ritual: só de quem tem o poder (D6)
**§3.7, item do ritual. PT:**
> **Ritual** (Magia Ritualística, Cap. 6): efeito de outro Caminho só vem de quem o tem. No ritual dirigido a uma divindade ou entidade, quem age é ela, não o personagem. O ritual dirigido ao próprio praticante produz só efeito do próprio Caminho.

**EN:**
> **Ritual** (Ritualistic Magic, Ch. 6): an effect of another pathway only comes from someone who has it. In a ritual addressed to a deity or an entity, that being is the one acting, not the character. A ritual addressed to the practitioner themself only produces an effect of their own pathway.

**Cap. 6, Referência rápida · Ritual em resumo (rb_pt:3636).** Trocar "O ritual produz um Efeito Beyonder de qualquer Sequência e de qualquer caminho." por "O ritual produz um Efeito Beyonder de qualquer Sequência; de outro caminho, só pedindo a quem o tem."
EN (rb_en:3608): replace "A ritual produces a Beyonder Effect of any Sequence and any pathway." with "A ritual produces a Beyonder Effect of any Sequence; from another pathway, only by asking someone who has it."

**Cap. 6, O que o ritual faz (rb_pt:3646).** Trocar "…e pode produzi-lo de qualquer Sequência e de qualquer caminho, inclusive de caminhos que o personagem não trilha." por:
> …e pode produzi-lo de qualquer Sequência. Efeito de um caminho que o personagem não trilha só vem de um ritual dirigido a quem o tem, uma divindade ou uma entidade daquele caminho: quem age é ela. Dirigido ao próprio praticante, o ritual produz só efeito do próprio caminho.

EN (rb_en:3618): replace "…and can produce it from any Sequence and any pathway, including pathways the character does not walk." with:
> …and can produce it from any Sequence. An effect of a pathway the character does not walk only comes from a ritual addressed to someone who has it, a deity or an entity of that pathway: that being is the one acting. Addressed to the practitioner themself, the ritual only produces an effect of their own pathway.

### C5 — Similaridade e Contágio (D7)
**§3.5, linha Ligação mística, coluna "Quando vale". PT:**
> Elo com o alvo: sangue, cabelo, objeto de uso, nome verdadeiro (Lei do Contágio) ou retrato e boneca que o representam (Lei da Similaridade, Cap. 6). Não é ferramenta de quem conjura, e é o próprio desconto da Similaridade, não outro. A ligação dá −1 **ou** faz a distância não contar (Quando a distância não conta, Cap. 4), com as penalidades de intermédio do Contágio; nunca as duas coisas

**EN:**
> A bond with the target: blood, hair, an object in regular use, the true name (Law of Contagion), or a portrait or doll that stands for them (Law of Similarity, Ch. 6). It is not a tool of the caster, and it is Similarity's own discount, not an extra one. The link gives −1 **or** makes distance not count (When distance does not count, Ch. 4), with Contagion's intermediary penalties; never both

**Cap. 6, Lei da Similaridade, 2º parágrafo (rb_pt:3237).** Trocar "Quando o praticante monta uma imitação convincente da causa, o Narrador reduz em 1 a dificuldade do teste do efeito, respeitando o piso de 3." por:
> Quando o praticante monta uma imitação fiel do alvo, como o retrato ou a boneca que o representa, o Narrador reduz em 1 a dificuldade do teste do efeito, respeitando o piso de 3. Num Efeito Beyonder, esse desconto é o foco Ligação mística (Criando Efeitos, Cap. 5) e não se soma a ele; o gesto que imita o que se quer é Atuação. O objeto que imita só o efeito, como o desenho que recebe o fogo, serve ao ritual (passo Símbolo) e não baixa a dificuldade de uma conjuração.

EN (rb_en:3209): replace "When the practitioner sets up a convincing imitation of the cause, the Narrator reduces the difficulty of the effect roll by 1, respecting the floor of 3." with:
> When the practitioner sets up a faithful imitation of the target, such as a portrait or a doll that stands for them, the Narrator reduces the difficulty of the effect roll by 1, respecting the floor of 3. In a Beyonder Effect this discount is the Mystical link focus (Creating Effects, Ch. 5) and does not add to it; a gesture that imitates what one wants is Acting. An object that imitates only the effect, such as a drawing that receives the fire, serves the ritual (Symbol step) and does not lower the difficulty of a casting.

**Quadro-resumo das leis.**
- PT (rb_pt:3145): "−1 de dificuldade com uma imitação convincente da causa." → "−1 de dificuldade com uma imitação fiel do alvo (no Efeito Beyonder, é a Ligação mística)."
- EN (rb_en:3117): "−1 difficulty with a convincing imitation of the cause." → "−1 difficulty with a faithful imitation of the target (in a Beyonder Effect, this is the Mystical link)."

### C6 — §3.7, "Só o próprio Caminho" (D8, D9, D10, D15, D20). Trocar o item e as subalíneas.
**PT:**
> - **Só o próprio Caminho.** Não existe domínio emprestado. O próprio Caminho é o da característica que o personagem bebeu; quem só tem Dádiva segue a regra do Receptor, abaixo. O que vem de fora do Caminho vale como está escrito e fica fora da oficina: não abre domínio, não reduz dificuldade, não soma dados ao Teste de Sequência de um efeito improvisado e não recebe assinatura, foco nem Espiritualidade investida. Quando a fonte manda rolar o Teste de Sequência do portador, ele rola só os pontos de Sequência.
>   - **Artefato Selado** (Volume III): faz o que a ficha diz, com o custo e o Defeito dela. O que a ficha der a outro teste vale só para o que ela nomeia.
>   - **Item místico** (talismã, amuleto, elixir, ferramenta mística; Cap. 7 e Volume III): faz o efeito guardado nele, e nada além disso.
>   - **Dádiva** (Volume IV): quem tem característica usa as habilidades escritas da Dádiva e as variações delas (3.8), nunca efeito improvisado nem conjuntivo com o próprio Caminho. O Receptor que só tem Dádiva faz o mesmo no Caminho dela, com a assinatura da Tabela 4.4 do Volume IV, e não improvisa: o poder é emprestado, não é dele. O Talismã Conferidor segue a mesma regra.
>   - **Quimera** (Volume IV): no Golpe Quimérico, cada Caminho entra com uma habilidade escrita; fora do Golpe, a Quimera conjura no próprio Caminho como qualquer Beyonder. Cada teste usa a assinatura do Caminho daquele efeito.
>   - **Ritual**: o texto de C4.
>   - **Troca de Caminho** pela Permutabilidade (Cap. 6): o personagem conjura no Caminho atual; as habilidades que trouxe do anterior valem como estão escritas e em variação, sem improviso a partir delas. As Sequências do Caminho novo que ele não bebeu não contam como já passadas.

**EN:**
> - **Only your own pathway.** There is no borrowed Domain. Your own pathway is that of the characteristic you drank; whoever has only a Boon follows the Receiver rule below. Whatever comes from outside the pathway works as written and stays out of the workshop: it opens no Domain, lowers no difficulty, adds no dice to the Sequence roll of an improvised effect, and takes no signature Ability, focus or invested Spirituality. When the source calls for the bearer's Sequence roll, they roll only their Sequence points.
>   - **Sealed Artifact** (Volume III): does what its sheet says, with that sheet's cost and Flaw. Whatever the sheet grants to another roll applies only to what the sheet names.
>   - **Mystical item** (talisman, amulet, elixir, mystical tool; Ch. 7 and Volume III): produces the effect stored in it, and nothing more.
>   - **Boon** (Volume IV): a character with a characteristic uses the Boon's written abilities and their Variations (3.8), never an improvised effect nor a conjunctive effect with their own pathway. A Receiver who has only a Boon does the same in the Boon's pathway, with the signature Ability from Volume IV, Table 4.4, and does not improvise: the power is lent, not theirs. The Talisman Bestowal (Western Continent) follows the same rule.
>   - **Chimera** (Volume IV): in the Chimeric Strike, each pathway contributes one written ability; outside the Strike, the Chimera casts in their own pathway like any Beyonder. Each roll uses the signature Ability of that effect's pathway.
>   - **Ritual**: the C4 text.
>   - **Changing pathways** through Permutability (Ch. 6): the character casts in their current pathway; the abilities they brought from the previous one work as written and as Variations, with no improvising from them. Sequences of the new pathway the character never drank do not count as passed.

O nome EN do Talismã Conferidor é "Talisman Bestowal of the Western Continent" (v4en:264). A alternativa a "o Receptor não improvisa" é dar domínios aos dez Caminhos do V4; é decisão do autor, porque o V4 não os lista. No §7 (ficha), quem só tem Dádiva tem o bloco Conjuração com as habilidades escritas e sem o construtor de improviso. Na §3.2, 1ª frase, trocar "vem da característica que ele bebeu, e ela é de um Caminho só" por "vem do Caminho que ele trilha, pela característica que bebeu (ou, no Receptor, pela Dádiva: 3.7)". EN: "comes from the pathway they walk, through the characteristic they drank (or, for a Receiver, through the Boon: 3.7)".

### C7 — Volume III, Anel de Lilith (D8)
- PT (v3pt:6437): "+1 dado em testes sociais de Aparência e nos testes de Sequência." → "+1 dado em testes sociais de Aparência e nos testes de Sequência de habilidades do Caminho da Lua."
- EN (v3en:7614): "+1 die on social Appearance rolls and on Sequence rolls." → "+1 die on social Appearance rolls and on Sequence rolls of Moon pathway abilities."
- Base: a wiki diz "corresponding Beyonder abilities". Corrigir também a frase de `questoes-abertas.md` "Nenhuma ficha do Volume III muda por isso".

### C8 — Volume IV, Golpe Quimérico, l. 437 (D10)
- PT: "Uma vez por rodada, a Quimera faz numa só ação um Efeito Beyonder de cada Caminho que carrega, sem a penalidade de Efeitos Múltiplos. O jogador rola um teste de Sequência para cada efeito e paga o custo de todos." → "Uma vez por rodada, a Quimera usa numa só ação uma habilidade escrita de cada Caminho que carrega, sem a penalidade de Efeitos Múltiplos. O jogador rola o teste de cada habilidade e paga o custo de todas."
- EN: "Once per round, the Chimera performs in a single action one Beyonder Effect of each pathway it carries, without the Multiple Effects penalty. The player makes a Sequence roll for each effect and pays the cost of all." → "Once per round, the Chimera uses in a single action one written ability of each pathway it carries, without the Multiple Effects penalty. The player makes each ability's roll and pays the cost of all of them."
- Isso combina com o exemplo de Helena (l. 469) e fecha a questão aberta.

### C9 — §8 Compatibilidade (D11). Texto do documento, só em PT.
- 8.1: "**Todo efeito da 1.2 dentro do próprio Caminho continua possível**: as tabelas e as dificuldades são as mesmas, e a parada nunca diminui (5.1). Deixam de existir, por pedido do autor: improviso a partir de Dádiva, artefato, item ou do Caminho anterior da Permutabilidade; ritual dirigido a si mesmo com efeito de outro Caminho; desconto por objeto que imita a causa. O Receptor que só tem Dádiva passa a usar só habilidades escritas e variações."
- 8.4: "**Mudam fora do Cap. 5:** Cap. 6 (Lei da Similaridade; O que o ritual faz; Ritual em resumo), Volume IV (Golpe Quimérico, l. 437) e Volume III (Anel de Lilith). O resto dos Volumes não muda de texto; as habilidades só ganham a assinatura na parada, a variação, o contra-efeito, o Ricochete e o ritual de efeito."
- 8.6: acrescentar "E09, E10, E17 e E19".
- l. 9 ("O que não muda"): trocar "e o texto das Habilidades Beyonder dos Volumes" por "e o texto das Habilidades Beyonder dos Volumes, salvo o Golpe Quimérico (Volume IV) e o Anel de Lilith (Volume III)".

### C10 — Tirar do texto de livro as referências internas (D12). Mesmas trocas na PT e na EN.

| Onde | PT: trocar → por | EN: replace → with |
|---|---|---|
| 3.2 | "e no Anexo A" → "e na tabela Domínios e assinaturas dos Caminhos, no fim desta seção" (o Anexo A vira tabela do livro) | "and in Annex A" → "and in the Pathway Domains and signature Abilities table at the end of this section" |
| 3.2, 3.13 | "procedimento de Autoridades" → "Declarando uma Autoridade" | "Authority procedure" → "Declaring an Authority" |
| 3.3 | "e o Índice de Habilidades do Volume" → "e o capítulo do Caminho no Volume" (ou criar o índice e listá-lo no §8 como entrega nova) | "and the Volume's Beyonder Ability Index" → "and the pathway's chapter in the Volume" |
| 3.5 | "(…, arredondada para cima: RB-0049)" → "(…, arredondada para cima; Cap. 4)"; "como o autor decidiu na errata E18" → "(Dano e cura, adiante)" | "(…, rounded up: RB-0049)" → "(…, rounded up; Ch. 4)"; "as the author decided in erratum E18" → "(Damage and healing, below)" |
| 3.6 | Trocar o 1º parágrafo e a lista por: "As cinco tabelas de sempre (Dano e cura, Duração, Alvos e área, Imposição de condições e Converter sucessos em bônus) vêm adiante, em Tabelas de Efeitos. Duas tabelas novas completam a oficina:" | "The five usual tables (Damage and healing, Duration, Targets and area, Imposing conditions and Converting successes into bonuses) follow in Effect Tables. Two new tables complete the workshop:" |
| 3.7 | "seguem as regras prévias da 1.2" → "seguem as Regras prévias (acima)"; apagar "(RB-0055)" | "follow the Preliminary rules of 1.2" → "follow the Preliminary rules (above)"; delete "(RB-0055)" |
| 3.8 | "(V2-0001)" some pela E19 | idem |
| 3.10 | "como na Autoridade (RB-0064)" → "como na Autoridade (Declarando uma Autoridade)" | "as with Authority (RB-0064)" → "as with Authority (Declaring an Authority)" |
| 3.12 | "…(RB-0005): o teto de rolagens, a dificuldade que sobe e o corte pela metade valem só aqui, no padrão da Acomodação Sefirótica que o autor aprovou (errata E03)." → "…(Cap. 2): a dificuldade que sobe e o corte pela metade valem só aqui, como na Acomodação Sefirótica (Cap. 6)."; "(como a errata E03 faz na Acomodação)" → "(como na Acomodação Sefirótica)" | "…(RB-0005): the roll ceiling, the rising difficulty and the halving apply only here, following the pattern of the Sefirotic Accommodation the author approved (erratum E03)." → "…(Ch. 2): the rising difficulty and the halving apply only here, as in the Sefirotic Accommodation (Ch. 6)."; "(as erratum E03 does for the Accommodation)" → "(as in the Sefirotic Accommodation)" |
| l. 3 | "o EN sai da tabela de vocabulário da seção 4" → "o EN está na seção 3-EN" | — |

As notas de rodapé de origem (RB-0046 e outras) ficam no §8.6 do documento, não no livro.

### C11 — §3.6 Alcance e §3.10 várias condições (D13, D18)
**§3.6, parágrafo "Alcance". PT:**
> **Alcance.** Não se compra com sucessos. Um efeito vai até o teto da Escala de Alcance da Sequência (Cap. 4): Percepção, Comunicação e Adivinhação para perceber e comunicar, Área de Efeito para agir, Deslocamento para se mover, salvo o que a habilidade escrita disser. O verbo vem antes: nas Sequências 9 e 8, o efeito improvisado que age fica no toque, porque levar o domínio à distância é Projetar (3.2); perceber vai até o teto da escala. Esticar o alcance escrito de uma habilidade até o teto da Escala é variação sem custo.

**EN:**
> **Range.** Range is not bought with successes. An effect reaches up to the ceiling of the Sequence's Range Scale (Ch. 4): Perception, Communication and Divination to perceive and communicate, Area of Effect to act, Movement to move, unless the written ability says otherwise. The verb comes first: at Sequences 9 and 8 an improvised effect that acts stays at touch, because carrying the Domain over a distance is Project (3.2); perceiving reaches the scale's ceiling. Stretching an ability's written range up to the Scale's ceiling is a Variation at no cost.

**§3.10, depois de "Cada sucesso do alvo apaga um sucesso investido na condição."**
- PT: "Contra várias condições no mesmo efeito, o alvo rola uma vez por natureza (física ou mental), e cada sucesso apaga um sucesso em cada condição dessa natureza."
- EN: "Against several conditions in the same effect, the target rolls once per nature (physical or mental), and each success erases one success from each condition of that nature."

### C12 — §3.12 sem o teto de Mago e com raiz em LotM (D14). Os números da §5.4 e dos Ex. 12 e 13 não mudam.
**PT:**
- Trocar o item "Teto de rolagens" por: "**Teto de rolagens:** a Espiritualidade que sobra depois de pagar os focos e o custo escrito, se houver. Cada rolagem custa 1 ponto (Custo, abaixo), e o ritual para quando a reserva acaba."
- Trocar "**Rolagem sem sucesso líquido:** soma +1 na dificuldade das rolagens seguintes, até 10." por "**Rolagem sem sucesso líquido:** a parede de espiritualidade cede; soma +1 na dificuldade das rolagens seguintes, até 10."
- Acrescentar: "**Habilidade escrita que já é teste prolongado** (a Convocação de Desastres, por exemplo) vira ritual de efeito com a dificuldade e as metas escritas. O custo escrito se soma ao custo por rolagem e sai da mesma reserva."

**EN:**
- "**Roll ceiling:** the Spirituality left after paying for the foci and any written cost. Each roll costs 1 point (Cost, below), and the ritual stops when the reserve runs out."
- "**Roll with no net success:** the spirituality wall gives way; add +1 to the difficulty of the following rolls, up to 10."
- "**A written ability that is already an extended roll** (Disaster Summoning, for example) becomes an effect ritual with its written difficulty and targets. The written cost adds to the per-roll cost and comes out of the same reserve."

**No documento:**
- §5.4: "Rolagens = o menor entre o teto (…) e a reserva…" → "Rolagens = a reserva de Espiritualidade, porque cada rolagem custa 1 ponto."
- §2, linha Ritual de efeito, coluna "Raiz em LotM": "Rituais longos e arriscados; a espiritualidade como combustível e a parede que cede".
- Anexo B.3: mover "rituais longos com risco crescente" para "Ficou de fora" ("o teto de Força de Vontade + Arete").

### C13 — Exemplos (D3, D16, D19d). Só PT, porque a §6 não vai ao livro.
- **Ex. 1, Classificação:** "domínio Destino, verbo Perceber. As Artes de Adivinhação do Vidente (Seq. 9) são do mesmo tipo, mas a leitura rápida na barraca não é a adivinhação formal do Cap. 6: própria Sequência, dificuldade 6."
- **Ex. 2:** "(50 metros)" → "(500 metros)".
- **Ex. 5, Classificação:** "…com área pelo texto dela (sala com 1 sucesso)". **Alocação:** "base 1; o trecho do píer (sala, pelo texto escrito) 1; Dano de 6 Fatal 3." O total continua 5, e P(≥5) continua 22%.
- **Ex. 7, Classificação:** "domínio Mente. A Hipnose escrita (Seq. 6) é teste oposto contra a Determinação máxima, com 2 pontos; ele improvisa um efeito do mesmo tipo, sem o pacote nem o custo: própria Sequência, dificuldade 6. A voz mansa de médico é a atuação (−1): dificuldade 5." Acrescentar ao fim: "Com a Hipnose escrita, 2 sucessos líquidos no teste oposto já fariam o vigia dormir por uma cena."
- **Ex. 9, Classificação:** "É um conjuntivo de Catalisação de Sementes (Seq. 7) e Criação de Venenos (Seq. 6), ambas já passadas: dificuldade 4. O ponto obrigatório do conjuntivo baixa 1 (3.5): dificuldade 3, o piso." **Rolagem:** "… 9 sucessos (P 30%)." O resto fica igual; as faces dão 9 na dificuldade 3.
- **Ex. 11, Classificação:** "domínio Azar. O Azar Imposto do Mago da Desgraça (Seq. 4) já faz acidentes que ameaçam a vida, mas pede 2 pontos, um teste contra a Determinação do alvo, e o pacote é uma cena inteira de azar. Ele quer um acidente só, agora: improviso, na Sequência da habilidade, a própria, dificuldade 6. A atuação do papel, a desgraça que ninguém vê vir, dá −1: dificuldade 5." **Rolagem:** "parada 6 + Enigmas 4 = 10 dados. Saem 9, 3, 8, 10, 2, 5, 8, 6, 1 e 7: 7 sucessos (P 43%)." **Alocação:** "existência 1 (uma cornija se solta); Dano de 4 Contundente 2; Caído 1; e 3 convertidos em +3 dados na Furtividade da fuga (Bônus)."
- **Ex. 12, Custo:** "3 de Espiritualidade pelas rolagens, 1 por rolagem, e mais 3 pelo custo escrito da Convocação (1 por sucesso acumulado além do quinto): 6 da reserva de 9. Guardando os 3 do custo escrito, cabem 6 rolagens; a chance de fechar nelas é de 87%." O teto Determinação + Sequência sai com a C12.
- **Ex. 13, nova cena com os mesmos números** (dificuldade 8, meta 12, 12 rolagens, as quatro rolagens, a Falha Catastrófica, o corte, a dificuldade 10, a lição):
  - **Cena:** "as vigas da ala leste de uma mansão cederam, e o teto vai cair antes do amanhecer, com o arquivo da família lá dentro. Ele quer escorá-lo com luz estelar até de manhã."
  - **Classificação:** "o Pilar Estelar (Seq. 5) abre um canal de radiância que destrói; usá-lo para segurar peso é uso torcido: dificuldade 8. O teto inteiro da ala (Massa, até 100 t) até o amanhecer passa do que ele quer arriscar num teste: ritual de efeito, faixa regional, meta 12. Teto de rolagens: a reserva, 12. Chance de fechar: 86%."
  - **Ricochete:** "o pilar se fecha errado e volta a ser radiância, que desce sobre a ala que ele queria salvar. Como é uso torcido, vem também o Teste de Estabilidade de dificuldade 8."
  - Na tabela da §6, a linha 13 fica igual.
- **Ex. 14, Resistência:** "…A margem absorve o primeiro sucesso. Quem tira exatamente 2 (23% com 3 dados) acorda Confuso, lembrando do pesadelo pela metade; quem tira 3 (12%) fica só Atordoado; com 4 ou mais (5%), o sono não pega."

### C14 — Princípios e Anexo B (D17). Só PT, texto do documento.
- §1.1: "**A característica é a fonte.** Na oficina, o poder vem do Caminho que o personagem trilha, pela característica que ele bebeu, e ela é de um Caminho só. Por isso o Beyonder improvisa apenas nos domínios do próprio Caminho. Artefatos, itens e Dádivas emprestam poder no cânone, e por isso ficam fora da oficina e valem como estão escritos (princípio 8)."
- §1.4: "**Elos, não ferramentas.** A Lei do Contágio liga o efeito ao alvo (sangue, cabelo, objeto de uso, nome verdadeiro) e a da Similaridade o imita (retrato, boneca, gesto). Na oficina, só conta o elo com o alvo; o gesto é Atuação, e o objeto que imita o efeito pertence ao ritual (Cap. 6)."
- Anexo B.3, Instrumentos e paradigma: "Em Mago o objeto ajuda a canalizar. Em LotM o objeto pode carregar poder próprio (artefato, item), mas não ajuda o Beyonder a conjurar o dele; o que conta na oficina é o elo com o alvo (Contágio e Similaridade)."

### C15 — Menores (D19)
- §3.2, 2ª frase. PT: "Não há domínio comum a todos os Caminhos, e nenhum Beyonder age sobre domínio que o próprio Caminho não tenha; dois Caminhos vizinhos podem dividir um domínio, como a Ocultação da Porta e da Escuridão." EN: "No Domain is shared by every pathway, and no Beyonder acts on a Domain their own pathway lacks; two neighboring pathways may share a Domain, like the Concealment of the Door and of the Darkness."
- §3.9, Encobrir. PT: "Um efeito que engane, apague ou esconda o que as testemunhas viram (Mente, Sonhos, Ocultação, Engano, Roubo…) baixa a Exposição da cena em 1." EN: "An effect that deceives, erases or hides what the witnesses saw (Mind, Dreams, Concealment, Deception, Theft…) lowers the scene's Exposure by 1."
- §2: "(princípio 12)" → "(estudo de adaptação, princípio 12)".
- §5.4: "uma em duas ou três" → "um pouco mais que uma em duas".
- Ex. 6: "(ligação, −1)" → "(a sombra é parte dele: ligação, −1)", ou acrescentar "sombra" à lista da Ligação mística.

## 9. O que não verifiquei
- As fontes de Mago do Anexo B (White Wolf Wiki, owod.acrowinspace, fóruns). Ficam fora do cânone de LotM, e não conferi os números de Mago citados no B.1.
- O texto completo de *Solomon's Mask*: dessa página só li o resumo.
- O site e o Compêndio reais: o §7 é especificação, e o construtor 2.0 ainda não existe em `www/`.
- As outras 406 linhas de `livros-1000.jsonl`. Só li as que citam `efeitos-v2` ou que o documento absorve.
- Nenhuma ferramenta pediu aprovação. A WebFetch falhou na página da wiki, e li a mesma página pelo Firecrawl.

## 10. Arquivos
- `verificacao/r2/notas_efeitos_r2.md`: este arquivo.
- `verificacao/r2/ferramentas_efeitos/r2_motor.py`, `r2_secao5.py`, `r2_exemplos.py`, `r2_texto.py`, `r2_ricochete.py`: scripts novos.
- `verificacao/r2/ferramentas_efeitos/saida_secao5.txt`, `saida_exemplos.txt`, `saida_texto.txt`, `saida_ricochete.txt`: saídas.
- `dados.py`, `efeitos_verif.py`, `exemplos_verif.py` e `q.py`, na mesma pasta, são as cópias deixadas pela verificação anterior. Não as alterei.
