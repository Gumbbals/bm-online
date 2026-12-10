# Correções do lote H_V2 (Volume II, rodada 3, 64 itens)

Todas as sugestões estão no formato `PT: … / EN: …`, com a frase atual inteira entre “ ” e a frase nova inteira, linha exata em `fontes/v2pt.md` e `v2en.md` (e em `rb_*`, `v1*` e `v3*` quando o item muda esses livros). As frases atuais foram tiradas das fontes por script e conferidas com `r2/ferramentas/confere_sug.py`: nenhuma frase atual ficou sem achar, e nenhum EN novo usa he/his/him (E05), salvo as Sequências com gênero imposto pela E05 (Demoníaca da Seq. 7 em diante e Lua e Mãe nas Sequências altas, com "she"). Toda linha que um item troca foi buscada em todos os itens da lista (`livros-1000.jsonl` e `correcoes_J_conflitos.jsonl`); quando outro item troca a mesma frase, o texto novo já traz a mudança dele e o id está em `liga`.

Regras de 10/12 aplicadas a todo o lote:
- **Modificadores (sem foco de conjuração):** nenhum item do lote propõe foco, desconto por Atuação ou Preparo, nem remete a "Focos e modificadores". A V2-0057 passou a valer só para habilidades escritas, porque o efeitos-v2 §3.5 diz que a Lei do Contágio faz a distância não contar só para adivinhação, sonho e comando.
- **Nada inventado:** todo número novo cita a regra de onde sai (tabela de dificuldade do Cap. 5, tabelas de Dano e de Duração, Escalas de Alcance, RB-0047, RB-0049, RB-0072, efeitos-v2 §3.10 e §3.12). Onde a fonte não decide, a sugestão traz a proposta do item e o `motivo_decisao` traz "PERGUNTA AO AUTOR:" com as opções (17 itens, listados no fim).
- **Cânone:** conferido na wiki Fandom (cópias em `r2/wiki_web/` e busca na wiki online pela Firecrawl). Resultado: os nomes da página do Justiciar que a rodada 1 dava como inexistentes existem ("Weapon Proficiency", "Illusory Torture Devices", "Order Proxy", e também "Whip of Pain"); nenhum item deste lote dizia o contrário. A V2-0109 está no lote J.

Dependências com o lote J:
- **V2-0086 × V1-0067:** a V2-0086 foi recusada; a frase de rb_pt:2415 / rb_en:2387 fica com o texto final da V1-0067, e nada no V2 a contradiz.
- **V2-0078 × V2-0065 (l.310):** confirmado. A V2-0078 mantém "Falha Catastrófica" e tem V2-0065 em `liga`; vale o texto da V2-0078, como a V2-0065 já prevê.

Ferramentas: `WebFetch` não abriu a wiki (allowlist e erro do site) e o shell não alcança o domínio da wiki; usei a busca da Firecrawl, que traz trechos da wiki. Nenhuma ferramenta pediu aprovação.

Legenda: **[mérito]** = o conteúdo da correção mudou, não só a forma.

| id | o que mudou | por quê |
|---|---|---|
| V2-0001 | Frases inteiras de l.1279 e 1480 sem a "dificuldade base"; l.774, 1347 e 1531 ficam com V2-0112, V2-0004 e V2-0003; a frase do RB não se repete (está no efeitos-v2 §3.8). | Formato; evitar duas trocas na mesma frase. |
| V2-0011 | Frase inteira PT/EN de l.933. | Formato. |
| V2-0017 | Âncora na l.977; "1 turno sem alocação" virou turno no pacote mais duração pela tabela; PERGUNTA sobre o pacote. | Verificador (c): 0 sucesso em Duração é instantâneo (rb_pt:2750). |
| V2-0022 | Ponto de inserção (rb_pt:3090, rb_en:3062); "alcance" → "jurisdição". | Formato; o Cap. 4 separa alcance de jurisdição. |
| V2-0024 | **[mérito]** Frases inteiras de l.1239 e 1240; sai a explicação "que nascem da Vida e da Beleza". | A origem dos Atributos Sanguíneos não tinha fonte. |
| V2-0027 | Frase inteira de l.1140 e item novo depois de l.1141, PT/EN; wiki citada (Scarlet Scholar; Arrow of the Bloodthirsty). | Formato; cânone. |
| V2-0029 | As cinco trocas com frase atual e nova, PT/EN; EN com "they"; PERGUNTA sobre o +3d da l.1403. | Verificador (e); "atributos dobrados" não tem número. |
| V2-0030 | Linhas exatas da tabela (rb_pt:4888, rb_en:4860); wiki citada. | Formato. |
| V2-0031 | **[mérito]** Item inteiro de rb_pt:3951 / rb_en:3923; sai a perda de atributo e sai o exemplo de Reinette. | A wiki diz que Reinette voltou "in a special state in the Spirit World", não pelo retorno do Espectro. |
| V2-0032 | Frase inteira de l.1310; "maldições transmitidas por Artefatos Selados" → "Defeitos". | X-0010; E05. |
| V2-0034 | Frase inteira de l.1312; PERGUNTA sobre o teto. | Formato; teto sem regra. |
| V2-0035 | Frase inteira de l.1291; 100 m da tabela. | Formato. |
| V2-0036 | **[mérito]** A Habilidade nomeada substitui a assinatura (não somam); EN "Ability"; inserção em rb_pt:2690 / rb_en:2662. | Compatibilidade com RB-0048 e efeitos-v2 §3.4; termo do rb_en. |
| V2-0037 | Frase inteira de l.1379; PERGUNTA sobre os 20 m. | Verificador (e); raio sem regra. |
| V2-0038 | Cinco frases inteiras PT/EN (l.1441, 1442, 1445, 1608, 1609). | Formato; E05. |
| V2-0041 | 18 trocas PT com artigo e concordância, 17 EN com maiúscula; "idioma" ambos; "selagem" na l.1436. | Verificador (e); X-0001 na mesma frase. |
| V2-0042 | **[mérito]** Em vez de cinco linhas, um item novo em Como ler uma Sequência (V2 l.33 e V1 l.21) que arredonda para cima toda "metade dos pontos de Sequência". | Havia 14 ocorrências no V2 (inclusive l.551 e 848) e 15 no V1. |
| V2-0046 | **[mérito]** O limite de uma vez por parada vale também no Adivinho (l.1750); EN "their choice". | Verificador (c, d). |
| V2-0050 | Frase inteira de l.1622. | Formato. |
| V2-0053 | **[mérito]** A faixa de quem resiste acompanha a Sequência do Demônio; PERGUNTA (imunes ou regra única). | A Névoa segue até a Seq. 0. |
| V2-0054 | EN "their advancement ritual" e "the Druid receives". | Verificador (d), E05. |
| V2-0055 | Frase inteira de l.73; EN sem "He". | Formato; E05. |
| V2-0057 | **[mérito]** A exceção vale só para habilidades escritas; âncora em rb_pt:2604 / rb_en:2576. | Regra do autor de 10/12 (efeitos-v2 §3.5, Lei do Contágio). |
| V2-0058 | **[mérito]** O alcance "dentro da mesma cidade" volta à frase; EN "Black Flames"; a defesa por Ocultismo fica. | V2-0057 exige o alcance escrito; V2-0066; cânone ("mystically cutting off"). |
| V2-0059 | Frase inteira de l.109; PERGUNTA sobre o ritmo da Espiritualidade. | Formato; números sem regra. |
| V2-0060 | Frase inteira de rb_pt:3052 / rb_en:3024, com o nome da seção do Cap. 4. | Formato. |
| V2-0061 | **[mérito]** "Alvos de Sequência 2" resistem pela regra única do Cap. 5; a Seq. 1 (l.190) passa a erodir sem resistência; PERGUNTA. | "2 ou inferior" não inclui a Seq. 1; nada de teste novo. |
| V2-0062 | Âncora na l.170 depois da frase da V2-0061; PERGUNTA sobre a volta dos pontos. | Formato; número sem regra. |
| V2-0064 | Frases inteiras de l.162 e 172; a l.172 já traz a mudança da V2-0063. | Mesma frase de dois itens. |
| V2-0068 | Frase inteira de l.90; wiki citada para o espelho preparado. | Formato; cânone. |
| V2-0069 | Frase inteira de l.124; PERGUNTA sobre o efeito do teste. | Formato; números sem regra. |
| V2-0071 | **[mérito]** "Sobem ao degrau 1" → "descem um degrau" na Escada. | No RB, instável já está no degrau 1 ou pior, e a escada se desce (rb_pt:3283, 5736). |
| V2-0073 | **[mérito]** Ritual de efeito (efeitos-v2 §3.12) com o intervalo da faixa de cada meta; dificuldade 6 da tabela, não 8; l.179 com a "Falha Catastrófica" da V2-0065; PERGUNTA (6 ou 8). | Regra 5 da rodada 3; sem dificuldade escrita vale a tabela. |
| V2-0074 | Três frases inteiras com linha; EN sem mudança. | Formato. |
| V2-0077 | Frase inteira de l.227 com o nome da seção do RB; EN sem "he". | Formato; E05. |
| V2-0078 | Frase inteira de l.310 com "Falha Catastrófica"; o 4 vem da tabela (Sequência já passada). | Formato; dependência com V2-0065 confirmada. |
| V2-0080 | **[mérito]** Quatro frases inteiras (inclui l.359); dificuldade 10 → 8; as metas ficam em faixa, como escritas; "problema" com os números da RB-0001. | efeitos-v2 §3.12 manda usar as metas escritas; RB-0072. |
| V2-0081 | **[mérito]** Em vez de apagar, as 14 linhas do Eremita e do Paragon e a do Espectro (l.1323) recebem a frase da V2-0004; o Espectro passa de 3 para 4. | Uma redação só no volume; RB-0049; E05. |
| V2-0082 | Âncora com a frase inteira de l.278. | Formato. |
| V2-0083 | Âncora com a frase inteira de l.280; PERGUNTA sobre os custos. | Formato; custos sem regra. |
| V2-0084 | Frase inteira de l.278. | Formato. |
| V2-0085 | Frases inteiras de l.281 e rótulo "Selagem"; PERGUNTA sobre os 3 sucessos. | Formato; X-0001; número sem regra. |
| V2-0086 | **[mérito]** Recusada; sugestão "sem mudança"; PERGUNTA com as duas saídas. | A regra proposta contradiz rb_pt:2415 na redação da V1-0067; as outras saídas mexem em texto que a E06, a E12 e a V2-0105 mantêm. |
| V2-0087 | **[mérito]** "Difusão média" → "segredos públicos", com o mesmo "menos 1 em vez de nada"; sai o -2 inventado. | "Em vez de nada" só cabe no segredo público (l.317). |
| V2-0088 | Frase inteira de l.357; "idioma" PT. | O EN já diz "the target". |
| V2-0089 | Frases inteiras de l.357 e 537; "abaixo da Sequência 4" → "que não cumpra a exigência do Conhecimento perigoso". | Mantém a exceção do Mentor (rb_pt:1848). |
| V2-0092 | Frase inteira de l.321 e 497 com o título da seção do RB. | Formato. |
| V2-0093 | Entra a chuva de meteoros da l.476; a l.479 tem o mesmo texto da V2-0103. | Todas as ocorrências; mesma frase de dois itens. |
| V2-0094 | Frase inteira de l.461; PERGUNTA sobre a fórmula. | Formato; número sem regra. |
| V2-0095 | Âncora PT/EN da l.487. | Verificador (e). |
| V2-0096 | Frase inteira de l.456 e a célula do V3 (v3pt/v3en:422); PERGUNTA sobre o "descanso longo". | Todas as ocorrências; separação das parcelas sem regra. |
| V2-0098 | Frase inteira de l.474; o +3 é o da RB-0047; PERGUNTA sobre o custo. | Formato; custo sem regra. |
| V2-0099 | Frase inteira de l.558 (Autoridade da Educação da Seq. 1, l.368). | Formato. |
| V2-0100 | Frase inteira de l.571. | Formato. |
| V2-0101 | **[mérito]** Três trocas (l.405 duas, l.424); Misticismo raso = "para saber e reconhecer, nunca para ação mística". | Verificador (c, e); rb_pt:540. |
| V2-0102 | Frase inteira de l.505. | Formato. |
| V2-0103 | **[mérito]** A resistência é a regra única do Cap. 5 (Determinação máxima efetiva contra os pontos de Sequência, efeitos-v2 §3.10, E17); três frases inteiras. | Sem número novo; l.479 junto com a V2-0093. |
| V2-0107 | Frase inteira de l.649; o 4 vem de rb_pt:2660. | Formato. |
| V2-0112 | Frase exata de l.774 PT/EN. | Formato. |
| V2-0113 | Frase inteira de l.787; PERGUNTA sobre a meta. | Verificador (e); meta sem regra. |
| V2-0114 | Frase inteira de l.783; wiki registra o Whip of Pain. | Formato. |
| V2-0116 | Frases inteiras de l.834 e 845; o teto de 1 cena é a menor linha da tabela que cobre os 15 minutos do cânone. | Formato. |
| V2-0117 | Frase inteira de l.854; o EN mantém "entire". | Verificador (e). |
| V2-0119 | Rótulos e frase exatos de l.794 e 812. | Formato. |

## O que fica para o autor (PERGUNTA AO AUTOR no `motivo_decisao`)
V2-0017 (turno no pacote), V2-0029 (só a l.1403, "atributos dobrados"), V2-0034 (teto dos cadáveres), V2-0037 (raio de 20 m), V2-0053 (imunes ou regra única), V2-0059 (Espiritualidade do Casulo), V2-0061 (resistência na Seq. 2), V2-0062 (volta dos pontos efetivos), V2-0069 (efeito do teste da Doença), V2-0073 (dificuldade 6 ou 8), V2-0083 (custos do Arsenal), V2-0085 (3 sucessos), V2-0086 (recusada: subir tetos ou declarar Incremento), V2-0094 (fórmula do recuo), V2-0096 (separação das parcelas), V2-0098 (custo do Cálculo Celeste), V2-0113 (meta do Interrogatório).
