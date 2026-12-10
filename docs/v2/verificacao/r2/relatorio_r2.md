# Relatório do verificador independente, rodada 2 — B&M 2.0

Data: 10/12/2026. Escopo: os 100 itens de `verificacao/amostra_r2.jsonl` (as 8 críticas, que já estavam na rodada 1, e 92 itens que não estavam, entre eles as 3 recusadas) e as 29 erratas de `erratas.jsonl`, já corrigidas. O `efeitos-v2.md` ficou fora, como pedido. Não alterei nenhum arquivo fora de `verificacao/r2/`.

## Método

- **Texto.** Para cada item, li o registro inteiro, a nota da rodada 1 (quando havia) e as linhas citadas nos manuscritos PT e EN. A checagem automática (`ferramentas/confere_sug.py`, `errata.py`) procura cada frase atual nos dez arquivos, diz em que linha está e se aparece em outras linhas que o item não cita. Ela também acusa reticências, "same/idem/equivalentes", termos proibidos e he/his/him no EN novo. Depois conferi à mão o contexto de cada item e busquei no resto dos livros as passagens que repetem a mesma regra ou o mesmo número (`q.py`, `linha.py`, `seqde.py`, grep).
- **Conflito entre itens.** `sobrepoe.py` e `pares_sobrepostos.py` cruzam as frases atuais citadas pelas 506 sugestões e pelas 29 erratas. O resultado está em `sobreposicoes_r2.tsv`: 35 pares de itens trocam a mesma linha, e 25 deles não se citam em `liga`. Os conflitos de regra que não aparecem por citação literal, como RB-0057 × RB-0131, achei lendo.
- **Contas.** Usei `dados.py` (probabilidade exata em frações, com o 10 valendo 2 em qualquer dificuldade, RB-0001) para refazer todos os números das evidências e das correções. Também refiz à mão as faces dos exemplos (V3-0008, E10, E23).
- **PDFs 1.2.** Com PyMuPDF, contei os '[SEM ARTE]' do V3 por página e por capítulo (`pdf_semarte.py`), medi a cor de fundo do V1 e do V4 e contei as caixas "Atributos e tetos" do V1 e do V2.
- **Cânone.** Usei as cópias locais (`wiki/`) e, para o que não estava nelas, a wiki Fandom via Firecrawl em 10/12: Justiciar Pathway/Abilities, Demoness Pathway/Abilities, Poker Card e Silver Bells. As cópias estão em `wiki_web/`. Não usei nenhuma outra fonte.
- **Site.** Para a E27, conferi o código em `www/js` e `www/data`.
- **Escala.** É a mesma da rodada 1: 100 = sem defeito; desconto por defeito com evidência; na dúvida entre duas notas, a menor. O que não pude conferir não conta como defeito, mas não leva 100 em (a). Três regras foram fixadas antes de dar as notas:
  - **(d), pronome no EN.** O EN novo com he/his genérico contra a E05 leva 85 quando o pronome foi escrito pelo item e 90 quando só sobrou da frase antiga. As Sequências com gênero imposto pela E05 ficam fora.
  - **(e), como está definido nesta tarefa.** O texto PT e EN tem de estar completo, com a frase atual e a nova inteiras e o local com linha. Fragmento só com a frase nova, sem a atual e sem linha, leva 90. Se também não está claro o que sai, leva 85. Instrução sem texto, alternativa ou "EN equivalente" leva de 70 a 80. A rodada 1 foi mais branda com o formato curto (por exemplo, a RB-0077 teve 100 em (e) só com a frase nova); ver a comparação abaixo.
  - **Itens de arte (VIS).** O (e) mede se a especificação está completa, porque esses itens não trocam texto.
- **Recusadas.** As notas medem se a recusa se sustenta: (b) o problema de fato não existe ou é desenho; (e) a sugestão diz "sem mudança".

## Médias, mínimos e itens abaixo de 95

### Sugestões (100 itens)
| Critério | Média | Mínimo | Itens < 95 |
|---|---|---|---|
| (a) evidência confere | 99,8 | 90 (V1-0043) | 1 |
| (b) problema real | 99,95 | 95 (V2-0029) | 0 |
| (c) corrige sem criar outro problema | 95,8 | 65 (V1-0043) | 28 |
| (d) cânone, termos e decisões | 97,6 | 70 (V1-0043) | 17 |
| (e) pronto para aplicar | 91,7 | 70 (V2-0080, V1-0061, V1-0065, X-0009) | 50 |

63 itens têm pelo menos um critério abaixo de 95, e 37 passam em tudo. A divisão mais útil é pela reescrita dos corretores:

| Grupo | Itens | Passam em tudo | Média (e) | Média (c) |
|---|---|---|---|---|
| Reescritos pelos corretores | 49 | 37 | 99,8 | 98,2 |
| Não reescritos (iguais à versão de antes) | 51 | 0 | 83,8 | 93,5 |

Os 12 reescritos que não passam caem só em (c) ou (d), por conflito com outro item, ocorrência esquecida ou pronome. Todos os 51 não reescritos caem em (e), menos a V2-0042, que cai em (c). Nas notas de (e) desses 51:
- 33 estão entre 85 e 90: frase atual ou linha ausente, ou fragmento sem ponto de troca;
- 17 estão entre 70 e 80: texto não escrito, instrução genérica ou "EN equivalente".

As 3 recusadas: RB-0091, V1-0090 e V1-0092 têm recusa que se sustenta. Na RB-0091, o campo "sugestao" ainda traz o texto da mudança recusada (e 90).

### Erratas (29)
| Critério | Média | Mínimo | Itens < 95 |
|---|---|---|---|
| (a) | 99,3 | 95 (E15, E21, E23, E25: Discord não conferível) | 0 |
| (b) | 98,3 | 90 (E13, E14) | 2 |
| (c) | 98,3 | 85 (E24) | 4 |
| (d) | 100 | 100 | 0 |
| (e) | 98,8 | 90 (E05, E19) | 2 |

8 erratas têm algum critério abaixo de 95 (E05, E06, E09, E12, E13, E14, E19, E24); 21 passam em tudo.

## Comparação com a rodada 1

| | (a) | (b) | (c) | (d) | (e) | Algum < 95 |
|---|---|---|---|---|---|---|
| Sugestões R1 (outra amostra de 100) | 97,2 | 93,8 | 90,2 | 94,5 | 88,5 | 82 |
| Sugestões R2 | 99,8 | 99,95 | 95,8 | 97,6 | 91,7 | 63 |
| Erratas R1 | 94,7 | 94,0 | 92,8 | 97,1 | 85,3 | 20 |
| Erratas R2 | 99,3 | 98,3 | 98,3 | 100 | 98,8 | 8 |

- **As 8 críticas (presentes nas duas rodadas).** Na rodada 1 nenhuma passava; agora passam três: RB-0084, V3-0047 e V4-0055. As outras cinco subiram e ficaram em 90:
  - RB-0001: d 90;
  - RB-0046: c 90 e d 90;
  - RB-0070: c 90;
  - RB-0083: c 90;
  - V3-0001: c 90 e d 90.
- **O que melhorou.**
  - O EN completo resolveu o pior defeito da rodada 1 nos itens reescritos.
  - As correções de mérito pedidas foram feitas: RB-0001 agora cobre o V3 e o V2; RB-0046 cobre 27 passagens; RB-0084 cita as reduções do próprio RB; V4-0055 traz as cores certas.
  - As erratas passaram de resumo a texto pronto.
- **O que não melhorou.**
  - A metade da lista que os corretores não tocaram continua no formato curto, que a regra (e) desta rodada não aceita. Na amostra, foram 51 de 100; na lista, são 238 de 506.
  - Os conflitos entre itens aceitos continuam: o campo `liga` segue quase vazio.
- **Escala.** A média de (e) nas sugestões não é diretamente comparável, porque a rodada 1 deu 95 a 100 a fragmentos que só traziam a frase nova. Pela régua da rodada 1, quase todos os 33 itens que tiveram 85 ou 90 em (e) teriam passado. Os 17 com nota de 70 a 80 cairiam também lá.

## Itens abaixo de 95, com o motivo e a correção que falta

A evidência completa de cada item está em `notas_sugestoes_r2.tsv` e `notas_erratas_r2.tsv`.

### Erros de mérito (c ou d), do mais grave ao mais leve
| Item | < 95 | Motivo | Correção que falta |
|---|---|---|---|
| V1-0043 | a 90, c 65, d 70, e 75 | Dá "10 sucessos automáticos" às Seq. 0 da Morte e do Gigante. As aceitas V1-0074 e V1-0073 dão "sucessos máximos automáticos" (20) às mesmas linhas. A troca mecânica quebra as frases (l.1254 "sem rolagem no qual..."). Os números são da regra velha do 10. | Fundir com a V1-0074 ou recusar como coberta por ela. |
| RB-0057 | c 70, d 85, e 75 | Choca com a RB-0131, aceita: duas regras para beber sem ritual (dif. 10 com um sucesso, 54,8%, × dif. 10 com meta 3, 3% a 22%). O EN usa "Willpower". | Uma regra só (o autor escolhe), escrita em rb_pt:2324, 2390, 5570 e 5699; usar "Determination". |
| RB-0131 | c 70, e 75 | O mesmo choque com a RB-0057. Um bloco de texto só para quatro lugares, sem frase atual. | A mesma fusão; as trocas lugar a lugar. |
| V1-0095 | c 75, e 85 | A V1-0094, aceita, reescreve a mesma frase (v1pt:194) com "3 efeitos de Semideus"; esta põe 2. Nenhuma cita a outra. | Um texto só para v1pt:194 / v1en:274, com as duas ligadas. |
| V2-0086 | c 80, d 85, e 85 | "O teto escrito limita só os demais atributos" contraria rb_pt:2415 ("até o teto que a própria descrição declara"), que a V1-0067 mantém. | Mudar também o RB (e a V1-0067) ou resolver nas dez Sequências do V2; dar linha. |
| V1-0065 | c 85, d 85, e 70 | Os intervalos por área (hora ou dia) não seguem as faixas de efeitos-v2 §3.12 (10 minutos, 1 hora, 1 dia pela meta); a instrução é genérica para cinco linhas. | Cinco frases inteiras, PT e EN, com o intervalo pela meta. |
| V1-0061 | c 85, d 85, e 70 | "Manter de cada uma só o efeito e o preço" sem texto final; a V1-0016 reescreve a mesma entrada (l.871); o EN novo diz "he". | Seis entradas inteiras, como a V1-0123; fundir com a V1-0016; usar "they". |
| V3-0041 | c 90, d 85, e 75 | O Patamar novo usa a faixa velha "6 e 5", contra a RB-0083/V3-0002. Falta o lugar exato da mudança de seção, o Patamar EN e os campos dos Sinos. | "7 a 5 [Adaptação]"; fichas inteiras no molde de artefato, PT e EN, com a posição. |
| V2-0081 | c 90, d 85, e 75 | Apaga oito orações sem dar linhas nem texto; o EN novo diz "he invests ... his pool"; v2pt:1323 fica de fora. | Listar as linhas (288, 309, 365, 467, 486, 526, 548); usar "they"; decidir a 1323. |
| V1-0112 | c 90, d 85 | O texto novo mantém "maldição de Artefato Selado" / "curse"; a X-0010, aceita, reescreve a mesma frase com "Defeito". | Usar "o Defeito de um Artefato Selado" / "Flaw" e ligar à X-0010. |
| V3-0008 | d 85 | A célula nova mantém "Mitigação de Maldição" / "Curse Mitigation", contra a X-0010, que renomeia a habilidade. | "Mitigação de Defeito" / "Flaw Mitigation". |
| V4-0012 | d 85, e 85 | Põe o teto do Integrador do Dao entre as Seq. 4 e 1; a wiki diz "similar to sequence 0, slightly weaker". Não diz se troca o parágrafo de v4pt:270. | Teto perto da Seq. 0 (ou justificar); "trocar o parágrafo de v4pt/v4en:270". |
| RB-0028 | d 85, e 85 | O EN diz "Larceny" e "Unlock"; o rb_en usa "Sleight of Hand" e "Pick Lock". O texto está em prosa para uma linha de tabela. | A linha inteira da tabela, PT e EN, com os termos do rb_en. |
| V2-0101 | c 85, e 75 | A Linguística (v2pt:424) fica sem texto; "de modo raso" não define o Misticismo; um fragmento só para duas orações. | Três trocas inteiras; definir o Misticismo raso. |
| V1-0125 | c 85, e 85 | Faltam 5 de 15 ocorrências (v1pt:884, 990, 998, 1130 ×2) e a grafia "Sephirots". | Listar as 15 ocorrências com o artigo de cada uma. |
| RB-0078 | c 85 | rb_pt:3957 / rb_en:3929 repetem "humano comum vivo concede 1 sucesso". | Trocar também essas linhas por 2. |
| RB-0134 | c 85, e 90 | v3pt:1126 continua dizendo que o RB não tem teste. | Trocar v3pt/v3en:1126; dar as linhas. |
| RB-0046 | c 90, d 90 | Falta a Jornada (v1pt:244: quarteirão com 4, cidade com 6). O EN novo mantém "he/his" em 9 frases. | Incluir a l.244 (3 e 5) ou declará-la pacote; usar "they". |
| V1-0048 | c 90, e 85 | As Lâminas de Vento (v1pt:673) usam o mesmo Efeitos Múltiplos proibido; "um lugar por sucesso" mistura escala própria com a tabela. | Incluir a l.673; frases inteiras com linha EN. |
| V1-0067 | c 90, d 90 | Ficam fora v1pt:900 e 1024, com a mesma fórmula; o EN novo mantém "he" em duas frases. | Incluir as duas linhas; usar "they". |
| V2-0042 | c 90 | Ficam sem arredondamento v2pt:551 (Seq. 1) e 848 (Seq. 3). | Incluir as duas linhas. |
| V2-0080 | c 90, e 70 | As metas atuais são faixas ("de 30 a 50"), e o item não diz se viram número; falta a l.359; não há frases. | Quatro frases inteiras, PT e EN, com linha. |
| V4-0001 | c 90, e 80 | A v4pt:2118 fica contradizendo a regra; o EN traz só uma das três trocas. | Três trocas PT/EN (202, 226, 2118). |
| V2-0017 | c 90, e 85 | "1 turno sem alocação" contraria a tabela de Duração (0 = instantâneo). | Declarar como pacote ("1 turno, mais a tabela"); dar a âncora. |
| RB-0012 | c 90, e 80 | A coluna nova vem sem a célula de cada linha (Curto e Longo); o EN diz "devolves". | Duas células, PT e EN. |
| V3-0025 | c 90, e 90 | Não serve para o Defeito escrito das fichas do catálogo; falta a linha. | A regra para o Defeito escrito; a linha 627. |
| X-0008 | c 90, e 90 | Fica "ação complexa" na Exaustão (rb_pt:4830 / rb_en:4802). | Trocar também essas linhas. |
| RB-0070 | c 90 | A mesma frase de rb_pt:3479 tem outra redação na E03, que manda. | Na parte da Acomodação, "aplicar a E03 como está". |
| RB-0083 / V3-0001 | c 90 (V3-0001 também d 90) | A mesma tabela tem redação diferente nos dois itens (Grau 1: "a partir da 3" × "parcial na 3"; Grau 0 com e sem [Adaptação]). | Uma redação só nos dois livros, com "[Adaptação]" no Grau 0. |
| RB-0049 | c 90 | A V3-0015 reescreve v3pt:304 com outro texto; o motivo diz que a tabela do V3 não muda, mas a V3-0015 a muda. | Deixar a l.304 com a V3-0015; ligar os dois itens. |
| RB-0001 | d 90 | O EN novo mantém "dice of his choice" (Sortudo, Seq. 7). | "their choice". |
| V2-0046 | d 90 | O mesmo: "his choice" (Mago da Desgraça). | "their choice". |
| V2-0054 | d 90 | O EN novo mantém "his advancement ritual" e "he receives" (Druida). | "their" / "the Druid". |

### Só formato (e): o conteúdo confere
| Item | (e) | O que falta |
|---|---|---|
| RB-0063 | 75 | O texto das duas frases (rb_pt:3028, 3030) com "Marca da Forma"; o EN não tem texto. |
| V2-0029 | 75 (b 95) | Quatro das cinco trocas EN ("e equivalentes"); a oração atual de cada linha. A l.1165 não diz "acima dos limites". |
| X-0009 | 70 | As oito trocas escritas (uma forma só) e as linhas EN (rb_en:3157, 3331, 3463, 3725; v2en:835; v3en:4339; v4en:1260, 1564). |
| V4-0020 | 80 | Dizer se substitui a frase de v4pt:342; possessivos do EN ("the caster's"). |
| V1-0054 | 80 | As frases atuais de l.1425–1426; a Muralha repete a oração que já existe. |
| RB-0064 | 80 | O passo 4 inteiro, com a abertura e o fecho, PT e EN. |
| V2-0117 | 85 | "trocar ... por" com linha; o EN novo não bate com o atual ("entire"). |
| V2-0041 | 85 | Concordâncias ("os Sephirots" → "as Sefirot"); linhas EN; o idioma é "ambos". |
| V1-0038, RB-0079, V4-0024, V4-0035, RB-0120 | 85 | Frase atual e linha, PT e EN. V4-0024 e V4-0035 têm erro no EN novo ("this volume only", "friends coins"). |
| RB-0054, V1-0013, V1-0024, V1-0032, V1-0041, V1-0050, V2-0037, V2-0095, V2-0113, V3-0009, V3-0013, V3-0031, V3-0045, X-0007, RB-0004 | 90 | Fragmento ou frase nova inteira sem "trocar ... por" e sem linha. O PT atual quase sempre está na evidência, mas o EN atual não. RB-0004 também não fecha a conta da meta (c 95). |
| RB-0091 (recusada) | 90 | Trocar a sugestão por "sem mudança". |

### Erratas
| Errata | < 95 | Motivo | Correção que falta |
|---|---|---|---|
| E24 | c 85 | A Lábia nova fica com "barganhar com mentira", mas vários trechos dos Volumes negociam sem mentir com Manipulação + Lábia (v4pt:548, 1037; v2pt:442, 1696, 72). | Manter "barganhar" na Lábia ou listar e trocar esses trechos. |
| E06 | b 95, c 90 | A linha "Atributos e tetos" e a soma do site não separam o ganho que a V1-0067 declara ser o próprio Incremento: a ficha somaria duas vezes. | A frase de exceção. |
| E12 | c 90 | A mesma interação na regra do site. | "Exceto o ganho declarado Incremento (V1-0067)". |
| E09 | c 90 | O exemplo usa os 3 sucessos brutos depois de vencer um teste oposto (pelos líquidos seriam 2); falta a dificuldade do vigia. | Dizer se contam brutos ou líquidos, ou trocar o exemplo; dar a dificuldade do vigia. |
| E13 | b 90, e 95 | Pedido de desenho, não defeito; tabela em linha. | Tabela linha a linha. |
| E14 | b 90 | Pedido de regra nova, não defeito. | Nada no texto; é decisão do Portão 1. |
| E19 | c 95, e 90 | Tabela em linha; o EN de efeitos-v2 §3.8 já existe (a errata diz que não); o custo escrito que só paga o Agravado fica na fronteira. | Tabela linha a linha; citar o EN atual; uma frase para esse custo. |
| E05 | e 90 | Regra global por script, sem lista; bem definida. Sete itens aceitos ainda trazem he/his. | Passada de they nos itens aceitos antes de aplicar. |

E10 tem a mesma nota desatualizada sobre o EN de §3.8 (e 95).

## Padrões que se repetem

1. **Metade da lista nunca foi reescrita.**
   - Na amostra, os 51 itens que os corretores não tocaram estão todos abaixo de 95, quase só em (e): fragmento sem frase atual, local sem linha, EN sem âncora, "e equivalentes" ou instrução genérica.
   - Os 49 reescritos têm (e) 99,8.
   - Pela proporção, os 238 itens não reescritos da lista estão na mesma situação. É o maior bloco do que falta.
2. **Conflito entre itens aceitos, sem `liga`.**
   - Dois itens trocam a mesma frase ou a mesma regra com textos diferentes: RB-0057 × RB-0131; V1-0043 × V1-0073/V1-0074; V1-0095 × V1-0094; V1-0112 e V3-0008 × X-0010; V1-0061 × V1-0016; RB-0070 × E03; RB-0049 × V3-0015; RB-0083 × V3-0001; V2-0086 × rb_pt:2415 e V1-0067; E06/E12 × V1-0067.
   - `sobreposicoes_r2.tsv` lista 35 pares por citação literal, 25 sem `liga`. Os conflitos de regra sem frase em comum só aparecem lendo.
3. **Ocorrência esquecida.** A troca vale num lugar e o mesmo texto fica velho em outro: RB-0046 (v1pt:244), V1-0048 (v1pt:673), V1-0067 (v1pt:900, 1024), V1-0125 (5 ocorrências), V2-0042 (v2pt:551, 848), RB-0078 (rb_pt:3957), RB-0134 (v3pt:1126), V4-0001 (v4pt:2118), X-0008 (rb_pt:4830), E24 (negociação nos Volumes).
4. **EN novo com he/his contra a E05:** RB-0001, RB-0046, V1-0061, V1-0067, V2-0046, V2-0054, V2-0081. **Termo fora do glossário:** "Maldição/curse" contra a X-0010 (V1-0112, V3-0008); "Willpower" (RB-0057); "Larceny/Unlock" (RB-0028); faixa velha de patamar contra a RB-0083 (V3-0041).
5. **Regra velha do 10 na evidência:** V1-0043 ("média zero", 35,3%) e o "problema" da V2-0080. Menos casos que na rodada 1.
6. **Regra nova com número próprio que não conversa com o sistema:** V2-0017 (default de Duração), V1-0065 (intervalos fora de §3.12), V4-0012 (teto abaixo do cânone).

## O que não deu para verificar
- **Discord.** As respostas do autor citadas pelas erratas E15, E21, E23 e E25 (por isso o 95 em (a)) e a decisão "aprovado no GUIA" de várias outras. Conferi só o que elas dizem dos manuscritos.
- **V4-0052.** Que as cinco citações soltas foram traduzidas da página de habilidades da wiki: as páginas dos Caminhos não padrão não foram baixadas.
- **PDFs EN.** Não medi os PDFs EN de V3-0047 e V4-0055. Na V4-0055, a "carta de tarô" ausente só foi conferida pelo texto da página, não por imagem.
- **V3-0047.** A divisão dos 82 '[SEM ARTE]' por capítulo foi conferida por outro método (último título visto). O resultado é compatível, não idêntico.
- **Resto da lista.** As 406 sugestões fora da amostra não foram avaliadas. Só passaram pela busca global de sobreposição.
- **Wiki, achado lateral.** A página Justiciar Pathway/Abilities baixada hoje traz "Weapon Proficiency" (Sheriff), "Illusory Torture Devices" (Interrogator) e "Order Proxy". A rodada 1 deu nota 40 em (a) à V2-0109 por dizer que esses nomes não existiam. A V2-0109 não está nesta amostra, mas o veredito da rodada 1 deve ser revisto (cópia em `wiki_web/`).

## Arquivos
- `notas_sugestoes_r2.tsv`: 100 linhas (id, a, b, c, d, e, defeito encontrado com evidência, correção proposta).
- `notas_erratas_r2.tsv`: 29 linhas, no mesmo formato.
- `sobreposicoes_r2.tsv`: os 35 pares de itens que trocam a mesma linha, com a coluna `liga`.
- `wiki_web/`: as páginas da wiki Fandom baixadas em 10/12 para conferir o cânone.
- `ferramentas/`:
  - `q.py`, `linha.py`, `seqde.py`, `wq.py`: busca e leitura nas fontes;
  - `confere_sug.py`, `item.py`, `ver.sh`, `errata.py`: checagem automática por item;
  - `difpares.py`: confere que o PT e o EN mudam a mesma coisa;
  - `sobrepoe.py`, `pares_sobrepostos.py`: sobreposições;
  - `dados.py`: probabilidades;
  - `pdf_semarte.py`: PDF;
  - `estat.py`: médias, mínimos e comparação;
  - `citas.py`, `grava.py`: herdadas da rodada 1.
