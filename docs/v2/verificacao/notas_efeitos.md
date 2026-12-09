# Notas do verificador — `efeitos-v2.md` (Efeitos Beyonder 2.0)

Verificador independente. Nenhum arquivo de produção foi editado. Conferi o texto contra `fontes/` (RB, V1–V4) e refiz as contas com scripts próprios, sem importar `scripts/prob_efeitos2.py`:

- `verificacao/ferramentas/dados.py`: distribuição exata das paradas de d10 em frações (10 = 2 sucessos em qualquer dificuldade, como manda RB-0001; 1 = −1; Falha Catastrófica = nenhum dado na dificuldade e ao menos um 1).
- `verificacao/ferramentas/efeitos_verif.py`: §5 inteira (5.1 a 5.4) e o modelo do ritual de efeito.
- `verificacao/ferramentas/exemplos_verif.py`: os 15 exemplos da §6, dado a dado, mais as chances P de cada um.

## 1. Notas

| Critério | Nota | Resumo |
|---|---|---|
| (a) evidência e números conferem | 95 | Todas as contas da §5 e dos 15 exemplos batem. Desconto: a "média de sucessos líquidos" da §5.1 é a média com piso 0 (`M()` usa `max(x,0)`), não a média líquida (1 dado na dif. 6: 0,6 contra 0,5). |
| (b) o problema é real | 90 | A 1.2 não diz o que cabe num efeito improvisado, não tem defesa ativa e não cobra o abuso; o texto de Mago foi lido como estrutura. Desconto: algumas peças novas (Exposição por cidade, Massa) resolvem problemas que a 1.2 não registra como queixa. |
| (c) resolve sem criar outro problema | 70 | Onze lacunas ou contradições internas (§3 abaixo), três delas nos próprios exemplos. |
| (d) cânone, termos e decisões tomadas | 80 | Conflita com dois itens já aceitos (RB-0005 e V1-0035) e com o princípio da errata E18; termos e glossário de resto ok ("Selagem", "Defeito" não aparecem errados). |
| (e) pronto para aplicar | 70 | A §3 está em texto de livro só em PT; o EN existe só como tabela de vocabulário (§4). Faltam as tabelas que a própria regra pede (condição rebaixada, alcance comprável). |
| (f) jogável e equilibrado | 70 | A matemática é sólida e a curva sobe com a Sequência; a mesa fica lenta na classificação e na contabilidade, e a assinatura inverte a ordem entre Sequências baixas, ao contrário do que diz a §5.1. |

## 2. Contas refeitas

### 2.1 Seção 5 (todas as células, não só cinco)

- **5.1 (dif. 6, 40 células):** todas iguais. Ex.: Seq. 9 na 1.2 = 50% · 0,6; Seq. 9 com assinatura 3 = 83% · 2,1; Seq. 5 sem assinatura = 87% · 2,6; Seq. 0 com assinatura 5 = 99% · 7,5.
- **5.2 (Falha Catastrófica, 16 células):** todas iguais (3 dados: 1,9 / 6,1 / 12,7 / 21,7%; 8 dados: 0,0 / 0,3 / 4,1 / 26,3%). A frase "com −3 ela cai para a coluna de dificuldade 7" confere: dif. 7 dá 9,1% (3 dados), 4,7% (5), 1,3% (8), 0,2% (12), sempre metade ou menos da dif. 10.
- **5.3 (P ≥ N, 24 células):** todas iguais (ex.: 10 dados, dif. 8: 72 / 57 / 41 / 26%).
- **5.4 (rituais, 5 linhas):** 91,1%, 86,3%, 63,1%, 60,5% e 51,8%, iguais ao texto (61% arredonda 60,5). Paradas e tetos de rolagem conferidos: Seq. 7 Místico 3+3 = 6 dados, min(5+3; 6) = 6 rolagens; Seq. 4 Místico 6+4 = 10, min(7+6; 12) = 12; Seq. 3 7+5 = 12, min(14; 14); Seq. 1 9+5 = 14, min(18; 18).

### 2.2 Seção 6 (os 15 exemplos, não só cinco)

Todas as faces de dado dão o resultado escrito e todas as chances P conferem:

| Ex. | Parada · dif. | Faces → resultado | P escrito | P refeito |
|---|---|---|---|---|
| 1 | 3 · 4 | 7, 4, 1 → 1 | 88% (≥1); 69% (≥2) | 88,0%; 68,8% |
| 2 | 4 · 5 | 9, 6, 3, 2 → 2 | 72% | 72,1% |
| 3 | 4 · 4 | 10, 6, 2, 5 → 4 | 35% | 35,2% |
| 4 | 6 · 5 | 8, 7, 3, 5, 6, 10 → 6 | 17% | 16,5% |
| 5 | 6 · 6 | 9, 8, 6, 4, 10, 2 → 5 | 22% | 22,3% |
| 6 | 5 · 7 | 4, 1, 3, 2, 6 → Falha Catastrófica | 4,7%; existir 80% | 4,7%; 79,8% |
| 7 | 7 · 5 | → 6 | 27% | 27,4% |
| 8 | 7 · 6 | → 4 | 50% | 50,0% |
| 9 | 9 · 5 | → 8 | 19% | 19,1% |
| 10 | 9 · 6 | → 5 | 50% | 50,0% |
| 11 | 10 · 6 | → 6 | 42% | 42,2% |
| 12 | 10 · 8/9 | 4, 0, 4 (acumulado 8) | fecha em 9 rolagens: 93% | 92,6% |
| 13 | 10 · 8/9 | 3, 0, 3, Falha Catastrófica (6 → 3) | 86%; dif. 10: média 1,4 e 24% de nova catástrofe; dif. 6: ~100% | 86,3%; 1,42 (piso 0) e 24,1%; 99,8% |
| 14 | 12 · 4 | → 9 | 50% | 49,9% |
| 15 | 10 · 8 | → 4 | 41% | 40,5% |

Também conferi: alocações somam o total em todos os exemplos; custos de Alvos e área seguem a tabela com linha 0 (RB-0046); reserva e investimento do Asceta (Corpóreo Seq. 7: reserva 3, máximo 2 por RB-0049); reservas do Sepultador (Corpóreo Seq. 4: 9) e do Misticologista (Místico Seq. 4: 12); dificuldade de resistência pelos pontos de Sequência (Ex. 4: 3; Ex. 7: 4; Ex. 9: 5); Sequências mínimas das condições usadas (Amedrontado, Adormecido, Imobilizado, Envenenado, Caído); assinaturas do Anexo A contra rb_pt:2539–2560 (Tolo, Porta, Demoníaca, Paragon, Roda); o −2 do Mágico em teste reativo (v1pt:54).

## 3. Teto de −3, piso de 3 e contradições

### 3.1 Teto de −3 e piso de 3
- **Nenhuma combinação dentro do documento quebra o teto ou o piso.** A §3.5 põe todos os focos e a Espiritualidade no mesmo teto ("Todo modificador soma no mesmo teto do livro"), e a §3.13 repete as travas. Os aumentos (efeito mantido, ritual) ficam fora do teto, o que casa com RB-0004 aceito ("reduções do jogador no máximo −3; aumentos externos à parte").
- **Risco a fechar no texto:** reduções que vêm de fora da §3.5 (o "Reduzir a dificuldade de um teste futuro" da tabela de Bônus; as reduções escritas nos Volumes, como o "−2 na dificuldade" de habilidades mentais na Forma do Visionário, v1pt:468, ou o "−2 na dificuldade de qualquer teste reativo" do Mágico, v1pt:54, que a própria §2 usa como base do contra-efeito) só ficam presas no −3 se a frase "Todo modificador" for lida como incluindo-as. Vale dizer isso com todas as letras.
- **Piso de 3:** o menor valor usado nos exemplos é 4; Sequência passada (4) com qualquer foco cai a 3 pelo piso. A resistência usa "pontos de Sequência do conjurador (piso 3)", e o teto 10 fica garantido porque os pontos vão até 10.

### 3.2 Contradições e lacunas (com evidência)
1. **Ritual de efeito × RB-0005 (aceito).** RB-0005 manda, para todo teste prolongado, "Número máximo de rolagens = Atributo + Habilidade", "Total negativo numa rolagem subtrai do acumulado" e "Falha Catastrófica zera o acumulado e encerra o teste". A §3.12 usa outro teto (Determinação + pontos de Sequência), soma +1 na dificuldade em vez de subtrair e corta pela metade. O documento não cita RB-0005 nem se declara exceção.
2. **Anexo A × V1-0035 (aceito).** V1-0035 troca a linha da Escuridão na tabela Os 22 Caminhos para "Ocultação, Sonhos, Tranquilidade, Infortúnio, Escuridão, Terror e Espiritualidade"; o Anexo A, que diz copiar essa tabela, mantém os quatro antigos. "Espiritualidade" como domínio é amplo demais para a Escada de Verbos (cobriria quase toda conjuração).
3. **Ponto de Espiritualidade obrigatório × errata E18.** O conjuntivo "custa ao menos 1 ponto de Espiritualidade" (§3.7; rb_pt:2687 "custa no mínimo 1 ponto") e o contra-efeito gasta 1 ponto (§3.10). Pela E18 ("é mínimo, não taxa à parte"), esse ponto também baixaria 1 na dificuldade. Os exemplos 4, 9, 10 e 14 tratam o ponto como taxa e não baixam a dificuldade. O documento precisa escolher e dizer.
4. **Exemplo 14 × §3.8.** O Bispo rola um conjuntivo improvisado na dif. 4 (Sequências passadas) e herda a cláusula escrita "mortais não testam" dos Poemas da Meia-Noite ("A variação mantém isso"). Pela §3.8, variação rola na dificuldade escrita, e "o improviso não traz o pacote". O exemplo junta a dificuldade barata do improviso com o pacote da habilidade escrita.
5. **Exemplo 6 × §3.1/§3.11.** O Ricochete "acontece com um sucesso", que só paga a existência, mas o exemplo aplica "2 níveis Fatal" no Asceta, o que custaria um segundo sucesso. Falta dizer quanto dano um Ricochete faz.
6. **Exemplo 2: área usada como alcance.** O Telepata compra "1 na área sala" para levar a habilidade de 20 m a 30 m. Nenhuma tabela da §3.6 compra alcance; a área (tamanho da região) não é distância. Falta uma regra de alcance (ou dizer que o alcance é sempre o teto da Escala).
7. **Teto de massa sem coluna.** A §3.13 diz que as Escalas de Alcance são "teto de área, alcance, massa e informação", mas a tabela do RB (rb_pt:2578) só tem Área de Efeito, Percepção e Deslocamento. Massa e Informação ficam sem teto aplicável.
8. **Focos dentro do ritual.** A §3.12 cobra 1 Espiritualidade por rolagem, e a §3.5 deixa gastar Espiritualidade como foco. Não diz se o foco vale uma vez para o ritual inteiro ou por rolagem, nem se o foco conta no investimento máximo por rolagem. A "Lição" do Ex. 13 supõe uma vez só.
9. **Rolagem perdida.** A §3.5 diz "ritual interrompido: +1 por rolagem perdida", a §3.12 só diz que quem falha na Determinação "perde a rolagem daquele intervalo". Não diz se a rolagem perdida custa Espiritualidade nem se conta como "sem sucesso líquido".
10. **Ricochete de habilidade com dificuldade escrita.** O peso do Ricochete vem da "dificuldade da tabela antes dos focos". Para variação de habilidade escrita na dif. 8 da própria Sequência (Ex. 11 e 15), não se sabe se vale o 8 escrito (Teste de Estabilidade) ou o 6 da tabela (nada).
11. **Condição rebaixada sem tabela.** A §3.10 dá dois casos (Adormecido → Confuso; Dominado → Amedrontado) e o Ex. 4 cria um terceiro (Amedrontado → Atordoado). Sem tabela, cada rebaixamento é decisão do Narrador na hora.

### 3.3 Afirmação que não se sustenta
- §5.1: "A curva fica mais plana sem inverter a ordem". Com assinatura 5, a Seq. 9 tem 6 dados (90% · 3,0) e passa a Seq. 7 com assinatura 1 (83% · 2,1) e a Seq. 5 sem assinatura (87% · 2,6). Assinatura 5 é possível na criação (teto 5 por Habilidade no Passo 5, rb_pt:908; Atuação, Prestidigitação, Furtividade etc. não têm a trava do Conhecimento perigoso). A inversão existe; o texto só a esconde ao comparar com assinatura 3.

## 4. Velocidade na mesa
- **Classificação (§3.3):** a pergunta 1 exige saber se alguma habilidade escrita do Caminho, em qualquer Sequência, "faz isto ou algo do mesmo tipo". Cada Caminho tem dezenas de habilidades; sem o construtor do site, a mesa para para procurar. É o mesmo "debate de plausibilidade" que a §1.2 quis evitar, trocado por consulta.
- **Contabilidade nova:** contador de Exposição por cidade com queda semanal, efeitos mantidos, estado do ritual (meta, acumulado, dificuldade, rolagens, Espiritualidade), cinco focos a conferir, três tipos de defesa e a tabela de Ricochete. Cada conjuração passa por cinco etapas e até sete tabelas.
- **O que é rápido:** a parada (pontos + assinatura), a dificuldade da tabela (4/6/8/10) e o teto de −3 continuam de cabeça; os exemplos mostram que, resolvida a classificação, a alocação sai em uma linha.

## 5. Equilíbrio
- A curva da §5.1 cresce com a Sequência e a assinatura achata as Sequências baixas sem tocar as altas (Seq. 2: +1,5 de média com assinatura 3); as metas de ritual dão as chances que o texto promete (local ~90%, épico ~60%, cataclísmico ~50%).
- Na dif. 10, 21% a 26% de Falha Catastrófica com gatilho estrutural, em qualquer parada; com −3, cai a 0,2–9%. O preço de esticar é real e os focos o compram, como a §5.2 diz.
- Pontos de atenção: a inversão da §3.3 acima; o Ex. 5 mostra que a habilidade escrita (Piroquinesia, aspecto Área: "cobrindo uma sala com 2 sucessos ou um prédio pequeno com 3", v1pt:1422) fica pior que o improviso, que compra a sala com 1 sucesso depois de RB-0046; a "regra mais favorável ao conjurador" (§3.3) premia ler a dúvida a favor de quem conjura.

## 6. O que corrigir antes do Portão 1
1. Declarar a §3.12 como exceção a RB-0005 (ou alinhar as duas regras).
2. Atualizar o Anexo A com V1-0035 e decidir se "Espiritualidade" entra como domínio.
3. Dizer se o ponto obrigatório do conjuntivo e do contra-efeito baixa a dificuldade (E18) e acertar os Ex. 4, 9, 10 e 14.
4. Reescrever o Ex. 14 (ou como variação na dificuldade escrita, ou como improviso sem a cláusula dos mortais) e o Ex. 6 (dano do Ricochete).
5. Regra de alcance e teto de Massa/Informação (ou tirar "massa e informação" da §3.13).
6. Foco no ritual (uma vez ou por rolagem) e rolagem perdida (custa ou não).
7. Ricochete para dificuldade escrita.
8. Tabela de condição rebaixada (as 21 condições, uma linha cada).
9. Corrigir a frase da §5.1 sobre a ordem e rotular a média como "com piso 0".
10. Escrever o EN da §3 (hoje só há o vocabulário).
