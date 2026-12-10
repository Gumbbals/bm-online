# Identidade visual 2.0 — Beyonders & Mysteries

Documento de referência do motor e dos montadores (GUIA, seção 8). Tudo aqui é token ou componente com nome; nenhum livro inventa estilo próprio.

## 0. Decisão de base: a paleta vem da 1.2 publicada

O GUIA (seção 8) lista como "base que fica" tinta #221C17, vinho #5B1A38, ouro velho #94702E, papel #F2EADB e noite #17120F. Medi as cores dos PDFs 1.2 com PyMuPDF (cor de fundo por pixel, cor de texto por trecho, preenchimento dos desenhos):

| Livro 1.2 | Papel | Texto | Destaque | Ouro |
|---|---|---|---|---|
| Livro de Regras (pp. 8, 46, 47) | #ECE9F0 | #17151F | #2C2A5E | #B08C4A |
| Volume I (pp. 10, 11) | #ECE9F0 | #17151F | #2C2A5E | #B08C4A |
| Volume II (p. 12) | #ECE9F0 | #17151F | #2C2A5E | #B08C4A |
| Volume III (pp. 54, 60, catálogo escuro) | #0A090F / #19162D | #F3F1FA | #D9BC7C | #D9BC7C |
| Volume IV (pp. 24, 25) | #F0E9D9 | #221C17 | #5B1A38 | #946F2E |

Os tokens do GUIA são os do Volume IV, justamente o livro que o autor rejeitou por "não parecer com os Volumes I e II". Os outros quatro livros usam papel névoa lilás, tinta quase preta e índigo. Como o GUIA também manda "evoluir a 1.2, não trocar" e fazer o Volume IV parecer da mesma coleção dos Volumes I e II, a 2.0 adota a paleta medida dos quatro livros e leva o Volume IV para ela. O vinho e o ouro velho do Volume IV não somem: o ouro vira o ouro da coleção, e o carmesim (já usado no Volume III) assume o papel de perigo. **Pergunta ao autor no Portão 1** (questões abertas).

## 1. Tokens

### 1.1 Cor
| Token | Hex | Uso |
|---|---|---|
| `papel` | #ECE9F0 | fundo de toda página clara |
| `papel-2` | #F6F5F9 | fundo de box, cartão e ficha |
| `nevoa` | #DAD7E6 | filetes finos, zebra da tabela (a 55%), névoa |
| `nevoa-2` | #B9B5C6 | ornamento apagado, cabeçalho corrente |
| `cinza` | #6E6982 | rótulos secundários, legendas |
| `tinta` | #17151F | corpo |
| `indigo` | #2C2A5E | títulos, barras de cabeçalho, Na Mesa |
| `noite` | #1A172F | páginas de referência rápida, faixas |
| `breu` | #0A090F | aberturas estreladas, capas |
| `ouro` | #B08C4A | ornamentos, filetes de seção, Nota do Narrador |
| `ouro-claro` | #D9BC7C | ouro sobre fundo escuro |
| `carmesim` | #A2122A | **só perigo:** Perda de Controle, Defeito, Erro Comum, aviso de spoiler, selo de lacre |
| `carmesim-tint` | #F4E5E8 | fundo do Erro Comum e do Defeito |
| `ouro-tint` | #F3EEE2 | fundo da Nota do Narrador |
| `indigo-tint` | #E4E2EF | fundo do Na Mesa e das etiquetas de habilidade |

Regra: carmesim nunca decora. Se aparece, alguém pode se machucar.

### 1.2 Tipografia (fontes locais, embutidas no PDF)
| Nível | Fonte | Tamanho / entrelinha | Cor | Observação |
|---|---|---|---|---|
| Título de capa | Cinzel Decorative Bold | 33 pt | branco / ouro-claro | "&" em ouro; sem sombra de texto (a sombra duplica o texto no PDF) |
| Título de capítulo | Cinzel Decorative Bold | 30/32 pt | branco (abertura escura) | nunca hifeniza |
| Rótulo de capítulo/Parte | IM Fell English SC | 12 pt, +0,06em | ouro-claro | "Parte III · Capítulo 5" |
| H2 | Cinzel Bold | 19/22 pt | indigo | filete ornamental de ouro embaixo |
| H3 | Cinzel SemiBold | 11,5/14 pt | indigo | losango de ouro antes, 9 pt de ar acima |
| H4 / nome de habilidade | Cinzel Bold | 10/12 pt | indigo | |
| Lede | EB Garamond Italic | 12/15,5 pt | indigo | capitular Cinzel Decorative de 3 linhas |
| Corpo | EB Garamond | 10/13,2 pt | tinta | justificado, hifenização pt-BR/en-US, algarismos alinhados (`lnum`): o estilo antigo faz "1d10" virar "ıdıo" na extração |
| Citação em destaque | EB Garamond Italic | 13,5/17 pt | indigo | centrada entre filetes de ouro, tirada do próprio texto |
| Box | EB Garamond | 9,2/12 pt | tinta | |
| Tabela | EB Garamond | 8,8/11 pt | tinta | cabeçalho Cinzel SemiBold 7,2 pt branco sobre indigo |
| Legenda de tabela | IM Fell English SC | 9 pt | indigo | "Tabela 5.2 · Escada dos Patamares", com filete de ouro |
| Legenda de imagem | EB Garamond Italic | 8,6/11 pt | cinza | frase curta e concreta, sob a moldura |
| Rótulo (box, etiqueta) | IM Fell English SC | 8,5 pt, +0,04em | cor do box | |
| Versalete no corpo | EB Garamond `smcp`/`c2sc` | — | — | nunca letras espaçadas; máx. 0,08em |
| Cabeçalho corrente | Cinzel Regular | 6,8 pt, +0,08em | cinza | seção real, sem reticências |
| Fólio | Cinzel Decorative Bold | 9 pt | indigo (ouro-claro em página escura) | dentro de um pequeno mostrador |

Fontes no PDF: instâncias estáticas (`motor/fonts/static/`, geradas das variáveis com fontTools) para que tudo saia como TrueType embutida; fonte variável o Chromium embute como Type 3. Corpo nunca abaixo de 9,5 pt. Títulos, nomes de habilidade, cabeçalhos de tabela e cabeçalhos correntes: `hyphens: none`.

### 1.3 Página
- A4 (210 × 297 mm), duas colunas de 82,5 mm, medianiz de 7 mm.
- Margens: alto 22 mm, pé 24 mm, interna 21 mm, externa 17 mm. Mancha 172 × 251 mm.
- Cabeçalho corrente a 11 mm do topo (à esquerda o livro e o capítulo ou Caminho, à direita a seção real da página); fólio de 10 mm a 7 mm do pé, na margem externa, a 7 mm da mancha. Margem de segurança de 6 mm em tudo que não sangra.
- Espaçamento entre letras: no máximo 0,08em em qualquer rótulo (acima disso a extração separa as letras).
- Uma coluna larga só em: aberturas (capa, Parte, capítulo, Caminho), referência rápida e créditos das artes.

## 2. Motivos (SVG/CSS, sem imagem)

| Motivo | Onde | Desenho |
|---|---|---|
| Névoa cinzenta | topo das aberturas e das páginas de Parte; leve faixa no alto da página de texto | gradientes radiais de `nevoa-2` para transparente; lembra o Castelo Sefirah acima da névoa |
| Céu estrelado | aberturas de capítulo e de Parte, capas, contracapa | `breu` com estrelas geradas por semente fixa (a mesma página sempre sai igual) |
| Mostrador de relógio | número do capítulo na abertura; selo de Sequência (IX…0); fólio | algarismos romanos, ponteiros finos em ouro; marca o ritmo do livro |
| Moldura de carta de tarô | abertura de Caminho (página par) | borda dupla, cantos ornamentados, número romano no alto, placa do nome embaixo; a arte fica dentro |
| Selo de lacre | ficha de artefato | carmesim, borda ondulada, Grau em algarismo no centro |
| Sigilos dos 22 Caminhos | abertura de Caminho, cabeçalho de Sequência, cartões | arquivos SVG do autor (`B&M_Simbolos_Caminhos.zip`), versões branca e preta |
| Filete de ouro com losango | fim de H2, fecho de coluna, separador de seção | 0,6 pt, losango de 4 pt no meio |

## 3. Componentes

### 3.1 Os quatro boxes (uma função cada)
| Box | Função | Fundo | Marca | Ícone |
|---|---|---|---|---|
| Na Mesa | exemplo de jogo | `indigo-tint` | filete indigo de 2,5 pt à esquerda | dado de dez faces |
| Nota do Narrador | conselho ao Narrador | `ouro-tint` | filetes de ouro em cima e embaixo | lanterna |
| Erro Comum | leitura errada de uma regra | `carmesim-tint` | filete carmesim de 2,5 pt à esquerda | losango com "!" |
| Referência Rápida | resumo para consulta | `noite`, texto #ECEAF4 | moldura de ouro-claro | mostrador |

Rótulo do box em IM Fell English SC na cor da marca. Box nunca se parte entre colunas ou páginas.

### 3.2 Tabela
- Legenda numerada acima, presa à tabela: "Tabela 5.2 · Escada dos Patamares".
- Cabeçalho indigo, repetido quando a tabela continua; zebra `nevoa` a 55%; filete indigo de 0,75 pt no fim.
- Tabela larga ocupa as duas colunas, no topo ou no pé da página.

### 3.3 Bloco de habilidade (Volumes I, II e IV)
```
NOME DA HABILIDADE                 ✦ adaptado
[Tipo · Ação · Custo · Teste · Alcance · Área · Duração · Limite]
Efeito em parágrafos (muro > 150 palavras quebra nos pontos lógicos).
◆ Aprimoramento (Seq. N): …
```
- A linha de etiquetas é uma faixa `indigo-tint` com chaves em IM Fell English SC e valores em Garamond. Só aparece etiqueta que o texto já informa; sem valor inventado (lista das que faltam em `habilidades_sem_campo.csv`).
- Nome, etiquetas e as três primeiras linhas do efeito nunca se separam.
- Grupos: faixa "Novas Habilidades" e "Aprimoramentos" em indigo, Cinzel 7,5 pt branco.

### 3.4 Cabeçalho de Sequência
Mostrador com o numeral romano (IX…0), "Tolo · Sequência 9" em IM Fell SC, nome em Cinzel Bold 17 pt, e a faixa de dados (Espiritualidade, Integridade, Tetos P·S·D) em três células. Só começa na coluna se couber com a primeira habilidade inteira; senão, a coluna fecha com filete e as colunas se equilibram.

### 3.5 Abertura de Caminho (spread, carta na página par)
- Esquerda: carta de tarô em página cheia, arte dentro da moldura, sigilo e nome na placa.
- Direita: título, quadro-resumo (Grupo, Autoridades, Perfil de Escalonamento, Habilidades-assinatura) e a Escada das Sequências com Espiritualidade, Integridade, Tetos e página (números gerados na segunda passada).

### 3.6 Ficha de artefato (Volume III)
- Cabeçalho: número de catálogo em Cinzel Decorative, nome, nome original em itálico, obra e Grau; selo de lacre com o Grau.
- Quadro de origem (Origem, Modo de origem, Guardião, Patamar de uso), arte emoldurada, descrição.
- Campos fixos na ordem do manuscrito: Efeito Principal, **Defeito** (fundo `carmesim-tint`), Protocolo de Selagem, Regras de uso, Ganchos de aventura, Notas, Fonte.
- Grau 0 e 1 ocupam o spread; Graus 2 e 3 cabem numa página.

### 3.7 Cartões (listas de Vantagens e Desvantagens)
Grade de duas colunas por página; cada cartão traz nome, custo num medalhão de ouro e o texto. Cartão não se parte. Substitui o muro de marcadores (GUIA 4.1.4).

### 3.8 Selos das marcas do manuscrito
- `[Adaptação]` → selo "✦ adaptado" (contorno ouro, IM Fell SC 7 pt) ao lado do nome ou no fim do parágrafo; remete ao apêndice Notas de Adaptação.
- `[INFORMAÇÃO INSUFICIENTE]` → selo "em revisão" (contorno carmesim) só se a wiki não resolver; o texto cru nunca aparece.

### 3.9 Quadro de Marcos do Caminho e citação de fecho
Fecho de capítulo e de Caminho: arte, quadro de marcos ou citação em destaque. Nunca vazio (GUIA 9.3.7).

## 4. Modelos de página
Capa · contracapa · folha de rosto · abertura de Parte · abertura de capítulo (página ímpar inteira: arte, rótulo, título, lede, "Neste capítulo") · texto em duas colunas · grade de cartões · abertura de Caminho · Sequência · ficha de artefato · referência rápida (página escura) · apêndice e índice · créditos.

## 5. Paginador
`motor/paginador.js` distribui cada fluxo (`.fonte` → `.cols` com `data-fluxo` e `data-ordem`). Em ordem:

1. **Justificação, parágrafo a parágrafo, na largura da coluna.** Limita a 2 as linhas hifenizadas seguidas (GUIA 9.3.10). Se isso, ou a falta de hífen, deixar linha frouxa (espaço médio entre palavras acima de 0,5 em), escolhe o menor ajuste dentro da faixa de justificação: espaçamento de letras de −1,8% a +1,2% e espaço entre palavras até −0,04 em. Só em último caso aceita uma terceira linha hifenizada. O limite de 2 linhas hifenizadas vale também nas células de tabela. Os hífens opcionais que não ficaram em fim de linha saem do texto, para a busca e a cópia funcionarem; isso vale para tudo, inclusive etiquetas, tetos e grades.
2. **Distribuição.** Parte parágrafo e lista entre linhas, com pelo menos 2 de cada lado. A palavra hifenizada que atravessa a virada da coluna é cortada no hífen opcional que o navegador usou: a primeira parte fica com o hífen visível, e a última linha dela sai justificada (rodada 5). Antes, o corte vinha depois da palavra, e o resto dela abria uma terceira coluna fora da mancha. As partes fixas das páginas (tabelas de pé, boxes) recebem a justificação antes dos fluxos, porque ela muda a altura delas. Mantém inteiros box, tabela, figura, cartão e cabeçalho de Sequência.
3. **Títulos (H2, H3, cabeçalho de Sequência).** Nenhum título com o fundo nos últimos 25% da coluna da página. A coluna se mede do topo ao pé da mancha, mesmo quando o contêiner começa mais abaixo por causa de arte ou título no alto da página, como no GUIA 14.5.
4. **Nome de habilidade.** Segue o GUIA 9.3.5 e 11.1, não a regra dos 25%: o bloco só abre depois de nome, etiquetas e 3 linhas de efeito juntos. Decisão da rodada 3: aplicar os 25% também ao nome de habilidade abria vãos de 33 a 63 mm no pé das páginas de Sequência (auditoria r2). As páginas de Sequência da 1.2 também chegam cheias ao pé.
5. **Justificação vertical leve.** Uma coluna pode fechar cedo porque o bloco seguinte não se parte ou porque o título seguinte foi empurrado. Nesse caso, ela ganha até 2,5 mm a mais entre os seus blocos, sem passar de 60% do vão. Título não ganha espaço depois de si, e o ar não pode empurrar título nenhum para o último quarto da coluna: se empurrar, o ar sai. Rodada 4: o teto caiu de 4 para 2,5 mm, porque intervalos de 7 a 9 mm ao lado de uma coluna com 3 a 5 mm chamavam a atenção (auditoria r3). Rodada 5: age a partir de 4 mm de vão (antes 12 mm); vão de até 8 mm fecha quase todo (fica 0,5 mm), e vão maior continua com o limite de 60%.
6. **Fim de seção.** `data-fim="equilibrar"` fecha a seção com as colunas equilibradas. Como cartão, box e item de lista não se partem, o balanço raramente acerta o pé das duas colunas; a diferença (de 1,5 a 14 mm) é repartida nos intervalos da coluna mais curta, até 2,5 mm por intervalo. O que sobra no pé recebe um fecho, como manda o GUIA 9.3.7: citação tirada do próprio texto, com o mostrador pequeno, ou arte. Na ficha de artefato, o fecho tem selo, citação e linha de fonte.
7. **Tabela larga no pé.** Quando uma tabela de largura total não cabe no topo sem deixar título no último quarto ou buraco de coluna, ela vai para o pé da página (GUIA 9.3.4), e o contêiner de texto ocupa só o que sobra da mancha. Nas amostras: Tabela 5.1 no pé da p. 88 e Tabela 5.2 no pé da p. 89. A composição das pp. 88–89 sai de uma busca entre arranjos (altura da arte, posição das tabelas largas, ordem dos boxes e lugar do Na Mesa). Depois do pedido de 10/12 (sem focos), foram 300 arranjos; o escolhido não tem título no último quarto, e o maior vão de coluna é de 7,9 mm (p. 88, 2ª coluna, onde o título seguinte não cabe).

## 6. Amostras
Os 8 spreads da seção 8 do GUIA ficam em `amostras/` (HTML, PDF e PNG de cada spread), gerados por `motor/amostras.py`.

**Artes (rodada 3).** As artes vêm do acervo `LOM/` que está no computador do autor. Esse acervo espelha a LotM Wiki com os mesmos nomes de arquivo, e o índice está em `arte/lom_indice.json`. As 53 escolhas do `plano_de_arte.csv` que estão nesse acervo já não dependem de download. Cada arte tem a origem conferida na API da wiki (data de envio, tamanho e categoria):
- Mausoléu: arte oficial de local da Yuewen, de 2018, enviada à wiki em 2021.
- Abertura do Cap. 5: capa do vol. 8 da edição taiwanesa (plano RB-026).
- Criando Efeitos: key visual do episódio 3 do donghua.
- Tolo: Official Character Images (plano V1-002), assentado sobre o fundo da carta.
- Capa: continua a pintura do Clube de Adivinhação. Ela não é a imagem oficial de mesmo nome da wiki: é de OSOT (Osot-酒保 no Weibo, weibo.com/u/6451743068), artista com 83 mil seguidores e citado em vários tópicos do r/LordofTheMysteries, e vem com o crédito dele. A assinatura na toalha fica fora do degradê e do título.

**Ajustes de arte (rodada 4), todos clássicos (recorte, cor, borda; nada de IA):**
- Capa taiwanesa: o recorte vai até x 2600 e y 1585 do original, sem o fio diagonal da faixa de título nem o traço do letreiro "THE MOST HIGH".
- Tolo: o recorte começa em y 350, abaixo da borda borrada e do entalhe do topo do trono (auditoria r4). A borda serrilhada do recorte da wiki ganha 4 px de suavização, e 24 px na lateral do encosto, com transição de 80 px (auditoria r5); essa lateral escurece até o fundo da carta.
- Criando Efeitos: o key visual passa a 172 × 64 mm, recortado de y 240 a 1356, abaixo do logotipo.
- Capitular: desenhada em contorno, com 3 linhas, do topo da maiúscula da 1ª linha à linha de base da 3ª (visual-v2 §1.2).
- Créditos: CJK em Noto Serif CJK TC, sem quebra dentro dos nomes; o link de OSOT leva só à URL. No PDF, a fonte é um subconjunto TrueType dela (`motor/fonts/BMSerifCJKTC-sub.ttf`, nome próprio BM Serif CJK TC, OFL 1.1, feito por `scripts/cjk_subconjunto.py`), porque a OpenType CFF entrava como Type 3 (auditoria r4).
- Créditos: o mostrador do fecho tem 10 mm, para o colofão ficar dentro da mancha (auditoria r4).
- `arte/artes_2.0.csv` registra as sete imagens das amostras com origem, evidência e data de acesso (GUIA 7.6).

A cartomante e o Klein de fã sem autoria identificada saíram. Nas amostras, "Neste capítulo" e a Escada não mostram número de página: no livro, esses números vêm da segunda passada do paginador.
