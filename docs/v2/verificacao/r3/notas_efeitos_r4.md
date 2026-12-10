# Notas do verificador, rodada 4 — `efeitos-v2.md`

## Objeto
- `docs/v2/efeitos-v2.md`, md5 `6f8a6e31…`, commit `4a2e04d`. Ele aplica as correções C1 a C9 da rodada 3.
- `verificacao/correcoes_L_efeitos.jsonl`: X-0020 e X-0023. Vale a última linha de cada id, e as duas já estão em `livros-1000.jsonl`.
- `verificacao/correcoes_erratas_r3.jsonl` e `erratas.jsonl`: E10 e E19.
- `textos_novos_pt.md`.
- Amostras: `motor/amostras.py`, função `p_criando`, e o PDF `amostras/amostras.pdf`, md5 `37ceab98…`, pp. 88–89.

Sou verificador independente. Nesta rodada só gravei este arquivo. As contas rodaram em memória, com os scripts da rodada 3 que estão em `ferramentas_efeitos/`.

## 0. Como verifiquei

| O quê | Como | Resultado |
|---|---|---|
| Diferenças desde a rodada 3 | `git diff 7e2ae09 HEAD -- efeitos-v2.md`, frase por frase contra o texto pronto de C1 a C9 | Tudo aplicado como escrito (§1) |
| §5 | `r3_secao5.py` | 85 células, 0 divergência |
| §6 e boxes da §3.8 | `r3_exemplos.py` | 15 exemplos e 2 boxes, 0 divergência |
| §3 PT × §3-EN | `r3_texto.py` | Mesmos números nas 13 subseções; nenhum ID de item ou errata. O "foco" e o "focus" que aparecem são só a frase que nega o foco; o "Acting" da 3.4 EN é o termo do `rb_en` ("Acting roll", rb_en:1082) |
| Anexo A | `r3_texto.py` | 22 linhas iguais ao Livro de Regras PT e EN; a célula da Escuridão está sem o ID |
| Erratas do Cap. 5 | `r3_erratas.py` | E09 e E19 (r3), E10 (incluindo o EN 1) e E17 presentes; `erratas.jsonl` sem "Focos" |
| Âncoras de X-0019 a X-0023 | `r3_itensX.py`; para o X-0023, `grep -F` no `v1pt` e no `v1en` | Todas existem uma vez. O script não lê os Volumes I e II, e por isso marcou o X-0023 como "não achado"; o `grep -F` achou 1 ocorrência em cada língua |
| Amostras | `r3_amostras.py`, mais o texto e a imagem da p. 89 do PDF | §3.4 e §3.5 iguais à §3 PT; a p. 89 termina no meio de Modificadores |
| Cânone | Wiki Fandom, *Hermit Pathway/Abilities*, lida pelo Firecrawl | Usada no defeito A1 |
| Fontes | `rb_pt`, `rb_en`, `v1pt`, `v1en`, `v2pt`, `v2en` | Linhas citadas em cada item |

## 1. As correções C1 a C9 da rodada 3

| Correção | Aplicada? | Onde | Observação |
|---|---|---|---|
| C1, §3.5 (abertura, Similaridade, reduções escritas, Contágio) | Sim, como escrita | §3.5 PT e EN; `p_criando`; p. 89 do PDF; "objeto de uso pessoal" também na l. 19 (§1.4) | Meu texto criou um problema novo: veja A1 |
| C2, §3.4: a assinatura entra só como dados | Sim | §3.4 PT e EN; §7, item 3; p. 89 do PDF | Não |
| C3, X-0023 e §8.4 / l. 9 | Sim | Item novo X-0023, decisão "proposta (Portão 1)"; §8.4 e l. 9 citam o Volume I; §8.5 lista o item | Falta a marca [Adaptação] no texto do livro (B2) |
| C4, §3.7: poder copiado ou tomado; §8.1 | Sim | §3.7 PT e EN; §8.1 | Não |
| C5, §5.2 | Sim | §5.2 | Os números conferem: −1 dá ×0,61 a ×0,78; −2 dá ×0,34 a ×0,59; −3 fica abaixo de ×0,42 |
| C6, Anexo A | Sim | Célula sem o ID; frase acima da tabela | Não |
| C7, E10 EN | Sim | `correcoes_erratas_r3.jsonl` e `erratas.jsonl` | As duas frases agora batem com o texto EN |
| C8, §3.7: Quimera feita só de Dádivas e poder de outro ser | Sim | §3.7 PT e EN | Não |
| C9, §1.4, B.3, §8.5, X-0020, erratas, `textos_novos_pt.md` | Sim | Todos os pontos | `erratas.jsonl` não tem mais "Focos"; X-0020 sem Ligação mística |

**Fora das C:** a §8.4 ganhou uma frase sobre a RB-0056. A lista dela ficou incompleta: veja B1.

## 2. Notas

| Critério | R3 | R4 | Por que o desconto |
|---|---|---|---|
| (a) a evidência confere | 88 | **92** | Todas as contas conferem. A §5.2 agora é exata. Restam duas afirmações que os livros desmentem: (1) "a única exceção é a imitação fiel do alvo", quando a própria §3.5 abre outra exceção, a Infusão de Sonhos (A1); (2) a §8.4 diz que "o resto dos Volumes não muda de regra", mas a RB-0049, absorvida pela §8.6, muda o arredondamento das parcelas da selagem no Volume III (B1). |
| (b) os problemas são reais | 90 | **90** | Continua o desconto antigo: a §2 não mostra que Massa e Exposição respondem a lacunas reais da 1.2. As lacunas existem: as Tabelas de Efeitos da 1.2 (rb_pt:2722–2852) não têm massa nem peso, e a 1.2 só tem a Exposição da organização (Cap. 10). Mas o documento não diz isso. Com o texto de B4, a nota sobe. |
| (c) resolve sem criar outro problema | 82 | **93** | Os quatro defeitos A da rodada 3 foram resolvidos sem regressão. Um problema novo veio do meu próprio texto de C1 (A1). |
| (d) cânone, pedidos, termos, decisões | 84 | **92** | Os dois pedidos estão cumpridos no Cap. 5, nos itens e nos Volumes (o Desempenho de Palco, pelo X-0023, depende do aval do autor no Portão 1). Os termos fixos estão certos. Restam dois pontos: (1) a frase das "ferramentas" da §3.5 contradiz o cânone do Bruxo do Eremita, cujos feitiços pedem componente material (A1); (2) o X-0023 põe no Volume I uma regra não canônica sem a marca [Adaptação] que o `PROMPT.md` exige (B2). |
| (e) pronto para aplicar | 88 | **92** | PT e EN estão completos e iguais, sem ID, e as amostras acompanham. Falta reescrever uma frase da §3.5, em PT, EN e na amostra (A1). |
| (f) jogável e equilibrado | 86 | **93** | Quatro riscos da rodada 3 foram fechados: o vazamento de desconto pela assinatura, a Quimera só de Dádivas, o bônus de aliado e o conselho da §5.2 para as Sequências baixas. A oficina continua acima da 1.2 em todas as células. Na mesa, o narrador ainda tropeça na palavra "única" (A1), e o Bruxo pode perguntar se os componentes dele contam como objeto que ajuda. |

## 3. Os dois pedidos do autor

**Pedido 1** (outro Caminho; objeto que ajuda a conjurar): **cumprido.**
- **Cópia ou tomada de poder:** a porta que a rodada 3 achou está fechada na §3.7 PT e EN. O efeito copiado ou tomado vale como a habilidade de cópia diz, sem variação nem improviso a partir dele. A §8.1 registra a mudança.
- **Poder de outro ser:** a §3.7 diz que ele não é fonte do personagem. Isso fecha a dúvida da Máscara de Solomon sem abrir porta, porque o objeto está com outro ser.
- **Ajudas ligadas a objeto:** as duas que ficam, a Similaridade e o Anel de Lilith, estão no §8.5 para o aval do autor.

**Pedido 2** (não existe foco de conjuração): **cumprido**, salvo a frase de A1.
- **Cap. 5:** a §3.4 impede que os descontos dos testes de Atuação e Ocultismo entrem pela assinatura.
- **Volume I:** o X-0023 tira a atuação como redutor do Desempenho de Palco. É proposta para o Portão 1.
- **Busca nos livros:** fiz uma busca nova por "foco" nos cinco livros. Duas ocorrências pedem cuidado, e nenhuma abre porta na oficina:
  - **Bruxo (Eremita, Seq. 7), v2pt:260 / v2en:260:** "A primeira é o Foco, que concentra a Espiritualidade". O nome é o do cânone (wiki: "Focus: Concentrating one's own Spirituality"), e o Foco não é objeto nem desconto. Os componentes materiais do Bruxo são exigência do cânone ("Material component: … The materials can either serve as a medium, or part of the Spell"). Eles também não baixam a dificuldade, mas a §3.5 hoje diz que componentes só servem ao ritual (A1).
  - **Organização, Símbolo, rb_pt:6274 / rb_en:6246:** "Serve de foco na Sede, concedendo −1 na dificuldade de desenhar símbolos". Vale para o passo Símbolo do ritual (Destreza + Expressão), que não é Efeito Beyonder. Fica coberto pela fronteira da §3.5, e não proponho mudança.

## 4. Defeitos que restam

**A** impede 95; **B** é menor.

| ID | Grav. | Local exato | Defeito |
|---|---|---|---|
| A1 | A | §3.5 PT, 1º parágrafo; §3.5 EN, 1º parágrafo; `motor/amostras.py`, `p_criando`, parágrafo "Todo modificador…"; PDF, p. 89 | Duas frases não batem com o resto. (1) "A única exceção é a imitação fiel do alvo": dois parágrafos abaixo, a própria §3.5 abre outra exceção de objeto. A Infusão de Sonhos dá −2 com objeto pessoal do alvo (v1pt:329 / v1en:463). (2) "As ferramentas do misticismo (… velas e componentes) servem à adivinhação e ao ritual do Cap. 6, que não são Efeito Beyonder": os feitiços do Bruxo são Efeito Beyonder e pedem componente material, no Volume (v2pt:260) e no cânone (wiki, *Hermit Pathway/Abilities*, Warlock). O texto é meu (C1 da rodada 3). |
| B1 | B | §8.4 | A frase nova sobre a RB-0056 deixa de fora outros três itens absorvidos pela §8.6 que mudam texto dos Volumes. A RB-0046 renumera Alvos e área nos Volumes I e II. A RB-0001 tira do Toque do Destino (v2pt:1649) a exceção do 10, que virou regra geral, e acerta as notas da selagem do Volume III (v3pt:339, 343, 792). A RB-0049 passa a arredondar para cima as parcelas da selagem (v3pt:304). Por causa da RB-0049, "o resto dos Volumes não muda de regra" fica falso para o Volume III. A RB-0050, que o corretor F também citou, é do Cap. 4 e não está na §8.6, e por isso não entra aqui. |
| B2 | B | X-0023, campo "sugestao", PT e EN | A frase nova do Desempenho de Palco não é canônica (a wiki não dá ao Trickmaster nenhuma regra de plateia). O `PROMPT.md` (l. 58) manda "Conteúdo não canônico leva [Adaptação] / [Adaptation]". A marca está só no campo "porque", não no texto que vai ao Volume. |
| B3 | B | §1.2 e Anexo B.3 (texto do documento) | "Em LotM não existe foco de conjuração" pode confundir quem conhece o cânone: o Bruxo tem um passo chamado Foco. Falta dizer que esse Foco é concentrar a Espiritualidade, não um objeto. |
| B4 | B | §2, depois da tabela (texto do documento) | A §2 não mostra que Massa e Exposição respondem a lacunas da 1.2. Esse é o desconto de (b) desde a rodada 1. |

**Observação sem defeito.** Com o texto mais longo, a amostra das pp. 88–89 termina na frase "As ferramentas do misticismo…", e os três itens de Modificadores e o Na Mesa do Vidente vão para a p. 90. Quem lê só a amostra vê "(Lei da Similaridade, abaixo)" sem o item a que a frase remete. Não é defeito de regra: a quebra no meio da frase é normal em livro, e a composição é de outro verificador. Registro só para quem levar a amostra ao autor.

## 5. O que corrigir (texto pronto)

### A1 — §3.5, abertura. PT, EN e `p_criando`
**PT.** Trocar "Não existe foco de conjuração: o poder sai da característica, e nenhum gesto, preparo ou objeto torna o efeito mais fácil. A única exceção é a imitação fiel do alvo, que não ajuda quem conjura: só liga o efeito àquele alvo (Lei da Similaridade, abaixo). As ferramentas do misticismo (cartas, pêndulo, bola de cristal, velas e componentes) servem à adivinhação e ao ritual do Cap. 6, que não são Efeito Beyonder. Na conjuração, baixa a dificuldade só o que segue, e tudo cabe no mesmo teto:" por:
> Não existe foco de conjuração: o poder sai da característica, e nenhum gesto, preparo ou objeto torna o efeito mais fácil. Entre os objetos, só contam os elos com o alvo, que não ajudam quem conjura: a imitação fiel do alvo (Lei da Similaridade, abaixo) e o intermédio do alvo quando a habilidade escrita o premia (Lei do Contágio, abaixo). As ferramentas do misticismo (cartas, pêndulo, bola de cristal, velas e componentes) servem à adivinhação e ao ritual do Cap. 6, que não são Efeito Beyonder. Quando uma habilidade escrita as pede, como os componentes dos feitiços do Bruxo, elas são requisito dessa habilidade e não baixam a dificuldade. Na conjuração, baixa a dificuldade só o que segue, e tudo cabe no mesmo teto:

**EN.** Replace "There is no casting focus: the power comes from the characteristic, and no gesture, preparation or object makes the effect easier. The only exception is a faithful imitation of the target, which does not help the caster: it only ties the effect to that target (Law of Similarity, below). The tools of mysticism (cards, pendulum, crystal ball, candles and components) serve the divination and the ritual of Ch. 6, which are not Beyonder Effects. In a casting, only the following lowers the difficulty, and all of it falls under the same ceiling:" with:
> There is no casting focus: the power comes from the characteristic, and no gesture, preparation or object makes the effect easier. Among objects, only links to the target count, and they do not help the caster: a faithful imitation of the target (Law of Similarity, below) and the target's medium when a written ability rewards it (Law of Contagion, below). The tools of mysticism (cards, pendulum, crystal ball, candles and components) serve the divination and the ritual of Ch. 6, which are not Beyonder Effects. When a written ability calls for them, like the components of the Warlock's spells, they are a requirement of that ability and do not lower the difficulty. In a casting, only the following lowers the difficulty, and all of it falls under the same ceiling:

Aplicar o mesmo texto PT em `motor/amostras.py` (`p_criando`) e recompor as pp. 88–89. Os nomes "Bruxo" e "Warlock" são os dos Volumes (v2pt:248 / v2en:248).

### B1 — §8.4 (texto do documento, só PT)
Trocar a frase "O resto dos Volumes não muda de regra: as habilidades que compram uma linha da Duração pelo número só passam a apontar a mesma linha na tabela nova (RB-0056); a dificuldade escrita vale (V2-0001, V1-0063, V4-0019, RB-0103), e as habilidades só ganham a assinatura na parada, a variação, o contra-efeito, o Ricochete e o ritual de efeito." por:
> Os itens absorvidos (8.6) também tocam os Volumes:
> - a RB-0046 e a RB-0056 renumeram as linhas de Alvos e área e de Duração que as habilidades compram pelo número, nos Volumes I e II, sem mudar o que compram;
> - a RB-0001 tira do Toque do Destino (Volume II) a exceção do 10, que virou regra geral, e acerta as notas da selagem (Volume III);
> - a RB-0049 arredonda para cima as parcelas da selagem (Volume III);
> - a dificuldade escrita vale (V2-0001, V1-0063, V4-0019, RB-0103).
>
> Fora disso, os Volumes não mudam de texto, e as habilidades só ganham a assinatura na parada, a variação, o contra-efeito, o Ricochete e o ritual de efeito.

### B2 — X-0023, campo "sugestao"
- PT: no texto novo, acrescentar a marca ao fim da frase: "…pois os espectadores acreditam estar vendo um truque. [Adaptação]"
- EN: "…since the spectators believe they are watching a trick. [Adaptation]"

A diagramação 2.0 transforma a marca em selo (GUIA_PDF_2.0, l. 424).

### B3 — §1.2 e Anexo B.3 (texto do documento, só PT)
- **§1.2**, ao fim: "O Foco dos feitiços do Bruxo (Volume II) é concentrar a própria Espiritualidade, como no cânone, e não um objeto."
- **B.3**, item Focos, ao fim: "O passo Foco do Bruxo do Eremita, no cânone, é concentrar a Espiritualidade; os componentes dele são requisito da habilidade escrita, não desconto."

### B4 — §2, parágrafo depois da tabela (texto do documento, só PT)
> Massa e Exposição respondem a lacunas da 1.2, não a queixas registradas. As Tabelas de Efeitos não davam preço para mover, segurar ou criar peso: o exemplo 8 não teria linha. E o efeito visto em público não tinha consequência fora da trilha de Exposição da organização do grupo (Como Criar sua Organização Beyonder, Cap. 10), embora o sigilo seja o centro do cenário (Igrejas, Falcões da Noite, Lei da Convergência).

## 6. O que não verifiquei
- **O PDF inteiro.** Olhei só a imagem e o texto das pp. 88–89. A composição é de outro verificador.
- **Os outros itens novos de `livros-1000.jsonl`.** Só li X-0020, X-0023, RB-0046, RB-0049, RB-0056 e os itens absorvidos pela §8.6.
- **O cânone do Desempenho de Palco.** Não há página da wiki com regra de plateia para o Trickmaster. A nota de (d) só diz que a regra não é canônica.
