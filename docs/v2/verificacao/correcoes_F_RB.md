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
| RB-0013 | A | Frases inteiras; entra a frase do exemplo do Clube do Tarô (l.712). | Sem o Castelo, o exemplo contrariaria a regra nova. |
| RB-0016 | A | Parágrafo da cura do Agravado escrito (Inteligência + Medicina, dif. 8); entra a linha da fome (l.631) como exceção; as células da tabela ficam com a RB-0017. | Sugestão em resumo; a linha No peso mínimo curava Agravado com descanso e a tabela era trocada por dois itens. |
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
| RB-0038 | F | Parágrafo inteiro com o lugar exato, PT e EN. | Sem lugar nem linha. |
| RB-0041 | F | Frase inteira com linha, na redação da RB-0024. | Fragmento sem linha. |
| RB-0042 | F | Linhas inteiras; a linha Antecedente já existia e só ganha a exceção; EN “Determination”. | O item mandava acrescentar uma linha que já existe; o EN usava “Willpower”. |
| RB-0043 | A | Frases inteiras; entra o conselho do Cap. 10 (l.6236). | O Cap. 10 repetia o preço antigo. |
| RB-0047 | F | Linha e nota inteiras, PT e EN. | Sem linha; a nota dizia que só a redução custa o dobro. |
| RB-0048 | F | As duas passagens do Cap. 5 da 1.2 com o texto de efeitos-v2 §3.4. | Texto sem lugar; agora compatível com o novo Cap. 5. |
| RB-0050 | A | Tabela do RB, tabela 4.2 do V4 e 18 itens Espiritualidade dos caminhos corpóreos (V1, V2, V4), PT e EN; investimento da Abominação 9→8. | Os Volumes repetiam 12, 15 e 18 e ficariam contra a tabela. |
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
