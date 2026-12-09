# Briefing dos leitores — Etapa 3 da B&M 2.0

Você ajuda a montar as 1000 sugestões de aprimoramento **lógico** da versão 2.0 de *Beyonders & Mysteries* (B&M), um RPG de mesa de fãs de *Lord of the Mysteries* (LotM), em PT-BR e EN. Você lê um trecho dos livros e devolve **candidatos** a sugestão. O editor-chefe confere cada candidato, decide e numera. Você não edita os livros nem nenhum outro arquivo além do seu arquivo de saída.

## Fontes (todas em `/home/claude/bm-online/docs/v2/`)
- Livros exportados dos Google Docs (Markdown, uma linha por parágrafo ou linha de tabela): `fontes/rb_pt.md` e `fontes/rb_en.md` (Livro de Regras), `fontes/v1pt.md`/`v1en.md`, `fontes/v2pt.md`/`v2en.md`, `fontes/v3pt.md`/`v3en.md`, `fontes/v4pt.md`/`v4en.md`.
- Leitor condensado: `python3 scripts/cond.py fontes/v1pt.md 29 155` imprime as linhas 29 a 155 sem marcação. Leia em blocos de 40 a 80 linhas.
- Probabilidade exata das paradas de d10: `prob/tabelas.md`, ou `python3 -c "import sys; sys.path.insert(0,'scripts'); from prob import pge, mean; print(pge(5,6,2))"` (P de ≥2 sucessos líquidos com 5 dados na dificuldade 6). Use isso em todo item de matemática.
- Cânone: **só** a Lord of the Mysteries Wiki (Fandom), https://lordofthemysteries.fandom.com/ . Páginas já baixadas em `wiki/*.c.md`. Para outras, use a ferramenta de scrape do Firecrawl. **Nunca** use lomworld.com.
- Itens já registrados: `livros-1000.jsonl`. Não repita o que já está lá; se o seu achado é o mesmo problema em outro lugar, cite o ID em `liga`.

## Regras centrais do Livro de Regras (resumo para conferir os Volumes)
- **Teste:** parada de d10 = Atributo + Habilidade. Dado ≥ dificuldade = 1 sucesso; 10 = 2 sucessos (exceto na dificuldade 10); 1 = −1 sucesso. Dificuldade base 4, 6, 8 ou 10; modificadores no máximo −3, final entre 3 e 10. Meta de sucessos 1 a 20. Falha Catastrófica: nenhum dado na dificuldade e ao menos um 1.
- **Pontos de Sequência** = 10 − número da Sequência (Seq 9 = 1 ponto; Seq 0 = 10).
- **Conjuração (Cap. 5):** Teste de Sequência = 1d10 por ponto de Sequência. Dificuldade 4 para efeito de Sequência já passada, 6 da própria, 8 uma acima ou uso torcido, 10 duas ou mais acima. Cada ponto de Espiritualidade gasto reduz 1 (até −3). O 1º sucesso faz o efeito existir; os demais compram linhas: Dano (1 sucesso = 2 níveis Contundente/Fatal ou 1 Agravado), Duração (1 = 1 turno, 2 = 1 cena, 3 = 1 dia, 4 = 1 sessão, 5 = 6 meses a 1 ano, 6+ permanente), Alvos e área (2 = 2 alvos/sala, 3 = 5/casa, 4 = 10/quarteirão, 5 = 20/bairro, 6+ = 50/cidade), Condições (Leve 1, Moderada 2, Grave 3, Severa 4, Extrema 5), Bônus (+1 dado por sucesso, até +5). Efeito mantido: +1 na dificuldade das rolagens de Sequência seguintes.
- **Escalas de Alcance (Cap. 4):** Área / Percepção / Deslocamento por Sequência: 9: 20 m/200 m/—; 8: 50 m/500 m/—; 7: 100 m/1 km/1 km; 6: 500 m/5 km/5 km; 5: 1 km/10 km/20 km; 4: 10 km/100 km/100 km; 3: 50 km/500 km/500 km; 2: 200 km/2.000 km; 1: 1.000 km/continental; 0: Reino Divino/global. A Porta multiplica Deslocamento por 25. Número escrito na Sequência prevalece, mas a tabela é teto.
- **Espiritualidade máxima por perfil** (Místico/Misto/Corpóreo), Seq 9→0: 2/1/1, 4/3/2, 6/5/3, 8/7/5, 10/9/7, 12/11/9, 14/13/12, 16/15/15, 18/17/18, 20/20/20. Investimento máximo por conjuração: metade da reserva. **Integridade** Místico 8,8,10,10,10,15,15,15,15,20; Misto 8,9,10,11,12,15,16,17,18,20; Corpóreo 8,10,12,13,14,16,17,18,19,20.
- **Atributo** até 10; **Habilidade** até 5 (absoluto). Incremento: primário +1 nas Seq 9, 7, 5, 3, 1 (Corpóreo: 9, 7, 6, 5, 4); secundário +1 nas Seq 8, 6, 4, teto 8. Ganhos escritos na Sequência somam-se.
- **Determinação** 1 a 10; resistência a efeito mental = parada de Determinação máxima. Trava: da Seq 7 em diante, Determinação máxima ≥ pontos de Sequência.
- **Condições, Sequência mínima** (Cap. 8): Caído/Lento/Atordoado/Surdo/Desprevenido 9; Imobilizado/Cego/Silenciado/Amedrontado/Confuso/Queimando/Envenenado/Sangrando 8; Adormecido 8; Encantado 7; Doente/Exausto/Apático 6; Paralisado 6; Dominado 5; Possuído/Enlouquecido 4; Petrificado 3.
- **Forma de Criatura Mítica** a partir da Seq 4 (incompleta), completa na 2. **Autoridade** plena a partir da Seq 3; nas Seq 6–4 só "vislumbre".
- **Artefatos (cânone):** Grau 3 = Seq 9–8; 2 = 7–5; 1 = 4–3; 0 = 2–1 ou mais. (O Livro de Regras usa outras faixas; isso já é o item RB-0083.)
- **Termos oficiais:** "Defeito" (EN Flaw), nunca "Maldição" para o Defeito de artefato; "selagem", nunca "selamento"; "Determinação"; "Doador" (Bestower); "Dádiva" (Boon); "Divindades Exteriores".

## Já tratado (não repita; use `liga`)
- X-0001: 'selamento' → 'selagem' em todos os livros.
- X-0003: nomes das Outer Deities.
- X-0004: 'teste ... contra a Sequência de X' (ambíguo). Não liste cada ocorrência; só cite se houver outro problema no mesmo trecho.
- Erratas já decididas (não repita): Palhaço (Seq 8, Tolo) — Intuição de Perigo Imediato vira aprimoramento; Bruxo do Clima perde +1 Força; Invocador de Milagres — Ressurreição vai para Novas Habilidades; Saqueador (Erro) — regra do Roubo; ganhos de atributo da Sequência aplicados no site; Lacaio (Lawyer) — linha de tetos.

## O que procurar (códigos de categoria)
CON contradição no mesmo livro · XLV contradição entre livros (Volume × Livro de Regras) · PTEN diferença PT×EN que muda regra, número, condição, alcance, custo ou nome oficial · MAT matemática (use prob.py) · LAC caso comum que a regra não resolve · AMB frase com duas leituras de regra · EQU opção dominante ou inútil entre Sequências/caminhos do mesmo nível · CAN regra que contraria a wiki (cite o trecho e o link) · FID pilar do cânone mal representado · TER termo fora do glossário ou com dois sentidos · REF remissão errada · PRO salto ou platô entre Sequências · EFE o que limita a conjuração livre · MES uso na mesa (consulta em 3 lugares, falta exemplo) · EST texto cortado, órfão, no lugar errado.

**Em cada Sequência**, passe esta grade: custo (Espiritualidade, ação), alcance (contra a Escala de Alcance), duração, rolagem (parada e dificuldade), resistência (quem resiste e com quê), efeito em falha, condição imposta (contra a Sequência mínima), relação com a Sequência anterior (o aprimoramento é real?). Compare o PT com o trecho EN correspondente (mesma Sequência no arquivo EN): números, condições, nomes oficiais em inglês.

**Não conta:** gosto de estilo, diagramação, frase que só poderia ser mais bonita. "Lógico" = muda o funcionamento, a coerência ou a clareza de uma regra.

## Qualidade
- Só confiança **A** (provado pelo texto ou por cálculo) ou **B** (leitura direta e única, ou cânone confirmado na wiki). Dúvida real vai para o arquivo de questões (abaixo), não para os candidatos.
- **Citação literal** de até 25 palavras, entre aspas simples, copiada do arquivo fonte (sem `**`). Para tabela, copie as células separadas por ` | `. O editor roda um verificador: citação que não existe no arquivo derruba o item.
- Sugestão **pronta para colar**, em PT e EN quando afetar os dois: `PT: ... / EN: ...`.
- Sem enchimento: prefira 40 itens fortes a 80 fracos. MES + EST no máximo 20% dos seus itens.

## Formato de saída
Uma linha JSON por item, **sem** campo `id`, em `candidatos/<seu nome>.jsonl`:
```
{"livro":"V1","local":"Caminho do Tolo › Seq. 7 Mágico › Habilidade 'X'","idioma":"PT|EN|ambos","cat":"MAT","grav":"crítica|alta|média|baixa","problema":"uma frase","evidencia":"'citação literal' + linha do arquivo; ou o cálculo","sugestao":"PT: ... / EN: ...","porque":"1–2 frases","conf":"A|B","impacto":"o que muda na mesa","site":"ficha|compêndio|nenhum","liga":[],"decisao":"aceita|aceita com ajuste|recusada","motivo_decisao":"uma frase"}
```
Gravidade: crítica = quebra a partida ou contradiz regra central; alta = muda resultado com frequência; média = caso ocasional; baixa = clareza.

Questões que você não conseguiu resolver com confiança A/B: `candidatos/<seu nome>-questoes.md`, uma por linha, com local e o porquê.

Grave o arquivo a cada Caminho (ou capítulo) terminado, para não perder trabalho se a sessão cair. Ao final, rode `python3 scripts/checkquote.py candidatos/<seu nome>.jsonl` e corrija toda citação não achada.

Responda só com: o que leu (linhas), quantos candidatos por categoria e gravidade, os 3 achados mais fortes e o que não conseguiu verificar.
