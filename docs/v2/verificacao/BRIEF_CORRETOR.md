# Corretor de itens — B&M 2.0 (antes do Portão 1)

Você corrige itens da lista de sugestões da versão 2.0 de *Beyonders & Mysteries* (TTRPG de fãs de *Lord of the Mysteries*, PT e EN). Um verificador independente deu nota a 100 itens sorteados; a causa mais comum de nota baixa foi o critério "pronta para aplicar": texto EN ausente, "EN: same", reticências no lugar do texto, local sem linha exata. Também achou erros de mérito em alguns itens.

Pasta base: `/home/claude/bm-online/docs/v2/`. Não edite `livros-1000.jsonl` nem nenhum outro arquivo de produção: escreva só os arquivos de saída indicados no seu lote.

## Material
- `livros-1000.jsonl`: a lista (um JSON por linha). Campos: id, livro, local, idioma (ambos / PT / EN), cat, grav, problema, evidencia, sugestao, porque, conf, impacto, site, liga, decisao, motivo_decisao.
- `verificacao/notas_sugestoes.tsv`: notas do verificador (id ⇥ a ⇥ b ⇥ c ⇥ d ⇥ e ⇥ defeito encontrado ⇥ correção proposta). Critérios: a evidência confere; b problema real; c a correção resolve sem criar outro problema; d respeita cânone, termos e decisões; e pronta para aplicar.
- `fontes/rb_pt.md`, `rb_en.md`, `v1pt.md` … `v4en.md`: texto atual dos manuscritos. Toda citação e todo número de linha vêm daqui.
- `wiki/`: cópias locais de páginas da wiki Fandom de LotM (única fonte de cânone; nunca lomworld.com).
- `efeitos-v2.md`: o novo sistema de Efeitos (já decidido; itens não podem contradizê-lo).
- Itens aceitos que mudam a base e que todo item tem de respeitar: RB-0001 (o 10 vale 2 sucessos em qualquer dificuldade), RB-0046 (tabela Alvos e área com linha 0), RB-0048 (parada de efeito = pontos de Sequência + a maior Habilidade-assinatura), RB-0049 (investimento máximo = metade da reserva, arredondada para cima), RB-0137 (paradas com "+").
- Termos fixos: Defeito (EN Flaw), nunca "Maldição"; "selagem", nunca "selamento"; Determinação; Doador (Bestower); Dádiva (Boon). Paradas de dados sempre "Atributo + Habilidade". Confira todo termo de regra contra o glossário do Livro de Regras.

## O que fazer com cada item do seu lote
1. Leia o item, as notas do verificador (se o item estiver em `notas_sugestoes.tsv`) e o trecho citado nas fontes PT e EN.
2. Se o verificador achou erro de mérito (b, c ou d), corrija a causa. Se o problema não existe, mude `decisao` para "recusada" e explique em `motivo_decisao`. Se a correção pede mais lugares (por exemplo, os Volumes repetem números que a sugestão muda), inclua todos os lugares no `local` e no texto.
3. Reescreva `sugestao` pronta para aplicar, neste formato: `PT: <o que fazer, com o trecho atual entre aspas e o texto novo completo entre aspas> / EN: <o mesmo para o EN>`.
   - Sem reticências, sem "same", sem "idem": cada frase nova vai inteira.
   - Quando trocar parte de um parágrafo, cite a frase atual inteira e dê a frase nova inteira.
   - Item com `idioma` "PT" ou "EN" só: escreva o lado que muda e, no outro, `EN: sem mudança` (ou `PT: sem mudança`) com o motivo em poucas palavras.
4. Ajuste `local` para: livro › capítulo/seção › linha(s) em `fontes/<arquivo>.md` (PT e EN).
5. Mantenha `evidencia` com no máximo 120 palavras (130 em MAT e EQU), conferida nas fontes.
6. Não mude `id`, `livro`, `cat` sem motivo; `grav` pode mudar se o mérito mudou.
7. Escrita: frases diretas, voz de livro de RPG, sem enchimento, sem fórmulas de IA. O EN espelha o PT e usa os termos que o `rb_en.md` já usa.

## Saída
- `verificacao/correcoes_<LOTE>.jsonl`: um JSON por linha, o item inteiro já corrigido (todos os campos: id, livro, local, idioma, cat, grav, problema, evidencia, sugestao, porque, conf, impacto, site, liga, decisao, motivo_decisao). Grave a cada 10 itens, para não perder trabalho.
- `verificacao/correcoes_<LOTE>.md`: uma linha por item: id, o que mudou e por quê.

Responda só com: quantos itens corrigiu, quantos recusou, quantos mudaram de mérito (não só de forma) e o que não conseguiu resolver.
