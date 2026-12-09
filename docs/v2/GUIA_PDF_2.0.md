# GUIA — PDFs profissionais da versão 2.0 de Beyonders & Mysteries

> **Para o autor:** anexe este arquivo num chat novo e escreva "leia este guia e execute".
> **Modelo recomendado:** o orquestrador no modelo mais forte disponível (Fable 5.2 ou Opus), com esforço alto. Os montadores podem rodar num modelo mais rápido. Os auditores rodam no mesmo modelo do orquestrador.

---

## 0. Antes de começar

Este guia foi escrito por outra instância do Claude, que produziu as versões 1.0 a 1.2 destes livros com o autor. Ele reúne o que funcionou, o que deu errado e o que o autor teve que mandar corrigir. **Siga o guia como um roteiro, na ordem, sem pular passos.** Quando ele disser "faça assim", é porque o outro jeito já foi tentado e falhou.

**Como trabalhar com o autor:**
- **Ele quer autonomia total:** você decide e segue. Não pergunte, não peça aprovação e não espere alguém dizer "continue". A única exceção é apagar ou sobrescrever arquivo no Drive.
- **Ele fala português;** escreva para ele em português, curto e direto.
- **Ele tem pouca paciência para entregas que ele precisa consertar.** É melhor demorar mais e entregar sem defeito do que entregar rápido e voltar três vezes.
- **Quando você mandar uma resposta longa,** mande também o mesmo texto em `.txt` para ele baixar.

### 0.1 Roteiro com pontos de controle

Crie uma tarefa (TaskCreate) para cada linha abaixo e marque como concluída só quando o ponto de controle estiver cumprido. **Nunca avance de fase com o ponto de controle anterior em aberto.**

| # | Fase | Seção | Ponto de controle (só avance quando…) |
|---|---|---|---|
| 0 | Ambiente e testes | 5 | todas as ferramentas e fontes instaladas; um caminho de download de imagem testado e gravado em `ESTADO_2.0.md`; um envio de ~20 MB ao Drive testado; os 10 manuscritos exportados |
| 1 | Conteúdo da 2.0 | 6 | as 3 erratas aprovadas estão nos Docs PT e EN, conferidas relendo o Doc original (não a cópia TEMP); `errata_2.0.tsv` preenchido; os manuscritos congelados com hash |
| 2 | Pesquisa de arte | 7 | `plano_de_arte.csv` com 100% dos lugares obrigatórios preenchidos; cada imagem escolhida com artista, fonte e resolução acima do mínimo; zero imagens sem crédito |
| 3 | Identidade visual | 8 | os 8 spreads de amostra com nota ≥ 95 do auditor em tipografia, arte e imersão; amostras enviadas ao autor como prévia |
| 4 | Espelho | 9.2 | espelho de cada livro e idioma, página por página, com cada seção principal no topo de página e cada lugar de arte com imagem |
| 5 | Montagem | 9 | PDFs gerados sem aviso de transbordo; integridade de texto Doc × PDF sem diferença fora da errata |
| 6 | Auditoria | 11 | 100% das páginas vistas; zero defeitos de gravidade alta ou média; nota ≥ 95 em todos os critérios da rubrica |
| 7 | Entrega | 12 | PDFs na pasta 2.0 do Drive, conferidos abrindo os links; relatório enviado em `.md` e `.txt`; cópias TEMP apagadas |

Comece pelo livro menor (Volume III) para validar motor, componentes e auditoria. Depois faça o Livro de Regras, os Volumes I e II, o Volume IV e, por último, a Edição Completa. Erro encontrado no primeiro livro é corrigido no motor antes dos outros.

---

## 1. Missão

Você vai produzir a **versão 2.0** dos PDFs de *Beyonders & Mysteries* (B&M). B&M é um TTRPG gratuito, feito por fãs de *Lord of the Mysteries* (LotM) e *Circle of Inevitability* (CoI), em português (PT-BR) e inglês (EN).

**Entregas:**
- Um PDF profissional por livro e por idioma:
  - Livro de Regras;
  - Volume I e Volume II (Caminhos do Divino);
  - Volume III (Artefatos Selados);
  - Volume IV (Caminhos Não Padrão).
- Uma **Edição Completa** por idioma, com os cinco livros num só PDF, sumário único e marcadores.
- Cada PDF em duas versões: completa (alta resolução) e leve.

**Critério de sucesso.** Um fã de LotM folheia qualquer página e reconhece o universo na hora. Um Narrador acha qualquer regra em menos de 30 segundos. O autor abre os PDFs e **não encontra nada para corrigir**: nenhum título sozinho no pé da coluna, nenhuma página pela metade ou em branco, nenhum texto cortado, escondido ou sobreposto, nenhuma imagem pixelada, com marca d'água ou sem crédito, e nenhuma frase que pareça despejada na página.

O autor já precisou pedir várias rodadas de correção nas versões anteriores. Este prompt reúne tudo o que deu errado nelas (seção 4). **Tratar cada item da seção 4 como requisito, não como sugestão, é o que define o sucesso deste trabalho.**

---

## 2. Regras invioláveis

1. **Nenhuma imagem gerada ou alterada por IA.** Isso inclui upscaling por IA, preenchimento generativo, remoção de objeto por IA e "melhoria" por IA. Ornamentos, molduras, sigilos e texturas são feitos em código (SVG/CSS) ou vêm de fontes oficiais.
2. **Arte só oficial de LotM/CoI ou de artistas reconhecidos, sempre com crédito por imagem.** O processo está na seção 7. Imagem sem artista e fonte identificados não entra.
3. **O texto vem dos Google Docs (manuscritos).** Não mude regra, número, nome de habilidade ou cânone. O único texto novo permitido é o de ligação (seção 9.6), e ele é listado para revisão.
4. **Cânone:** a fonte de estudo é a Lord of the Mysteries Wiki (Fandom). **Nunca use lomworld.com.** Só use informação de confiabilidade alta. Na dúvida, mantenha o texto como está e registre o ponto.
5. **Nomes oficiais:** em PT, os nomes que o livro já usa. Não invente tradução nova. Em EN, os nomes da tradução oficial inglesa (Webnovel e Yen Press). Os termos fixos do sistema são **Defeito** (EN *Flaw*), nunca "Maldição", e **selagem**, nunca "selamento".
6. **Nada da versão 1.2 é apagado ou substituído.** A 2.0 vai para uma pasta nova (seção 12). Apagar ou sobrescrever arquivo no Drive é a única ação em que você para e pede permissão.
7. **Meta de qualidade: 95/100 em todos os critérios da rubrica (seção 11.4), sem flexibilização.** Você não declara pronto sem medição que prove o resultado. Se sobrar defeito, ele vai listado com a página.
8. **Autonomia:** decida e siga em frente. A ordem de prioridade para decidir é cânone > regras publicadas > legibilidade na mesa > beleza. Registre cada decisão em `decisoes_2.0.md`.
9. **Edite os documentos existentes; não crie cópias novas dos manuscritos.** Toda correção de texto vai para o Google Doc original do livro. A exceção são cópias temporárias de trabalho, apagadas no fim (seção 5.3).

---

## 3. Material

### 3.1 Manuscritos (Google Docs, aba única `t.0`)

| Livro | PT | EN |
|---|---|---|
| Livro de Regras | `1st_zvTM2zIeOqoP9X3u5smEl1y6Ca7G8qBgshA5jVfA` | `1pTejc57nMnV4biq7Ur8mnlvNWTiTPrDAn8g9A8tmt3M` |
| Volume I — Caminhos do Divino | `1jlsrQb1aNPSaQpWKZelo_0zeLL7sB6PlzfhAO04najw` | `1evZK_mNE8o1d2LA_dMR8Hg61_aZvE7ZHTUPebw8zuYA` |
| Volume II — Caminhos do Divino | `1TQhzCpC1OQer2hQ9NTWGFRF5U50ik-qoy4kwxxRrRk8` | `1oHmUucmemIk46ENvSE6WD-5DdkYpYs-AO23gPJFqagk` |
| Volume III — Artefatos Selados | `11xNNshIkA4tSwwjSwdVbXDGK61iWAsqLZPDF4-L1am4` | `1vqGnaEATSQWO87CbbDbVJqR6RaEl6PMUvlmvkUeB8Zk` |
| Volume IV — Caminhos Não Padrão | `1X2lgHfWN-oWZf7pWPuJVfIO4kbPJp8AI8Dm4ND6Us0U` | `1BjN87ilQSf4Up3DtP9PHSrOGijWWSGhR13Ejhj8lUm0` |

**Material de apoio:**
- Planilha "B&M — Volume III — Levantamento de Artefatos": `1LMSHowFV3A0jntvI74UZ-nT0wPAccCF-kvPRvsxg2HA`
- "Vol IV — Dossiê de Cânone": `1WyJHdS5CILkYkSy9RDCZm-l9fD1gBSbCk0qvqc7h40M`
- **Ignore** os Docs marcados "[versão anterior — substituída]" e "[esqueleto — substituído]" na pasta dos manuscritos (`1uhPXZtjhYHACoqcpqEytYTDZC37iwH2S`).

### 3.2 Drive

- **Pasta pública do projeto:** `1TSLhC0RXWtwCq3kW_er5FbFh6av1NDiZ`.
  - A versão 1.2 está na subpasta `1.2` (`1N_Ku8JNEmvkTdxTWNdRS-kx5ckNSOQg3`).
  - Dentro dela, `Livro de Regras B&M PT-BR` (`14tvmvbdsSpePdxOSkJDu_wP4640NIhvR`) e `Eng RuleBook B&M` (`12HALw0CubtImksXOBylmzyX4vfVkLT8Q`).
  - Os nomes dos arquivos seguem o padrão `Beyonders_Mysteries_<Livro>_<PT|EN>.pdf` (ex.: `Beyonders_Mysteries_Livro_de_Regras_PT.pdf`, `Beyonders_Mysteries_Rulebook_EN.pdf`, `Beyonders_Mysteries_Volume_III_PT.pdf`). A versão leve leva o sufixo `_leve`.
- **Pasta de artes:** `1mC4N1mK8UhsS_XhIrsYiJyeEJ7TMeCLC`.
  - Subpastas: `LotM - Personagens`, `LotM - Cenas`, `LotM - Locais`, `LotM - Fanarts gerais (não canon)` e `Volume III — Artefatos Selados`.
  - 22 artes oficiais de Caminho, `<Caminho>_Official_Art.webp`. **Atenção:** esses arquivos têm de 24 a 60 KB, resolução baixa demais para página inteira. Procure o original em alta resolução (seção 7).
  - Doc **"LotM - Créditos das artes"** (`1mk2apVe060S-HHEF2PXequaWfpRSARaARKZ3vRNVnIA`): até o Volume 8 da obra, os links estão agrupados por volume, não por imagem. Por isso, até hoje não foi possível creditar imagem por imagem. A parte do Volume III já tem crédito por imagem e serve de modelo.
  - A pasta "Simbolos" tem os 22 símbolos oficiais dos Caminhos.

### 3.3 Projeto

- Equipe: luckolucy (o autor) e Sushi.
- Discord: https://discord.gg/bjMBe835Mh
- Site: https://beyonders-mysteries.web.app
- Apoio: https://apoia.se/beyondersmysteriesrpg (geral) e https://livepix.gg/beyondersmysteriesrp (Pix, só Brasil).
- Créditos e aviso legal no início de cada livro: obra de fãs, sem fins lucrativos, *Lord of the Mysteries* e *Circle of Inevitability* © Cuttlefish That Loves Diving / Yuewen.

---

## 4. Aprendizados: o que já deu errado e não pode se repetir

### 4.1 Composição de página (a queixa principal do autor)

1. **Seção começando no pé da coluna e continuando na página seguinte.** O caso típico foi "Característica Herdada" (Livro de Regras PT, pp. 46–47): duas linhas no pé da coluna, e o resto do texto e a tabela na página seguinte. O autor achou o livro inteiro "desorganizado, como se as informações tivessem sido arremessadas".
2. **Seção principal sem lugar nobre.** "DESVANTAGENS" começou espremida no pé da coluna depois de uma tabela, sem imagem e sem abertura.
3. **Estilos de título inconsistentes.** Um título de seção sem serifa parecia menos importante que as próprias subseções.
4. **Muro de itens.** Vantagens Sobrenaturais virou colunas inteiras de marcadores do mesmo peso, sem respiro nem imagem.
5. **Tabelas coladas ao texto,** sem legenda e sem espaço antes e depois. Tabela partida com só o cabeçalho e uma linha antes da quebra.
6. **Páginas em branco** no meio do livro (7 no Livro de Regras da edição de outubro). **Páginas pela metade:** no Volume I, cada Sequência começava em página nova e deixava a anterior pela metade, em páginas alternadas. Também uma coluna cheia e a outra quase vazia.
7. **Restos de 2 a 5 linhas** sozinhos numa página. Uma tabela continuando com 4 linhas numa página só dela.
8. **Títulos empilhados sem corpo,** e legenda de tabela sozinha no pé da coluna com a tabela na página seguinte.
9. **Texto sobreposto:** o rótulo "PARTE I" impresso em cima do título da Parte.
10. **Título hifenizado** ("LORD OF THE MYS-TERIES").
11. **Abertura de capítulo gastando duas páginas** para um parágrafo, ou uma faixa de título com a página vazia. Lista de Tabelas ocupando 3 páginas antes do conteúdo; ela vai para o fim.
12. **Mistura de uma e duas colunas** sem critério no mesmo capítulo.
13. **Colunas desequilibradas:** a coluna direita parava em 60% da altura porque a tabela larga seguinte não cabia.
14. **Identidade genérica** ("documento bem formatado") não serve. O livro tem que parecer LotM.

### 4.2 Texto e edição

1. **Lixo no PDF:** um número solto ("27740") na capa, o bloco de créditos duplicado, uma página de créditos prometida que não existia, o sumário com números errados.
2. **Versalete com letras separadas:** "NOTA D O NARRADOR" (16 vezes), "N A MESA" (24 vezes), "PARTE I I". O texto copiado do PDF não pode sair com espaço entre as letras. Faça os versaletes com OpenType `smcp`/`c2sc` ou `font-variant`, nunca com letras espaçadas. Use no máximo 0,08em de espaçamento e confira o texto com `pdftotext`.
3. **O box "Na Mesa" era usado para quatro funções diferentes.** Cada tipo de box tem uma função só:
   - Na Mesa: exemplo de jogo;
   - Nota do Narrador: conselho ao Narrador;
   - Erro Comum: leitura errada de uma regra;
   - Referência Rápida: resumo para consulta.
4. **Volumes I e II:**
   - as 2.085 habilidades eram parágrafos corridos, sem campos de custo, ação, alcance e duração;
   - havia 103 parágrafos-muro, o maior com 505 palavras;
   - o Volume I tinha três moldes diferentes de Sequência 9;
   - as últimas páginas de Caminho ficavam pela metade.
5. **Marcas visíveis cruas:** mais de 350 "[Adaptação]" e 5 "[INFORMAÇÃO INSUFICIENTE]" apareciam como texto entre colchetes. Na 2.0 elas viram elementos de design (seção 9.5).
6. **Volume IV rejeitado pelo autor:**
   - copiava a wiki em vez de adaptar;
   - tinha citações de CoI soltas no meio do texto;
   - o PDF não parecia com os Volumes I e II;
   - tinha partes em branco e textos mal colocados.
   O autor exige habilidades com adaptação rica e o mesmo padrão dos Volumes I e II.
7. Termos que não existem no Livro de Regras ("ação reflexa", "Corpo Etérico") apareciam nos Volumes. Confira cada termo de regra contra o glossário do Livro de Regras.
8. Fórmulas de parada de dados usam **"+"**, nunca a palavra "Mais": `[Atributo] + [Habilidade]`.

### 4.3 Arte

1. **Arte com marca d'água, logotipo ou letreiro de terceiros:** logotipos de editora no rodapé, "@Nakkiel", letreiros em chinês, "CALDERON" na capa do Volume II. Resolva cortando a faixa ou trocando a imagem. **Nunca apague a assinatura de um artista;** se ela incomodar, escolha outro corte ou outra imagem, e o crédito vai para a página de créditos.
2. **Resolução baixa:** as fan arts gerais da pasta têm cerca de 700 px e foram quase todas descartadas. As cartas "Angel of…" têm moldura e legenda que ficariam cortadas.
3. **Créditos genéricos:** a página de créditos listava links por volume da obra, não por imagem. Na 2.0, **cada imagem tem crédito individual** (seção 7.6).
4. **Caminhos sem personagem confirmado** (Paragon, Abismo) receberam imagens temáticas. Na 2.0, pesquise de verdade uma arte oficial ou reconhecida que represente o Caminho antes de cair no genérico.
5. **A mesma arte repetida** no mesmo livro com o mesmo enquadramento.

### 4.4 Ferramentas e ambiente

1. **`read_doc` no documento inteiro falha;** os Docs têm de 2 a 6 MB. O que funciona:
   - `mcp__Google_Drive__download_file_content` com exportação `text/markdown` ou `text/html` (HTML mostra os estilos). A saída vai para um arquivo, sem custo de contexto;
   - depois, remova as imagens base64 com regex antes de analisar.
2. **Para editar um trecho do Doc com índice exato:**
   - faça `copy_file` para uma cópia "TEMP … (delete me)";
   - corte a cópia até uma janela de ~130 mil caracteres em volta do alvo, apagando primeiro o fim e depois o começo, numa só chamada, em ordem decrescente;
   - leia a cópia com `read_doc`, ache o índice e aplique a edição **no Doc original**.
   Já aconteceu de edições caírem na cópia temporária e não no Doc real. **Confira no Doc original depois de cada lote** e apague as cópias no fim.
3. A metadata do Drive mostra `canEdit:false` nos Docs, mas `update_doc` funciona. Ignore esse campo para os Docs.
4. **O conector do Drive não baixa arquivos acima de ~10 MB** (os PDFs 1.2 têm de 17 a 25 MB). Imagens acima de ~6 MB também falharam (18 de 377). Teste outro caminho na Fase 0.
5. **A wiki (lordofthemysteries.fandom.com) falha com WebFetch** (`client_error`). Use `mcp__Firecrawl__firecrawl_scrape` ou o navegador. Se ainda assim uma página não abrir, registre e siga com as outras fontes.
6. **O shell do ambiente só acessa uma lista restrita de sites** (registros de pacotes e GitHub). Download de imagem pela web exige outro caminho (seção 5.2).
7. **O limite de uso já cortou agentes no meio do trabalho.** Mantenha arquivos de estado (seção 13) e retome dali, sem refazer.
8. **O motor de diagramação anterior não existe no seu ambiente;** cada sessão começa vazia. Reconstrua-o pelo desenho que funcionou (seção 9.1).

### 4.5 Processo

1. **Em versões anteriores, o chat afirmou "nenhuma página quase vazia" e o autor achou várias.** Afirmação sem medição não vale. Todo "zero defeitos" no relatório vem com o número medido e a lista de páginas vistas.
2. **Quem produz não audita o próprio trabalho.**
3. O autor gosta de receber o relatório também em `.txt`.

---

## 5. Fase 0 — ambiente e testes (antes de qualquer produção)

### 5.1 Ferramentas
- Confira `python3`, `node`, Chromium (via Playwright ou Puppeteer), `pdftoppm`, `pdftotext`, `pdfinfo`, `pdffonts`, `pdfimages`, `qpdf`, `ghostscript`, `pikepdf`, `PIL` e `numpy`. Instale o que faltar (`pip --break-system-packages`, `npm`).
- Baixe as fontes pelo GitHub do Google Fonts e instale localmente: Cinzel, Cinzel Decorative, EB Garamond e IM Fell English SC. Confira que todas têm os acentos do PT e as ligaduras.
- Carregue o skill `anthropic-skills:google-workspace` antes de usar os conectores do Google. Carregue `anthropic-skills:built-in-browser` ou `anthropic-skills:chrome-browser` antes de usar um navegador.

### 5.2 Teste do caminho das imagens (obrigatório)
Pegue **uma** imagem oficial em alta resolução da wiki (por exemplo, um arquivo `File:OC22_Staff_of_the_Stars.png`) e teste, nesta ordem, até um funcionar:
1. `mcp__Firecrawl__firecrawl_scrape` com `formats: ["file"]` ou `["images"]` na URL do arquivo original;
2. o navegador (built-in ou Chrome), baixando para uma pasta conectada do computador do autor, e depois `device_stage_files` para o ambiente;
3. o conector do Drive, se o autor já tiver a imagem lá.

Registre em `ESTADO_2.0.md` o caminho que funcionou e use só ele. Teste também o envio de um arquivo de ~20 MB para o Drive, pelo mesmo motivo.

### 5.3 Baseline
- Exporte os 10 manuscritos (seção 3.1) em HTML e Markdown. Grave o tamanho e a data de modificação de cada um.
- Se conseguir baixar os PDFs 1.2 (pelo navegador ou pelo computador do autor), renderize-os e liste os defeitos visíveis deles. Essa lista é o mínimo que a 2.0 tem que zerar.

---

## 6. Fase 1 — fechar o conteúdo da 2.0

1. **Erratas já aprovadas pelo autor (aplique nos Docs PT e EN):**
   1. **Volume I, Palhaço (Seq. 8):** "Immediate Danger Intuition" sai de Novas Habilidades. Ela vira aprimoramento do Danger Premonition do Vidente e substitui a versão da Seq. 9 (relato de Kajmil no Discord).
   2. **Livro de Regras, Tabela 6.12 "As Nove Sefirot":** a coluna passa a se chamar "Grande Antigo (título que dá nome ao grupo)", com uma nota dizendo que é o título do grupo, não quem habita a Sefirah (relato de Dante).
   3. **Livro de Regras, Ritual de Acomodação Sefirótica (Grande Antigo):**
      - meta de 30 sucessos;
      - um teste por sessão ou por grande momento da história;
      - +1d por Âncora viva;
      - Falha Catastrófica corta o acumulado pela metade.
2. **Regras que o autor definiu e que você confere se estão no texto; se faltar, acrescente no lugar certo:**
   - a Permutabilidade (troca de caminho) começa na Sequência 4, mas o grupo do Senhor dos Mistérios (Tolo, Porta, Erro) só a partir da Sequência 3;
   - no Volume IV, a vantagem "Dádiva Não Padrão" (2 a 20 pontos; cada 2 pontos = uma Sequência não padrão), a mecânica de Criatura Mítica das vias não padrão e a mecânica de quem tem duas ou mais formas míticas.
3. **Erratas da comunidade:**
   - leia os canais de erratas e de "Erros e Sugestões" do servidor B&M pelo navegador;
   - aplique só erros objetivos: digitação, número que contradiz outro trecho do sistema, contradição com o cânone apoiada em fonte de alta confiança, ou paridade PT × EN;
   - pedidos de mudança de design não entram: liste-os em `sugestoes_comunidade.md` com autor e link;
   - registre cada errata aplicada em `errata_2.0.tsv` (`livro ⇥ idioma ⇥ local ⇥ antes ⇥ depois ⇥ origem`), para o anúncio no canal de Erratas com agradecimento a quem relatou.
4. **Volume IV — conferência de adaptação:**
   - procure trechos copiados da wiki (compare frases longas com o texto da wiki) e citações de CoI soltas no corpo do texto;
   - **trechos copiados:** reescreva a descrição com palavras próprias, mantendo a mecânica e o cânone;
   - **citações:** viram epígrafe na abertura da seção, com capítulo de origem (no máximo uma por seção, curta), ou saem;
   - liste tudo em `vol4_adaptacao.md`.
5. **Conteúdo que outro chat esteja escrevendo para a 2.0** (por exemplo, Criando Efeitos Beyonder aprofundado): se ele já estiver nos Docs, entra como está. Não espere por ele e não o escreva.
6. **Ao fim da fase, congele os manuscritos:** exporte de novo e grave o hash. Daqui em diante, mudança de texto só pela errata registrada.

---

## 7. Fase 2 — pesquisa e curadoria de arte (a fundo)

O autor quer **só arte oficial de LotM/CoI ou de artistas reconhecidos, ou obras famosas da comunidade**. Pesquise cada lugar de imagem do livro, não só o que já está na pasta.

### 7.1 Ordem de fontes (sempre de cima para baixo)
1. **Pasta de artes do projeto** (seção 3.2): use quando tiver resolução e o crédito puder ser identificado. Se o arquivo for pequeno, procure o original em alta.
2. **Oficial de LotM:**
   - donghua *Lord of Mysteries* (B.CMAY Pictures / Tencent Video): key visuals, pôsteres e quadros dos episódios. Weibo do donghua: https://weibo.com/u/6340649546;
   - Weibo oficial da obra: https://weibo.com/u/7344384861;
   - artbook oficial 诡秘之主官方设定集 (People's Literature Publishing House, 2024);
   - capas das edições físicas: chinesa, Yen Press (EN, mesma capa da chinesa), Hong Kong e Taiwan, incluindo as ilustrações internas;
   - cartas colecionáveis oficiais Cardiverse (série OC);
   - baralho de tarô oficial "Star Phantom Tarot";
   - jogos licenciados (RPG/MMO *Lord of Mysteries*; colaboração Helix Waltz);
   - manhua oficial no Bilibili Mangá (https://manga.bilibili.com/detail/mc27594).
   Na wiki (Fandom), as páginas `File:` indicam a origem de cada imagem oficial; use essa origem no crédito.
3. **Oficial de CoI:** capas e ilustrações das edições físicas (Guangzhou Tianwen Kadokawa, 天闻角川), capa do Qidian e do Webnovel e material oficial do Weibo da obra. Use arte de CoI para o conteúdo de CoI (artefatos de CoI no Volume III, Caminhos e personagens de CoI).
4. **Artistas reconhecidos da comunidade** (Weibo, Lofter, Pixiv, Bilibili, X). Um artista conta como reconhecido se cumprir **pelo menos dois** destes critérios:
   - obra repostada ou creditada por conta oficial de LotM/CoI;
   - trabalho oficial ou licenciado para a franquia;
   - grande alcance verificável (por exemplo, ≥ 10 mil seguidores na plataforma de origem ou obra com milhares de compartilhamentos);
   - obra amplamente reconhecida pela comunidade (citada na wiki, no subreddit ou em listas de fãs, por exemplo "art by @delaro on weibo" em lotm.carrd.co).
   Registre a evidência de cada critério.
5. **Proibido:**
   - imagem de IA ou suspeita de IA (na dúvida, fora);
   - repost sem artista identificável;
   - Pinterest como fonte (ele serve só como pista para achar o post original);
   - foto de pessoa real, inclusive cosplay;
   - lomworld.com.

### 7.2 Plano de arte por lugar
Antes de baixar qualquer coisa, monte `plano_de_arte.csv` com uma linha por lugar de imagem:

`livro ⇥ idioma ⇥ página do espelho ⇥ tipo de lugar (capa, Parte, capítulo, seção H2, Caminho, Sequência-chave, artefato, vinheta) ⇥ tema pedido pelo texto ⇥ proporção ⇥ tamanho mínimo em px ⇥ candidata 1/2/3 (URL de origem) ⇥ escolhida ⇥ motivo`

**Lugares obrigatórios:**
- capa de cada livro e da Edição Completa;
- cada Parte, cada capítulo e cada seção principal (H2);
- cada um dos 22 Caminhos e cada Caminho não padrão do Volume IV;
- cada artefato de Grau 0 e 1 do Volume III (Graus 2 e 3: sempre que houver imagem oficial).

O tema vem do texto: a arte da seção de Combate mostra combate, e a do Caminho do Tolo mostra o Tolo. **Arte genérica só entra depois de três buscas registradas sem resultado.**

### 7.3 Qualidade mínima
| Lugar | Mínimo no lado maior | Ideal |
|---|---|---|
| Página inteira A4 / capa | 2.300 px | 3.500 px |
| Meia página / abertura de seção | 1.400 px | 2.400 px |
| Quarto de página / vinheta | 800 px | 1.200 px |

Se a imagem ficar abaixo do mínimo para o lugar, mude o tamanho do lugar ou escolha outra imagem. Ampliação clássica (Lanczos) até 1,25× no máximo; nunca ampliação por IA.

### 7.4 Tratamento (igual em todas, para o livro ser coeso)
- **Permitido:**
  - recorte para a proporção exata do lugar;
  - correção de cor para a paleta do livro;
  - leve dessaturação;
  - curva de contraste;
  - vinheta;
  - nitidez clássica.
- **Proibido:** apagar assinatura de artista, inventar pedaço de imagem ou usar qualquer ferramenta de IA.
- Corte faixas de legenda, logotipo de repostador e letreiro quando o corte não estragar a composição; senão, troque a imagem.
- **Spoilers:** arte que revela segredo grande da obra (identidades, finais) só entra nos Volumes, depois do aviso de spoiler, nunca no Livro de Regras antes do capítulo de cânone.

### 7.5 Arquivo
- Salve cada imagem escolhida, em alta resolução, na subpasta nova `Artes 2.0` dentro da pasta de artes. Use o nome `<livro>_<lugar>_<tema>.<ext>` e guarde também o original sem tratamento.
- Mantenha `artes_2.0.csv`: `arquivo ⇥ título/descrição ⇥ artista (nome e @) ⇥ tipo (oficial | artista reconhecido) ⇥ obra/edição/plataforma ⇥ URL de origem ⇥ evidência de reconhecimento ⇥ data de acesso ⇥ onde foi usada`.

### 7.6 Créditos
- **No fim de cada livro, uma página "Créditos das Artes"**, imagem por imagem: página, descrição, artista e fonte. Arte oficial leva a obra/edição e "© Yuewen / Cuttlefish That Loves Diving". Arte de fã leva nome, @ e link.
- **Atualize o doc "LotM - Créditos das artes"** (edite o existente; não crie outro): acrescente a seção "Versão 2.0", no formato da parte do Volume III.
- Imagem já usada na 1.2 cujo artista você não conseguir achar por busca reversa e pelo histórico de links do doc: **troque a imagem**. Não use imagem sem crédito.

---

## 8. Fase 3 — identidade visual 2.0

**Evolua a identidade da 1.2, não a troque.** A coleção precisa continuar reconhecível ao lado dos PDFs já publicados.

- **Base que fica:**
  - fontes: Cinzel (títulos), Cinzel Decorative (capitulares e capas), EB Garamond (corpo), IM Fell English SC (rótulos e versaletes);
  - tinta #221C17, vinho #5B1A38, ouro velho #94702E, papel #F2EADB, noite #17120F;
  - A4 em duas colunas;
  - os 22 sigilos;
  - a abertura de Caminho em página inteira com a "Escada das Sequências".
- **O que evolui** (motivos do universo, em SVG/CSS):
  - névoa cinzenta acima de tudo, que faz referência ao Castelo Sefirah;
  - aberturas em preto estrelado;
  - molduras de carta de tarô nas aberturas de Caminho;
  - mostrador de relógio como motivo de ritmo;
  - carmesim reservado para perigo: Perda de Controle, Defeito, avisos;
  - selo de lacre nos artefatos.
- **Hierarquia tipográfica com tamanhos diferentes,** um único estilo por nível no livro inteiro:
  - título de capítulo;
  - H2;
  - H3;
  - lede (parágrafo de abertura maior, com capitular);
  - corpo;
  - citação em destaque, tirada do próprio texto;
  - box;
  - tabela;
  - legenda;
  - rótulo.
- **Componentes:**
  - os quatro boxes, cada um com cor e ícone próprios;
  - tabela com legenda numerada, cabeçalho repetido e linhas zebradas suaves;
  - bloco de habilidade (seção 9.4);
  - ficha de artefato;
  - quadro de Marcos do Caminho;
  - cartões para listas de Vantagens e Desvantagens, em vez de um muro de marcadores.
- **Antes de montar livro inteiro,** produza 8 spreads de amostra:
  - capa;
  - abertura de capítulo;
  - texto + tabela + box;
  - grade de cartões;
  - abertura de Caminho;
  - Sequência;
  - ficha de artefato;
  - créditos.
  Audite as amostras com a rubrica e só então siga. **Envie as amostras ao autor como prévia, mas não espere resposta para continuar.**

---

## 9. Fases 4 e 5 — espelho e montagem

### 9.1 Motor (o que funcionou)
- Manuscrito exportado do Google Docs em HTML → blocos JSON (`p`, `h1`–`h6`, `ul`, `table`, `box`, `img`) → HTML semântico com CSS de impressão → Chromium (Playwright/Puppeteer) imprimindo em PDF.
- **Um paginador próprio em JS** mede cada bloco na página renderizada e decide as quebras. Só o CSS de quebra do Chromium não segura órfãs, viúvas e títulos órfãos em duas colunas.
- Depois do PDF: `pikepdf` para marcadores em três níveis, metadados (título, idioma `pt-BR`/`en`, autor) e links internos; `ghostscript` ou `qpdf` para a versão leve.
- **Um motor para os cinco livros e os dois idiomas,** com módulos por livro. Os rótulos fixos ficam num dicionário PT/EN; nada de rótulo escrito à mão no módulo.
- O designer escreve o `LEIA-ME.md` do motor: a API, os componentes, como gerar um livro e os spreads, e o que os montadores não podem editar. Os montadores leem esse arquivo antes de começar.

### 9.2 Espelho (flatplan) antes de compor
Para cada livro e idioma, monte `espelho_<livro>_<lingua>.csv`, página por página, em spreads:

`página ⇥ par/ímpar ⇥ modelo de página ⇥ seção ⇥ conteúdo (do bloco X ao Y) ⇥ imagem ⇥ ocupação prevista`

Nenhuma página é composta "deixando o texto escorrer". **Modelos de página:**
- capa;
- folha de rosto;
- abertura de Parte;
- abertura de capítulo;
- texto em duas colunas;
- grade de cartões;
- abertura de Caminho (carta à esquerda, resumo e escada à direita, em página par);
- Sequência;
- ficha de artefato;
- referência rápida (página escura);
- apêndice e índice;
- créditos.

### 9.3 Regras de composição (tolerância zero)
1. **Capítulo:** sempre em página ímpar, com abertura em página inteira: arte, título, lede e "Neste capítulo".
2. **Seção principal (H2):** sempre no topo de página, de preferência no início de um spread, com imagem dedicada, título, lede e o começo do texto.
3. **Subseção:**
   - só começa no meio da página se couber inteira, ou se couber pelo menos um terço dela com no mínimo 8 linhas;
   - nenhum título nos últimos 25% de uma coluna;
   - título órfão é título com menos de 3 linhas de conteúdo depois dele na mesma coluna.
4. **Tabela:**
   - nunca começa no último terço da coluna sem caber inteira;
   - nunca quebra no meio de uma linha, e repete o cabeçalho quando continua;
   - a legenda fica junto da tabela;
   - tabela larga usa a largura das duas colunas no topo ou no pé da página.
5. **Itens que nunca se partem:** box, item de lista, ficha de artefato, cartão, e as 3 primeiras linhas do efeito de uma habilidade junto com o nome e a linha de etiquetas.
6. **Sequência:** só começa na coluna se couberem título, mostrador, faixa (Espiritualidade, Integridade etc.) e a primeira habilidade inteira. Se não couber, a coluna fecha com um filete ornamental e as colunas equilibradas; o vão máximo é de ~70 mm.
7. **Ocupação mínima de 60% da área útil** em página de texto. As exceções são aberturas e a última página de capítulo ou de Caminho, que fecham com arte, quadro de marcos ou citação, nunca com vazio.
8. **Sem página em branco no miolo.** Também não fica resto de menos de 8 linhas sozinho numa página.
9. **Ritmo:** nunca mais de duas páginas seguidas só de texto corrido. Todo spread tem imagem, tabela, box, exemplo ou citação em destaque.
10. **Tipografia:**
    - nunca hifenizar títulos, nomes de habilidade, cabeçalhos de tabela ou cabeçalhos correntes;
    - no máximo 2 linhas hifenizadas seguidas;
    - hifenização com padrões do idioma (pt-BR e en-US);
    - aspas tipográficas;
    - espaço inseparável em "Seq. 9", "p. 12" e número + unidade.
11. **Cabeçalho corrente:** mostra a seção real da página, sem truncar e sem reticências. Margem de segurança ≥ 6 mm.
12. **Colunas:** só uma coluna larga em aberturas e em referências rápidas, com critério fixo no livro todo.
13. **Imagens:** nunca cobrem texto, e a mesma arte não se repete no mesmo livro.

### 9.4 Bloco de habilidade (Volumes I, II e IV) e ficha de artefato (Volume III)
- **Molde de habilidade:**
  - nome;
  - linha de etiquetas: Tipo, Ação, Custo, Teste, Alcance, Área, Duração, Limite (EN: Type, Action, Cost, Test, Range, Area, Duration, Limit);
  - efeito;
  - aprimoramentos.
- Preencha as etiquetas **só com o que o texto já diz**. Etiqueta sem informação no texto não aparece; nunca invente valor. Liste as habilidades sem campo em `habilidades_sem_campo.csv`.
- **Parágrafo-muro** (mais de ~150 palavras): quebre em parágrafos pelos pontos lógicos do próprio texto, sem mudar palavras.
- **Um único molde** de abertura de Caminho, de Sequência 9 e de Sequência nos cinco livros. O Volume IV tem que parecer saído da mesma coleção dos Volumes I e II.
- **Ficha de artefato:** inteira numa página; nos Graus 0 e 1, ocupa o spread.

### 9.5 Marcas do manuscrito no PDF
- **[Adaptação] / [Adaptation]:** vira um selo discreto (ícone + "adaptado"/"adapted") junto ao nome da habilidade ou do parágrafo. Cada selo remete ao apêndice "Notas de Adaptação", que explica o que foi adaptado e por quê. Nunca aparecem colchetes crus.
- **[INFORMAÇÃO INSUFICIENTE]:**
  - primeiro, tente resolver pela wiki com confiabilidade alta e corrija o Doc;
  - se não resolver, o PDF mostra o selo "em revisão" e o ponto entra no relatório;
  - nunca aparece o texto cru.
- **Aviso de spoiler** antes do conteúdo dos Volumes.

### 9.6 Escrita e edição
- **Texto de ligação permitido:** abertura de capítulo e de seção, transição, resumo de seção e legenda de imagem. Nunca mude regra, número, cânone ou nome. Grave cada texto novo em `textos_novos_<lingua>.md`, com página e motivo, para o autor revisar.
- **Estilo:**
  - frases diretas e voz de livro de RPG;
  - sem enchimento;
  - sem fórmulas de texto de IA ("não é só X, é Y", tríades automáticas, "vale ressaltar");
  - legenda curta e concreta.
- **Citações de LotM/CoI:** só como epígrafe na abertura, curta (menos de 15 palavras), com obra e capítulo, no máximo uma por capítulo, traduzida pelo projeto. Nunca soltas no meio do corpo do texto.
- **Revisão ortográfica completa** nos dois idiomas, mais a uniformidade de termos contra o glossário do Livro de Regras (nomes de Caminho, Sequência, atributos, condições).
- **EN:** espelha o PT com o mesmo motor e as mesmas decisões, recalculando sumário, índices e remissões pela paginação real em inglês. Nunca copie números de página do PT.

### 9.7 Matéria de abertura e fecho (todo livro)
- **Abertura:** capa; folha de rosto; créditos da equipe, aviso legal, versão "2.0" e links (Discord, site, apoio); sumário clicável; "Antes de Começar" ou aviso de spoiler.
- **Fecho:** apêndices; Notas de Adaptação; glossário; Índice de Tabelas (no fim, não no começo); índice alfabético de habilidades ou remissivo; Créditos das Artes; contracapa.
- **Edição Completa:**
  - capa própria;
  - sumário geral com os cinco livros;
  - separador ilustrado entre os livros;
  - um único glossário e um único Créditos das Artes no fim;
  - marcadores com o livro no primeiro nível.

---

## 10. Equipe de agentes (recomendada)

Orquestrador (você) mais 10 subagentes, em segundo plano. Cada um recebe um briefing autossuficiente, com caminhos, critérios e formato de saída.

| Papel | Quantos | Faz | Não faz |
|---|---|---|---|
| Pesquisador de arte | 2 (LotM; CoI + Volume III) | Seção 7 inteira | Não diagrama |
| Designer de sistema | 1 | Identidade, componentes, amostras, motor | Não monta livro |
| Planejador de páginas | 1 | Espelhos dos 10 livros | Não compõe |
| Montador | 3 (Livro de Regras; Volumes I + II; Volumes III + IV), cada um faz PT e depois EN do mesmo livro | Montagem pelo espelho | Não audita o próprio livro |
| Auditor A — texto | 1 | Integridade Doc × PDF palavra a palavra, erratas, marcas, termos, ortografia | Não altera arquivos de produção |
| Auditor B — página | 1 por PDF, em rodízio | Mede e olha 100% das páginas | Idem |
| Auditor C — paridade e arte | 1 | PT × EN (mesmos blocos, números, imagens, selos); créditos imagem a imagem; resolução; marca d'água; IA | Idem |

Os auditores escrevem os próprios scripts de medição; não usam os scripts de produção para validar a produção. Cada um anota o md5 do PDF no início e no fim da auditoria.

---

## 11. Fase 6 — auditoria em ciclo até zerar

### 11.1 Medir (script próprio, com `pdftotext -bbox`, PIL e numpy)
- Texto fora da mancha ou a menos de 6 mm de cabeçalho ou rodapé.
- Caixas de texto sobrepostas.
- Título ou nome de habilidade no pé da coluna com menos de 3 linhas depois.
- Viúva e órfã.
- Vão vertical no pé da coluna, em mm.
- Ocupação por página.
- Colunas desequilibradas.
- Hifenização proibida.
- Versalete com letras separadas na extração.
- Cabeçalho corrente errado.
- Páginas em branco.

### 11.2 Olhar 100% das páginas
- Gere uma imagem por spread e abra **todas** com a ferramenta Read, em lotes de ~10.
- Grave os defeitos em `auditoria_<letra>_<livro>_<lingua>_r<rodada>.tsv` ao fim de cada lote: `livro ⇥ idioma ⇥ página ⇥ tipo ⇥ gravidade ⇥ evidência ⇥ sugestão`.
- Na dúvida, faça um recorte ampliado com `pdftoppm -r 150 -x -y -W -H`.
- **Sem evidência, não é defeito; gosto pessoal não conta.**

### 11.3 Ciclo
O montador corrige. O auditor reaudita as páginas alteradas e as vizinhas. O ciclo repete até zerar, ou até documentar com página e motivo o que não tem solução.

### 11.4 Rubrica final (auditor independente, notas 0–100, mínimo 95 em cada)
1. Integridade do texto (nada faltando, cortado ou trocado fora da errata).
2. Composição e paginação (seções 4.1 e 9.3).
3. Tipografia e hierarquia.
4. Arte: qualidade, coerência temática, tratamento e ausência de IA e de marca d'água.
5. Créditos imagem a imagem.
6. Navegação: sumário, índices, remissões, links e marcadores conferem com a paginação real.
7. Escrita e edição: ortografia, termos, textos de ligação e citações.
8. Paridade PT × EN.
9. Consistência da coleção (os cinco livros parecem da mesma editora).
10. Imersão: o livro parece LotM.

Abaixo de 95 em qualquer critério, volte à fase do problema.

---

## 12. Fase 7 — entrega

- **No Drive:** crie a pasta `2.0` dentro da pasta pública, com as subpastas `Livro de Regras B&M PT-BR` e `Eng RuleBook B&M` (o mesmo padrão da 1.2). Arquivos:
  - os 10 PDFs, nos nomes da seção 3.2;
  - mais `Beyonders_Mysteries_Edicao_Completa_PT.pdf` e `Beyonders_Mysteries_Complete_Edition_EN.pdf`;
  - cada um em versão completa e `_leve`. Leve dos livros abaixo de 10 MB; leve da Edição Completa abaixo de 40 MB;
  - **não mexa na pasta 1.2.**
- **Conferências finais:**
  - fontes embutidas (`pdffonts`);
  - metadados com título e idioma;
  - links internos funcionando;
  - imagens da versão completa entre 200 e 300 dpi efetivos, e da leve entre 110 e 120 dpi.
- **No chat:** envie as versões leves e os links do Drive. Envie também `relatorio_final_2.0.md` e o mesmo relatório em `.txt`, com:
  - o que mudou da 1.2 para a 2.0;
  - a rubrica com as notas e a evidência;
  - os defeitos restantes com página (ou "zero", com o número de páginas vistas);
  - erratas aplicadas;
  - textos novos para revisar;
  - imagens trocadas e por quê;
  - pendências de cânone;
  - sugestões da comunidade não aplicadas.
- **Anexos:** `errata_2.0.tsv`, `artes_2.0.csv`, `textos_novos_PT.md`/`_EN.md`, `decisoes_2.0.md`, `habilidades_sem_campo.csv`, `vol4_adaptacao.md`, `sugestoes_comunidade.md`.
- **Limpeza:** apague as cópias "TEMP … (delete me)" que você criou. Elas são suas; não é preciso pedir permissão.

---

## 13. Resiliência (limite de uso e retomada)

- **`ESTADO_2.0.md`:** o orquestrador atualiza a cada fase e a cada lote, com fase, livro, último passo concluído, próximo passo, caminhos dos arquivos, caminho de imagem que funcionou e decisões tomadas. Mantenha uma cópia na pasta `2.0/_trabalho` do Drive, porque o ambiente pode ser perdido.
- **Cada agente mantém `progresso.txt`** na própria pasta e grava ao fim de cada lote.
- **Ao retomar:**
  - leia o estado;
  - confira o estado real (Docs editados de verdade, PDFs com o md5 esperado, imagens no Drive);
  - siga dali, sem recomeçar e sem refazer lote concluído.
- **Trabalhe em blocos contínuos,** passando de fase sem esperar o autor. Só mande mensagem ao autor quando:
  - as amostras ficarem prontas (prévia, sem esperar resposta);
  - uma limitação mudar o resultado;
  - for preciso apagar ou sobrescrever algo no Drive;
  - a entrega final estiver pronta.

---

## 14. Receitas (como fazer o que já deu problema)

### 14.1 Ler um manuscrito inteiro
1. Chame `mcp__Google_Drive__download_file_content` com o ID do Doc e `exportMimeType: "text/html"`. Para busca de texto, use `"text/markdown"`. A saída vai para um arquivo em `tool-results/`; leia esse arquivo com Python, nunca pelo contexto.
2. Remova as imagens embutidas antes de qualquer análise: `re.sub(r'data:image/[^"\')]+', 'data:removed', html)`.
3. Converta o HTML em blocos JSON (`p`, `h1`–`h6`, `ul`/`ol` com itens, `table` com cabeçalho e linhas, `box`, `img`). Guarde em `blocks_<livro>_<lingua>.json`.
4. Confira a conversão: conte títulos, tabelas e itens no HTML e nos blocos. Os números têm que bater.

### 14.2 Editar um trecho do Doc original
1. Ache o trecho no Markdown exportado (busca de texto).
2. `copy_file` do Doc → cópia "TEMP <livro> (delete me)".
3. Na cópia, apague tudo fora de uma janela de ~130 mil caracteres em volta do trecho. Use uma única chamada `update_doc` com dois `deleteContentRange`: primeiro o fim, depois o começo, em ordem decrescente de índice.
4. `read_doc` na cópia: ache o texto e calcule o índice no Doc original, somando o deslocamento do corte.
5. Aplique a edição **no Doc original** com `update_doc`.
6. Exporte o Doc original de novo e confira que o texto novo está lá e o antigo não. **Sem essa conferência, a edição não conta como feita.**
7. Anote a cópia TEMP numa lista para apagar no fim.

### 14.3 Paginador (o coração do motor)
O CSS de quebra do Chromium não resolve sozinho. Faça o paginador em JS, rodando na página antes do `page.pdf()`:
1. Renderize todos os blocos numa coluna invisível com a largura exata da coluna do livro e meça a altura de cada um. Para parágrafos, conte as linhas com `Range.getClientRects()`.
2. Preencha as colunas e páginas em ordem, com estas regras:
   - título = título + pelo menos 3 linhas do bloco seguinte;
   - H2 sempre abre página nova; capítulo sempre abre página ímpar;
   - parágrafo pode quebrar entre linhas, deixando ≥ 2 linhas antes e ≥ 2 depois;
   - tabela quebra só entre linhas e repete o cabeçalho;
   - box, cartão, ficha e o começo da habilidade (nome + etiquetas + 3 linhas) não quebram.
3. **Antes de fechar uma página, olhe adiante:** se o próximo bloco não cabe e sobra espaço grande, puxe um elemento de fecho do espelho (arte, citação em destaque, quadro) ou equilibre as duas colunas e feche com filete. Nunca deixe o vazio.
4. Monte as páginas finais com posição fixa e gere um relatório `meta_<livro>.json`: ocupação por página, avisos de transbordo e onde cada seção caiu.
5. Gere o PDF com Playwright: `page.pdf(path=..., prefer_css_page_size=True, print_background=True)`, com `@page { size: A4; }` no CSS.

### 14.4 Marcadores, metadados e versão leve
- **Marcadores com pikepdf:** `with pdf.open_outline() as o: o.root.append(pikepdf.OutlineItem(titulo, indice_pagina))`, com filhos para os três níveis. Também `pdf.docinfo['/Title']`, e `/Lang` no catálogo (`pdf.Root.Lang = 'pt-BR'`).
- **Versão leve:** `gs -sDEVICE=pdfwrite -dCompatibilityLevel=1.6 -dDownsampleColorImages=true -dColorImageResolution=120 -dColorImageDownsampleType=/Bicubic -dAutoFilterColorImages=false -dColorImageFilter=/DCTEncode -dJPEGQ=72 -dNOPAUSE -dBATCH -sOutputFile=leve.pdf completo.pdf`. Depois, confira se os marcadores e links continuam funcionando; se o Ghostscript estragar, refaça a leve pelo próprio motor, com imagens já reduzidas.

### 14.5 Medições do auditor
- **Spreads para olhar:** `pdftoppm -r 70 -png` em cada página, e junte as pares e ímpares lado a lado com PIL (página 1 sozinha à direita).
- **Ocupação:** para cada página, ache o ponto mais baixo de texto de cada coluna com `pdftotext -bbox-layout` e divida pela altura da mancha. Abaixo de 60% em página de texto = defeito, salvo abertura ou fecho com arte ou quadro.
- **Título órfão:** no `-bbox-layout`, um bloco com fonte de título cujo fundo fica nos últimos 25% da coluna, ou que tem menos de 3 linhas de corpo depois dele na mesma coluna.
- **Versalete quebrado:** no `pdftotext`, procure `\b([A-ZÀ-Ú] ){2,}[A-ZÀ-Ú]\b`. Qualquer ocorrência é defeito.
- **Integridade:** normalize Doc e PDF (junte palavras hifenizadas na quebra de linha, desfaça ligaduras, colapse espaços) e compare as sequências de palavras com `difflib`, por seção. Toda diferença fora da `errata_2.0.tsv` é defeito.
- **Página em branco:** porcentagem de pixels diferentes do fundo < 1%.

---

## 15. Se der errado

| Sintoma | O que fazer |
|---|---|
| `read_doc` falha ou estoura | Use a exportação do 14.1. Nunca leia o Doc inteiro com `read_doc`. |
| A edição "funcionou" mas o Doc não mudou | Ela caiu na cópia TEMP. Refaça pelo 14.2, conferindo o Doc original. |
| A wiki não abre (`client_error`) | Tente `firecrawl_scrape`; depois o navegador. Se ainda falhar, registre e use as outras fontes. |
| O download de imagem é recusado | Use o caminho testado na Fase 0. Não tente `curl` de novo, porque o ambiente bloqueia. |
| O Drive não baixa o arquivo (> 10 MB) | Use o navegador ou o computador do autor; senão, registre e siga sem ele. |
| O agente parou no meio (limite de uso) | Leia `ESTADO_2.0.md` e o `progresso.txt` dele, confira o estado real e mande-o retomar do último lote. |
| Uma seção não cabe sem deixar página vazia | Mude o espelho: troque o tamanho da arte, use citação em destaque, mude a tabela para a largura das duas colunas ou reorganize a ordem dos elementos da página. Não diminua o corpo do texto abaixo de 9,5 pt. |
| Não existe arte boa para um lugar | Registre as três buscas. Use um ornamento de código (sigilo, relógio, névoa) no lugar, nunca uma imagem fraca. |
| Os números do sumário não batem | O sumário é gerado na segunda passada, depois da paginação final. Nunca escreva número de página à mão. |
| O PT ficou com uma página a mais que o EN | É normal. A paridade é de conteúdo, imagens e selos, não de número de página. |

---

## 16. Briefings prontos para os agentes

Copie, complete os campos entre `< >` e mande cada um no Agent, em segundo plano. Todo briefing termina com "Responda só com: o que fez, os números medidos e o que não conseguiu".

### 16.1 Pesquisador de arte
> Você é pesquisador de arte de *Beyonders & Mysteries*, TTRPG de fãs de *Lord of the Mysteries*. Leia as seções 2, 4.3 e 7 do guia em `<caminho do guia>`. Sua parte: `<LotM | CoI + Volume III>`. Preencha `plano_de_arte.csv` em `<pasta>` para os lugares `<lista ou "todos os do espelho">`, com três candidatas por lugar, seguindo a ordem de fontes da seção 7.1 e o mínimo de resolução da seção 7.3. Use o caminho de download gravado em `ESTADO_2.0.md`. Para cada imagem escolhida: baixe o original, salve em `Artes 2.0` no Drive e registre a linha em `artes_2.0.csv`, com a evidência de que é oficial ou de artista reconhecido. Imagem de IA, sem artista ou do Pinterest não entra. Atualize `progresso.txt` a cada 10 lugares. Não diagrame nada.

### 16.2 Montador
> Você é montador do `<livro>` de *Beyonders & Mysteries*. Leia as seções 4.1, 4.2, 8 e 9 do guia em `<caminho>`, o motor em `<pasta do motor>` (comece pelo `LEIA-ME.md` dele) e o espelho `espelho_<livro>_<lingua>.csv`. Monte primeiro o PT, depois o EN do mesmo livro, com as mesmas decisões. Não edite o motor compartilhado: variação de livro vai no módulo `<livro>.py` e em `local_<livro>.css`. Siga o espelho; se uma página não fechar, ajuste o espelho e registre o motivo. Ao terminar cada capítulo, gere os spreads dele e olhe você mesmo antes de passar adiante. Isso não substitui a auditoria. Atualize `progresso.txt` a cada capítulo.

### 16.3 Auditor de página
> Você é auditor independente: não participou da produção e não altera nenhum arquivo de produção. Leia as seções 4.1, 9.3 e 11 do guia em `<caminho>`. PDF: `<caminho do PDF>`. Anote o md5 no início e no fim. Primeiro meça, com scripts seus (seção 14.5); depois olhe 100% dos spreads com a ferramenta Read, em lotes de ~10, gravando os defeitos no TSV ao fim de cada lote. Sem evidência não é defeito; gosto pessoal não conta. No fim, devolva: total de páginas vistas, defeitos por tipo e gravidade, as 10 piores páginas e o que você não conseguiu verificar.

### 16.4 Auditor final (rubrica)
> Você é o auditor final, sem contato com a produção. Leia o guia inteiro em `<caminho>`. Dê nota de 0 a 100 a cada critério da seção 11.4 para `<livro/idioma>`, com evidência concreta (página e o que se vê) para cada ponto descontado. Abra pelo menos 30 spreads escolhidos por você, incluindo aberturas, finais de capítulo e as páginas mais densas, além dos relatórios dos outros auditores. Não arredonde para cima: na dúvida entre duas notas, dê a menor.
