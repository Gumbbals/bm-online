# Correções do lote F_RB (62 itens do Livro de Regras, rodada 3)

Saída completa em `correcoes_F_RB.jsonl`. Toda frase atual citada na `sugestao` foi conferida por script contra `fontes/*.md` (busca normalizada do `q.py`, com `confere_sug.py`), e cada trecho ou número trocado foi buscado nos dez manuscritos. Formato: `[arquivo:linha] trocar “atual” por “novo”`, PT e EN inteiros.

Legenda: **M** = mudou o mérito (regra, número, problema ou gravidade); **A** = mudou o alcance (mais lugares); **F** = só forma (frase atual e nova inteiras, linha, EN completo); **R** = recusada.

| id | tipo | o que mudou | por quê |
|---|---|---|---|
| RB-0001 | F | EN novo do Toque do Destino (v2en:1649) com “their choice”. | Errata E05; único defeito da rodada 2 (d 90). |
| RB-0002 | A | Frases inteiras com linha; entram o Cap. 9 (rb_pt:5451) e a nota do V3 (v3pt:354). | As duas repetem a definição curta e ficariam contra a regra nova. |
| RB-0003 | F | Três células inteiras, PT e EN; EN usa “Severe Failure”. | Sugestão em prosa resumida; o EN dava “Grave Failure”, termo que o rb_en não usa. |
| RB-0004 | F | Frase inteira com linha; a meta entra na mesma frase. | Correção proposta da rodada 2 (c 95, e 90). |
| RB-0006 | F | Frases inteiras nas duas seções (l.411 e 546), PT e EN. | Fragmento sem linha; a exceção do Teste oposto também precisava dizer a dificuldade. |
| RB-0007 | M | A fórmula 3 + metade vale só para atributos; sai o “teto 10”; entra a linha Cativado; grav. baixa. | Aplicada a pontos de Sequência e Determinação, contradizia rb_pt:3105, 3622, 3959 e efeitos-v2 §3.10 e achatava a hierarquia; a fórmula nunca passa de 8. |
| RB-0010 | F | Frase inteira com linha e exemplo, PT e EN. | Fragmento sem linha. |
| RB-0011 | F | Linha inteira da tabela, PT e EN. | Sem linha e sem o EN atual. |
| RB-0012 | F | Coluna nova com as duas células (Curto e Longo), PT e EN; EN “returns”. | Correção proposta da rodada 2 (c 90, e 80). |
| RB-0013 | A | Frases inteiras; entra a frase do exemplo do Clube do Tarô (l.712), com fonte na wiki (Tarot Club; Sefirot). | Sem o Castelo, o exemplo contrariaria a regra nova. |
| RB-0016 | A | Parágrafo da cura do Agravado escrito (Inteligência + Medicina, dif. 8); entra a linha da fome (l.631) como exceção, com a taxa que o livro já dá (metade do Vigor no descanso longo); as células da tabela ficam com a RB-0017. | Sugestão em resumo; a linha No peso mínimo curava Agravado com descanso e a tabela era trocada por dois itens. |
| RB-0017 | F | Células inteiras, PT e EN, já sem a cura de Agravado. | Uma troca só para as mesmas células da RB-0016. |
| RB-0018 | F | Frase inteira com linha; remete às condições da RB-0068. | Sem linha; os números seguem a regra do autor (Seq. 4; grupo do Senhor dos Mistérios na 3). |
| RB-0019 | A | Frase inteira com linha; a tabela O que cada recurso compra (E19) ganha o limite. | A E19 descreve o mesmo recurso e ficaria sem o limite. |
| RB-0020 | M | Problema e evidência refeitos com a E17; entra a frase do Passo 2 (l.855); EN “Determination”. | Depois da E17 a Determinação não é dificuldade de quem ataca; o EN usava “Willpower”. |
| RB-0021 | F | Frase inteira com linha; a remissão diz o efeito. | Fragmento sem linha. |
| RB-0023 | A | Nove ocorrências do nome do antecedente, PT e EN (Cap. 3, Alma, V2 l.1370, V3 l.131). | O item só dizia “renomear”. |
| RB-0027 | M | Intimidar = Presença ou Manipulação + Intimidação; Provocar/Insultar social = Manipulação + Expressão; provocar em combate = Presença + Intimidação. | A sugestão anterior contrariava o combate social do Cap. 8 (vetor Provocação e insulto). |
| RB-0028 | F | Linha inteira da tabela com os termos do rb_en. | Correção proposta da rodada 2 (d 85: “Larceny/Unlock”; e 85). |
| RB-0029 | M | Sabedoria + Meditação nas quatro passagens; o efeito remete aos usos que já existem; sai a Visão Espiritual grátis. | A Visão Espiritual sem custo contrariava a Cegueira e o V1; o −1 por 1 sucesso divergia do Cap. 9. |
| RB-0030 | A | As 18 linhas em que o Talento entra numa parada, PT e EN; EN Alertness. | O item só dizia “renomear”. |
| RB-0034 | F | Frase inteira com linha; “mais/menos avançada” (RB-0055). | Fragmento sem linha. |
| RB-0037 | F | Frase inteira com linha. | Fragmento sem linha. |
| RB-0038 | F | Parágrafo inteiro com o lugar exato, PT e EN; PERGUNTA AO AUTOR sobre a taxa de recompra em XP. | Sem lugar nem linha; a taxa (1:1 ou o dobro, como a Vantagem) não tem fonte. |
| RB-0041 | F | Frase inteira com linha, na redação da RB-0024. | Fragmento sem linha. |
| RB-0042 | F | Linhas inteiras; a linha Antecedente já existia e só ganha a exceção; EN “Determination”. | O item mandava acrescentar uma linha que já existe; o EN usava “Willpower”. |
| RB-0043 | A | Frases inteiras; entra o conselho do Cap. 10 (l.6236). | O Cap. 10 repetia o preço antigo. |
| RB-0047 | F | Linha e nota inteiras, PT e EN. | Sem linha; a nota dizia que só a redução custa o dobro. |
| RB-0048 | F | As duas passagens do Cap. 5 da 1.2 com o texto de efeitos-v2 §3.4. | Texto sem lugar; agora compatível com o novo Cap. 5. |
| RB-0050 | A | Tabela do RB e os 15 itens Espiritualidade dos caminhos corpóreos dos Volumes I e II, PT e EN; investimento da Abominação 9→8; o Volume IV fica com a V4-0015, que já faz a mesma troca; ordem de aplicação depois da V1-0124, V1-0017 e V2-0004. | Os Volumes repetiam 12, 15 e 18 e ficariam contra a tabela. |
| RB-0051 | R | Recusada; sugestão “sem mudança”. | O patamar 15 do Perfil Místico é desenho declarado e compensado nos Volumes (v1pt:105, 253, 972, 985; v2pt:347, 527; v4pt:334). |
| RB-0052 | F | Frase inteira com linha; EN “increase” e “they”. | Fragmento sem linha. |
| RB-0053 | A | Cabeçalho e as duas frases do parágrafo que repetiam “10 na Seq. 1”. | O parágrafo de rb_pt:2516 tinha o mesmo problema do cabeçalho. |
| RB-0054 | F | Frase inteira com linha, PT e EN. | Correção proposta da rodada 2 (e 90). |
| RB-0055 | M | Só a frase do conjuntivo muda; sai a instrução de trocar o termo em todo o livro. | O livro já tem convenção declarada (rb_pt:150); a instrução global não tinha lista e contrariava a convenção. |
| RB-0056 | A | Linhas da tabela; custo do permanente = investimento máximo; dez habilidades dos Volumes I e II sobem 1 sucesso para apontar à mesma linha. | Os Volumes compram as linhas pelo número e ficariam apontando para outra duração. |
| RB-0058 | A | Frases inteiras; entra a linha Alquimia do Cap. 2. | A linha pedia teste para toda poção. |
| RB-0059 | F | Frase inteira com linha; contas com RB-0001. | Fragmento sem linha. |
| RB-0060 | F | Frase inteira com linha; teto pelo investimento máximo (RB-0049). | Fragmento sem linha. |
| RB-0061 | F | Frase inteira com linha. | Fragmento sem linha. |
| RB-0063 | F | As três frases inteiras com “Marca da Forma”, PT e EN. | Correção proposta da rodada 2 (e 75). |
| RB-0064 | F | O passo 4 inteiro, com abertura e fecho, PT e EN; “efetiva” pela E17. | Correção proposta da rodada 2 (e 80). |
| RB-0066 | A | Três linhas da referência rápida; entra o exemplo do Volume III (v3pt:1114). | O V3 refazia a conta antiga. |
| RB-0071 | F | Frase inteira no item Ingredientes principais; EN “maximum Determination”. | Fragmento sem linha; o EN usava “Willpower”. |
| RB-0075 | F | Frase inteira com linha, com as palavras da tabela completa. | Fragmento sem linha. |
| RB-0076 | M | Espelho fica entre os instrumentos; espelho mágico vira método à parte, sem −1; PERGUNTA AO AUTOR sobre vantagem. | A wiki põe o espelho entre os instrumentos comuns; o −1 contrariava a decisão de 10/12 e não tem fonte. |
| RB-0078 | A | Entra a frase da Alma (rb_pt:3957). | Correção proposta da rodada 2 (c 85). |
| RB-0079 | F | Frase inteira, PT e EN, com linha. | Correção proposta da rodada 2 (e 85). |
| RB-0081 | F | Trocas uma a uma sobre a tabela da RB-0080; sai a nota; PERGUNTA AO AUTOR sobre a Compostura. | O item só dava a lista de nomes; a RB-0080 já reescreve a mesma tabela. |
| RB-0091 | R | Sugestão “sem mudança”. | Correção proposta da rodada 2 (e 90); a recusa se sustenta. |
| RB-0094 | F | Linha inteira da tabela, PT e EN. | Fragmento sem linha. |
| RB-0096 | F | Frase inteira; o limiar 3 e o limite por sessão vão para a coluna Efeito; evidência corrigida (96%, não 99%). | Fragmento sem linha; mudar a coluna “Quando acontece” contrariaria Graus de resultado. |
| RB-0117 | F | As duas orações com linha; EN “sem mudança” com motivo. | Fragmento sem linha. |
| RB-0118 | F | Frase inteira depois da tabela, PT e EN. | Sem lugar exato nem linha. |
| RB-0119 | F | O item inteiro da lista, PT e EN, com linha. | Sem linha. |
| RB-0120 | F | Frase inteira com linha, como propôs o verificador. | Correção proposta da rodada 2 (c 95, e 85). |
| RB-0122 | F | Oração inteira, PT e EN, com linha. | Fragmento sem linha. |
| RB-0124 | F | Frases inteiras, PT e EN, com linha; conta do exemplo conferida. | Fragmento sem linha. |
| RB-0127 | F | Frase inteira, PT e EN, com linha. | Sem linha. |
| RB-0132 | F | Parágrafo inteiro com o lugar exato; números marcados como proposta [Adaptação]. | Sem linha. |
| RB-0134 | A | Célula inteira; entra v3pt:1126; seção do V3 com o nome real (Comprar e vender). | Correção proposta da rodada 2 (c 85, e 90). |
| RB-0135 | F | Frase inteira com linha, PT e EN. | Sem linha. |

## Resumo

- **62 itens** gravados: 60 corrigidos e 2 recusados (RB-0051, nova recusa; RB-0091, recusa mantida, agora com “sem mudança”).
- **Mérito mudou em 7:** RB-0007, RB-0020, RB-0027, RB-0029, RB-0055, RB-0076 e a recusa da RB-0051. Os demais mudaram de forma (F) ou de alcance (A: mais lugares que repetem o mesmo texto ou número).
- **Regras de 10/12 aplicadas:** nenhum item propõe foco de conjuração, desconto por Atuação ou Preparo; a RB-0076 perdeu o “−1” do espelho mágico; as remissões ao novo Cap. 5 dizem “Modificadores”. EN novo com “they/their” (E05). Nenhum fato de cânone sem fonte: a RB-0013 cita a wiki (Tarot Club, lida em 10/12; Sefirot), a RB-0016 usa a taxa que o livro já dá, e os números que não têm fonte ficaram como PERGUNTA AO AUTOR.

### Ordem de aplicação e ligações com outros lotes
- RB-0050 depois da V1-0124 (lote J), da V1-0017 (lote G) e da V2-0004; o Volume IV fica com a V4-0015, que já faz a mesma troca.
- RB-0056 depois da RB-0046 e da V1-0097 (lote J), da V2-0010 e da X-0001 (lote I).
- RB-0081 depois da RB-0080 (lote A), que reescreve a mesma tabela.
- RB-0016 e RB-0017: as células de Integridade da tabela de Descanso mudam uma vez só, pela RB-0017; a RB-0012 acrescenta a coluna nas mesmas linhas.
- RB-0006, RB-0007 e RB-0008 trocam frases diferentes de rb_pt:411.
- RB-0019 acrescenta o limite de 1 ponto por teste à tabela que a errata E19 cria.

### PERGUNTA AO AUTOR (ficou sem decidir)
- **RB-0038:** taxa da recompra da desvantagem em XP: 1 XP por ponto (item) ou o dobro, como a Vantagem comprada com XP (rb_pt:2231).
- **RB-0076:** vantagem mecânica do espelho mágico: nenhuma (texto atual do item), −1 na dificuldade (se a adivinhação ficar fora dos Modificadores) ou 1 sucesso a mais.
- **RB-0081:** “Abalado/Shaken” continua nomeando a 2ª faixa de Compostura e a faixa 2 da Escala de Estabilidade.
- **efeitos-v2 §8.4** diz que “o resto dos Volumes não muda de texto”, mas a RB-0050 e a RB-0056 (ambas absorvidas pelo novo Cap. 5) mudam números nos Volumes I e II para não deixá-los contra as tabelas.
