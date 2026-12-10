# ESTADO 2.0

- **Atualizado:** 09/12/2026
- **Etapa atual:** 5 concluída e 6 em andamento. Etapa 3 com 506 itens (491 de leitura + 13 VIS + 2 da montagem das amostras) (sem cota, decisão do autor de 09/12); Etapa 4 pronta em `efeitos-v2.md`; questões abertas em `questoes-abertas.md`.
- **Contagem:** ver `python3 scripts/add.py stats`.
- **Estado de máquina:** `estado.json` (IDs dos Docs, pastas, contagens).
- **Feito em 09/12 (tarde):** inventário visual da 1.2 (13 itens VIS), plano de arte com 202 lugares (`plano_de_arte.csv`), `visual-v2.md`, motor de amostras (`motor/`) e os 8 spreads (`amostras/`, fora do git), mandados ao autor como prévia.
- **Em andamento:** auditor independente das amostras (`amostras/auditoria/`) e verificador da Etapa 6 (`verificacao/`). Planilha do Portão 1 criada vazia: https://claude.ai/artifact/GyxJxc7Rm1YNqF62Q9LE3d (preencher depois do verificador).
- **Próximas fases:** Portão 1; depois Etapa 7 = GUIA Fases 1 e 4 a 7.
- **Caminho de download (Fase 0, 09/12):**
  - Firecrawl `formats:["file"]`: recusa imagem (só documento). Shell do ambiente: bloqueado pela lista de sites (não insistir). `fetch`/canvas/âncora pelo navegador: o arquivo não chega.
  - **Funciona:** abrir no Chrome do autor (Claude in Chrome) uma URL que o servidor entrega como download (ex.: `drive.google.com/uc?export=download&id=…`); o arquivo cai em `C:\Users\Usuário\Downloads` e entra no ambiente com `device_stage_files`. Testado com o Volume IV PT 1.2 (17,9 MB, completo: `pdf12/V4_PT.pdf`, md5 9757687f…).
  - **Pendente:** o Chrome do autor pergunta onde salvar cada arquivo; os downloads ficam "Não confirmado" até alguém responder. Pedido ao autor (09/12) para desligar "Perguntar onde salvar" durante a coleta das ~200 artes. Teste da imagem `OC22_Staff_of_the_Stars.png` refeito quando ele responder.
  - Envio de ~20 MB ao Drive: não testado ainda. O conector só sobe arquivo dentro da chamada (base64), o que não serve para 20 MB; o caminho previsto é gravar o PDF na pasta Downloads do autor e subir pela página do Drive no Chrome (Etapa 7).
  - Artes já no computador do autor: `Downloads\B&M Artes` (aberturas 1.2, 1800 px) e `Downloads\B&M Artes - para enviar` (Cenas, Locais, Personagens; várias de 4.000 a 7.500 px). Servem às amostras e ao plano de arte.
  - Conector do Drive baixa imagens da pasta de artes do projeto (< 10 MB): testado com "Cap 1388 - Klein como o verdadeiro Tolo.jpg" (4096×2321).
- **Baseline dos manuscritos (09/12, 16:46 UTC):** Markdown dos 10 em `fontes/*.md`; HTML de 8 em `fontes/html/` (V1–V4, PT e EN). Livro de Regras PT e EN: o Drive recusa a exportação HTML ("File too large for export"); pegar pelo Chrome (`/export?format=html`, vem em .zip) quando o download estiver liberado.
- **Decisões:** `decisoes_2.0.md`.


## Pausa de 09/12/2026, 14:30 (retomada programada para 18:11, horário de Brasília)

**Amostras, rodada 3 (em andamento).** A auditoria r2 deu 1 = 95, 2 = 80, 3 = 92, 4 = 90, 5 = 68, 7 = 94, 9 = 94 e 10 = 95. Os defeitos estão em `amostras/auditoria/defeitos_r2.tsv` e `rubrica_r2.md`.

Já feito nesta rodada:
- Artes trocadas por oficiais do acervo `LOM/` do computador do autor; o índice está em `arte/lom_indice.json`, e 53 das 202 escolhas do plano já estão lá.
  - Mausoléu (Yuewen, oficial).
  - Abertura do Cap. 5: capa do vol. 8 da edição taiwanesa (RB-026).
  - Criando Efeitos: key visual do ep. 3.
  - Tolo: Official Crop (V1-002).
  - A capa continua com a pintura de OSOT, creditada a ele (Weibo @Osot, weibo.com/u/6451743068), com a assinatura visível.
  - A cartomante e o Klein de fã saíram.
  - Créditos reescritos, com o arquivo de origem na wiki.
- Paginador:
  - Corrigido o charRect, que pegava o retângulo vazio na fronteira de linha e apagava hífens usados: era a causa das linhas frouxas.
  - Justificação por parágrafo com faixa de espaçamento.
  - Títulos medidos pela mancha.
  - Nome de habilidade segue nome + etiquetas + 3 linhas.
  - Justificação vertical leve e limpeza de hífens em tudo.
- Composição:
  - O Na Mesa do Vidente foi para depois de Focos.
  - Favor e Herdada entraram no fluxo, com citação de fecho na p. 47.
  - A ficha da Pena fecha com selo, citação e fonte no pé.
  - A capa tem o título abaixo da assinatura.
- Medidas próprias com os scripts do auditor:
  - 0 linhas acima de 0,65 em e 4 acima de 0,50 em; mediana 0,280.
  - Todas as colunas com 89% ou mais de ocupação e desequilíbrio de no máximo 10 mm.
  - Nenhum H2 ou H3 no último quarto.
- `textos_novos_pt.md` e `visual-v2.md` §5 e §6 atualizados; o X-0018 está registrado como texto do Cap. 1 do Livro de Regras.

Falta:
1. Ligar a capitular em SVG. `capitular_svg()` já está em `motor/amostras.py` e o CSS `.capitular-svg` e `.cap-oculta` já está em `estilo.css`. Falta trocar o `::first-letter` nos dois `lede cap` e conferir que `search_for("Efeito Beyonder é")` acha.
2. Gerar de novo, olhar os 8 spreads e mandar um auditor novo fazer a rodada 3 (as amostras atuais têm novo md5).
3. Registrar no plano: RB-001 com a capa de OSOT, a decidir no Portão 1; RB-027 com o KV3, que conflita com RB-019. Pôr isso em `questoes-abertas.md`, "Visual e coleção".

**Corretores.** Terminaram A (RB 1ª metade: 37 itens, 0 recusados), B (RB 2ª metade: 38, 0 recusados) e erratas (29). C (V1), D (V2) e E (V3, V4 e vários) ainda rodavam na pausa. Depois deles:
- juntar `verificacao/correcoes_*.jsonl` em `livros-1000.jsonl` e `correcoes_erratas.jsonl` em `erratas.jsonl`;
- abrir itens para "selamento" (rb_pt:3048 "Autoridade do Selamento"; v1pt:239 "Selamento Conceitual") e para "Willpower" no EN (RB-0042);
- respeitar a ordem RB-0072 antes de RB-0126;
- verificar de novo, numa amostra nova, até todos os critérios chegarem a 95.

**efeitos-v2.md.** Os exemplos 2, 4, 6, 9, 10 e 14 e o Anexo A já estão corrigidos. Falta o EN da §3 e uma nova checagem do verificador.

Depois: planilha do Portão 1 (artefato GyxJxc7Rm1YNqF62Q9LE3d) e a mensagem única do Portão 1.


## 10/12/2026: efeitos refeitos a partir de LotM (pedido do autor)
O autor pediu que os domínios não fossem Mago ao pé da letra:
- um Beyonder não conjura efeito de outro Caminho;
- não faz sentido um objeto ajudar a conjurar.

O que mudou no `efeitos-v2.md`:
- **§1 e §2:** agora explicam os princípios de LotM e a raiz de cada regra no cânone.
- **Mago:** foi para o Anexo B, com a lista do que ficou de fora.
- **Domínios:** a §3.2 passou a "Domínios e patamares". Os domínios são só os do próprio Caminho, e a Escada de Verbos virou Escada dos Patamares.
- **Pergunta 3 da §3.3:** domínio de outro Caminho não existe.
- **Focos:** saiu o foco Instrumento do Caminho. O Preparo ficou sem objetos, e a Ligação mística ficou como elo com o alvo.
- **§3.7:** saiu o domínio emprestado e entrou "Só o próprio Caminho". Artefato, Dádiva, Quimera, ritual com entidade e Permutabilidade valem como estão escritos.
- **§3.4:** saiu o item de assinatura do domínio emprestado.
- **Exemplo 9:** a semente-instrumento virou 1 ponto de Espiritualidade, com os mesmos dados e a mesma dificuldade.
- **Resto do documento:** ficha, construtor, vocabulário e EN foram atualizados.

Nas amostras, as pp. 88 e 89 receberam o mesmo texto. A arte do topo da p. 88 ficou mais baixa (58 mm) para o fluxo fechar sem buraco, e o paginador passou a levar o parágrafo que termina em dois-pontos junto com a tabela que ele apresenta.

A Quimera do Volume IV ficou como questão aberta.

Os verificadores (lista, efeitos) e o auditor r3 tinham parado sem terminar, e foram relançados depois desta mudança.

## 10/12/2026, tarde: rodada 3 das revisões e correções
Os três revisores independentes terminaram.

**Amostras (auditoria r3).** As notas ficaram entre 86 e 99. Todos os 20 defeitos foram tratados. PDF novo: md5 `0f7beb002db27cd16fa13fd0db3bcd0a`.
- **Pp. 88–89:**
  - as frases da §3.3 e da §3.5 que faltavam voltaram;
  - a composição saiu de uma busca entre 60 arranjos: tabelas largas no pé, nenhum título no último quarto e vão de coluna abaixo de 4 mm.
- **Colunas:** os pés ficaram iguais nas pp. 47 e 86.
- **Capitular:** passou a ter 3 linhas.
- **Arte do Tolo:** a borda serrilhada foi tratada.
- **Capa taiwanesa:** o recorte ficou sem o letreiro.
- **Créditos:** agora têm editora, ilustrador e origem; o link de OSOT foi corrigido; os dois critérios de reconhecimento de OSOT estão documentados.
- **Registros:** `arte/artes_2.0.csv` foi criado, e os textos novos foram registrados.
- **Imagens:** os PNG em alta foram refeitos.

**Efeitos (verificador r2).** As notas foram 80, 90, 70, 70, 75 e 75. As contas estavam todas certas. Foram aplicadas as correções C1, C2, C4, C5, C6, C9, C10, C11, C12, C13, C14 e C15, mais as erratas E10 e E17:
- **§3.3:** a pergunta do domínio virou a primeira, como trava;
- **Ricochete:** passou a ser medido pela distância entre Sequências;
- **Ritual de efeito:** o teto de rolagens passou a ser a reserva de Espiritualidade, o que tira o teto copiado de Mago;
- **Referências internas:** saíram do texto de livro;
- **Exemplos:** os Ex. 1, 2, 5, 7, 9, 11, 12, 13 e 14 foram corrigidos e as probabilidades recalculadas.

Ficam pendentes as erratas E09 e E19, que esperam o corretor K.

As mudanças fora do Cap. 5 viraram itens novos da lista:
- X-0019: o ritual do Cap. 6;
- X-0020: a Similaridade;
- X-0021: o Anel de Lilith;
- X-0022: o Golpe Quimérico.

**Lista (verificador r2).** 63 sugestões e 8 erratas ficaram abaixo de 95. Seis corretores estão trabalhando:
- F, G, H e I: os 237 itens nunca reescritos;
- J: os conflitos entre itens;
- K: as erratas.

Os lotes estão em `verificacao/lotes_correcao_r3.json`. Depois vêm a junção, uma amostra nova e o verificador da rodada 3.

## 10/12/2026, 12h11: sem foco de conjuração (pedido do autor)
O autor lembrou que não existe "foco de conjuração" em LotM.
- **§3.5:** virou "Modificadores", com três reduções: a Espiritualidade investida, a Lei da Similaridade (imitação fiel do alvo) e as reduções escritas. A Lei do Contágio só faz a distância não contar.
- **Atuação e Preparo:** saíram como redutores. O Método de Atuação ficou no seu papel de cânone: digerir a poção.
- **Exemplos:** os Ex. 1, 2, 4, 6, 7, 11 e 13 foram refeitos, com as chances recalculadas (os dados continuam os mesmos):
  - o Ex. 1 ganhou a mecha de cabelo (Contágio) e 1 ponto de Espiritualidade;
  - no Ex. 6, a Falha Catastrófica passou a 9,0%.
- **X-0020:** foi ajustado.
- **Erratas:** a E09 (box do Furto) e a E19 (custo escrito) foram coladas na §3.8, já com "Modificadores".
- **Amostras:** a auditoria r4 foi parada para não auditar texto velho, e a composição das pp. 88–89 está sendo refeita.

## 10/12/2026, fim da tarde: rodada 3 aplicada, rodada final das verificações
Pedidos do autor que valem daqui em diante:
- 13h30: nunca inventar nada e manter-se fiel ao cânone; corrigir erros e interpretações, sempre pesquisando em fontes, sem recomeçar nem abrir processo novo.
- 13h32: parar quando o limite semanal chegar a 95%. Só o autor vê esse número (Configurações › Uso); ele avisa, ou aparece aviso de limite. Ao aviso: parar na hora, registrar aqui, commit e push.

**Corretores.** Os sete lotes terminaram:

| Lote | Livro | Corrigidos | Recusados | Perguntas ao autor |
|---|---|---|---|---|
| F | RB | 60 | 2 | 4 |
| G | V1 | 58 | 0 | 9 |
| H | V2 | 63 | 1 | 17 |
| I | V3, V4, X | 50 | 3 | 10 |
| J | conflitos | 40 pares | — | 3 |
| K | erratas | — | — | — |
| L | efeitos | — | — | — |

- No lote K, a E13 e a E14 viraram propostas para o Portão 1.
- O `juntar_correcoes.py` juntou tudo: `livros-1000.jsonl` tem 511 itens (506 corrigidos, X-0019 a X-0023 novos) e `erratas.jsonl` tem 29.

**Efeitos (verificador r3).** Notas: 88, 90, 82, 84, 88 e 86. As correções C1 a C9 foram aplicadas:
- **§3.5:** a imitação fiel do alvo é a única exceção à regra de que nenhum objeto ajuda, e só liga o efeito àquele alvo. As ferramentas de adivinhação e de ritual ficam no Cap. 6. O Contágio pode baixar a dificuldade só quando a habilidade escrita diz isso (Infusão de Sonhos), e tem as penalidades de intermédio.
- **§3.4:** a assinatura entra só como dados. Incremento, Arquétipo e dados dados a Atuação não entram no Teste de Sequência.
- **§3.7, poder copiado ou tomado** (Registro, Imitação, Sifonamento): vale como a habilidade de cópia diz, sem variação e sem improviso.
- **§3.7, Quimera:** a Quimera feita só de Dádivas segue o Receptor.
- **§3.7, poder de outro ser:** o poder de outro ser que age sobre o personagem vale como o próprio texto diz, dentro do teto de −3.
- **Outros pontos:** §5.2 com os números certos, Anexo A sem ID, §8.4 e §8.5, §1.4 e B.3.
- **X-0023 (Desempenho de Palco):** o −1 vira "um degrau abaixo na Manifestação" (proposta para o Portão 1). O X-0020 ficou sem resto de foco, e a E10 EN ficou igual ao documento.
- **Paginador:** passou a cortar antes de palavra hifenizada que atravessa a virada da coluna, o que fazia sair uma terceira coluna. O `emplumar` age a partir de 4 mm de vão, e a última linha de um parágrafo partido sai justificada.

**Amostras (auditoria r4).** Notas: 99, 94, 99, 99, 99, 97, 100 e 98. A Composição ficou em 94 por causa do colofão da p. 257. Foi corrigido:
- **Colofão:** voltou para dentro da mancha.
- **Pp. 88–89:** a §3 está fechada. A seção Modificadores continua na p. 90, e o Na Mesa vai junto.
- **Referência Rápida:** "duas ou mais acima"; o item 4 passou a citar as reduções escritas.
- **Tolo:** recorte a partir de y 350, com pluma só na lateral do encosto.
- **Nomes em chinês:** viraram TrueType, com um subconjunto da Noto Serif CJK TC, BM Serif CJK TC, OFL.
- **Remissões:** "(ver Ritual de efeito)".
- **Registro:** atualizado.

**Efeitos (verificador r4 e r5).** A r4 deu 90 a 93: a abertura da §3.5 dizia "a única exceção", o que contradizia a Infusão de Sonhos e os componentes do Bruxo. Corrigido com o texto do verificador (A1, B1 a B4), depois de conferir o Bruxo na wiki (Hermit Pathway/Abilities) e no v2pt:260. **A r5 deu 95 nos seis critérios, sem defeito A.** Notas em `verificacao/r3/notas_efeitos_r5.md`.

**Amostras (auditoria r5 e r6).** **Todos os critérios em 99 ou 100 na r6.** Restam três notas baixas: o ar desigual acima da Tabela 5.1 (aceito com registro), "Corpo Etérico" (Portão 1) e o hífen do corte, já corrigido. O PDF final é o de md5 `805f8d05dc99de9a66820f1e85f6824f`; ele saiu depois da r6 e só muda o caractere do hífen em "compo-" (fól. 89). Os 8 `spread_N_hd.png` são desse PDF.

## Ponto de retomada (10/12/2026, 14h27: trabalho parado a pedido do autor)
O modelo da sessão mudou para o Fable 5.2 às 14h18. Antes de seguir, foi feita uma inspeção do que a sessão produziu:
- árvore do git limpa e sincronizada com `origin/main`;
- todos os `.jsonl` válidos, sem id repetido em `livros-1000.jsonl` e `erratas.jsonl`;
- §3 PT e §3-EN com os mesmos números nas 13 seções;
- nenhum resto de "foco", "a única exceção", "vizinhos" ou termo proibido no `efeitos-v2.md` e no `amostras.py`;
- contas do §5.2 refeitas (Falha Catastrófica a 0,61–0,78 com −1; 0,34–0,59 com −2; 0,18–0,42 com −3) e investimento máximo 1 ou 2 nas Sequências 9 e 8, pela tabela de Espiritualidade (rb_pt:2497–2498);
- mudanças do `paginador.js` relidas linha a linha (corte no hífen opcional, par U+00AD + U+2010, última linha justificada, `emplumar` de 4 e 8 mm, justificação das partes fixas antes dos fluxos);
- `scripts/planilha_portao1.py` roda e gera `verificacao/portao1.xlsx` com 511 sugestões e 29 erratas.

**O que já passou (≥ 95 em tudo):** amostras (r6) e efeitos (r5).

**O que falta para o Portão 1:**
1. **Verificador da lista, rodada 3** (agente `ab67f8ced5b80de84`, retomável por SendMessage). **Parado às 14h27, a pedido do autor, antes de terminar.** O que ele deixou:
   - `verificacao/r3/notas_sugestoes_r3_parcial.tsv`: as 100 sugestões da amostra já com nota (colunas: id, a, b, c, d, e, defeito, correção), sem cabeçalho. Médias: a 99,8; b 100; c 98,7; d 99,3; e 99,9. Ele ainda revisava as notas quando parou (estava no RB-0068), então a retomada deve confirmar o arquivo.
   - **16 itens abaixo de 95:** RB-0038, RB-0057, RB-0068, RB-0131, V1-0016, V1-0036, V1-0061, V1-0073, V1-0125, V2-0006, V2-0039, V2-0065, V4-0045, X-0010, X-0020 e X-0023. O defeito e a correção de cada um estão no arquivo.
   - **Falta:** as 29 erratas (não há notas gravadas) e o `relatorio_r3.md`.
   - **Para retomar:** mandar ao agente "continue a rodada 3 de onde parou: confirme as notas das sugestões, avalie as 29 erratas e grave os três arquivos". Se o agente não responder, as notas parciais bastam para corrigir os 16 itens; as erratas pedem um revisor independente. Entrega em `verificacao/r3/`: `relatorio_r3.md`, `notas_sugestoes_r3.tsv`, `notas_erratas_r3.tsv`. Amostra: `verificacao/amostra_r3.jsonl`.
2. Corrigir cada item abaixo de 95 com o texto pronto do verificador: gravar a linha corrigida no fim do lote do livro (`verificacao/correcoes_[F-L]_*.jsonl`; a última linha de cada id vale) ou em `correcoes_erratas_r3.jsonl`, rodar `scripts/juntar_correcoes.py` e pedir a confirmação ao mesmo agente.
3. Rodar `scripts/planilha_portao1.py` e importar o `portao1.xlsx` na planilha artefato `GyxJxc7Rm1YNqF62Q9LE3d` (Claude Docs, importFile).
4. Mandar **uma única** mensagem do Portão 1 ao autor, com um .txt, e **parar**. Conteúdo: link do estudo (https://claude.ai/artifact/B3pNyAgvkmZnKCkmTsRyMn), planilha, decisões das erratas, resumo dos efeitos, 8 spreads, plano de arte, contagens, as 30 principais, padrões e todas as perguntas ao autor.

**Perguntas ao autor já reunidas** (50 itens da lista trazem "PERGUNTA AO AUTOR" ou pedem o Portão 1 no campo `motivo_decisao`; buscar por esse texto em `livros-1000.jsonl`), mais:
- efeitos-v2 §8.5: Similaridade com retrato ou boneca, Anel de Lilith (X-0021), Desempenho de Palco (X-0023), Receptor sem improviso, Quimera;
- E13 e E14 (propostas);
- capa de OSOT; partes da alma (RB × wiki); "Corpo Etérico" (X-0018); RB-027 × RB-019;
- o resto em `questoes-abertas.md`.

**Regras que continuam valendo:** as do `PROMPT.md` e os pedidos de 10/12 acima (LotM primeiro, sem foco, nunca inventar, parar no aviso de 95% do limite semanal). Nenhum processo novo: só retomar os revisores existentes.
