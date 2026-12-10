# Notas do verificador, rodada 5 — `efeitos-v2.md`

## Objeto
- `docs/v2/efeitos-v2.md`, md5 `72ce670d…`, commit `59aae4a`. Ele aplica A1, B1, B2, B3 e B4 da rodada 4.
- X-0023, na última linha do id em `verificacao/correcoes_L_efeitos.jsonl` e em `livros-1000.jsonl`.
- Amostras: `motor/amostras.py`, função `p_criando`, e `amostras/amostras.pdf`, md5 `abfbc7bd…`, p. 89.

Só gravei este arquivo. As contas rodaram fora do repositório, com os scripts da rodada 3 que estão em `ferramentas_efeitos/`.

## 1. Confirmação das correções da rodada 4

| Correção | Aplicada como escrita? | Onde conferi |
|---|---|---|
| A1, §3.5, abertura | Sim, palavra por palavra, em PT e EN | `git diff 4a2e04d 59aae4a`. "A única exceção" não aparece mais no documento nem nas amostras. A frase nova está em `p_criando` e na p. 89 do PDF, que corta em "compo-", no hífen. O cânone (wiki, *Hermit Pathway/Abilities*, Warlock: "Material component: Using the materials to cast the Spell") e o v2pt:260 conferem. |
| B1, §8.4 | Sim | A lista tem RB-0046, RB-0056, RB-0001 e RB-0049, mais a dificuldade escrita (V2-0001, V1-0063, V4-0019, RB-0103) e "Fora disso…". Os quatro itens existem em `livros-1000.jsonl`, estão na §8.6 e tocam os Volumes citados. "Os Volumes não mudam de texto" agora é verdade. |
| B2, X-0023 | Sim | O texto novo termina em "…estar vendo um truque. [Adaptação]" / "…watching a trick. [Adaptation]", nos dois arquivos. As âncoras existem uma vez cada (`grep -F` no v1pt e no v1en). A decisão continua "proposta (Portão 1)". |
| B3, §1.2 e Anexo B.3 | Sim | A frase do Foco do Bruxo está nos dois lugares. |
| B4, §2 | Sim | O parágrafo está depois da tabela. As Tabelas de Efeitos da 1.2 (rb_pt:2722–2852) não têm massa nem peso, e a única Exposição de regra é a da organização (Cap. 10). |

## 2. Conferências repetidas

| O quê | Resultado |
|---|---|
| §5 | 85 células, 0 divergência |
| §6 e os dois boxes da §3.8 | 15 exemplos e 2 boxes, 0 divergência |
| §3 PT × §3-EN | Mesmos números nas 13 subseções; nenhum ID de item ou errata. O "foco" e o "focus" que aparecem são só a frase que nega o foco; o "Acting" da 3.4 EN é o termo do `rb_en`. |
| Anexo A | 22 linhas iguais ao Livro de Regras |
| Erratas do Cap. 5 (E09, E10, E17, E19) | Todas presentes, PT e EN |
| Amostras | As frases de regra de `p_criando` são as da §3 PT. As 38 diferenças são a Referência Rápida, as remissões pelo nome da seção, o texto de abertura da 1.2 e o Na Mesa condensado. |

## 3. Notas

| Critério | R4 | R5 | Por quê |
|---|---|---|---|
| (a) a evidência confere | 92 | **95** | As duas afirmações falsas saíram: a "única exceção" da §3.5 e a §8.4 incompleta. Contas, citações e cânone conferem. |
| (b) os problemas são reais | 90 | **95** | A §2 agora mostra as duas lacunas da 1.2 que justificam Massa e Exposição, e conferi as duas nas fontes. |
| (c) resolve sem criar outro problema | 93 | **95** | As cinco correções não criaram nenhum problema novo. A §3.5 fica coerente com a Infusão de Sonhos (reduções escritas e Contágio), com o Astrólogo (adivinhação do Cap. 6) e com o Bruxo (componente como requisito). |
| (d) cânone, pedidos, termos, decisões | 92 | **95** | Os dois pedidos estão cumpridos. O Desempenho de Palco depende do aval do autor ao X-0023, que já está no §8.5. O cânone do Bruxo é respeitado, a marca [Adaptação] está no X-0023 e os termos fixos estão certos. |
| (e) pronto para aplicar | 92 | **95** | PT e EN estão completos e iguais, sem ID, e as amostras acompanham. |
| (f) jogável e equilibrado | 93 | **95** | Na mesa, a §3.5 agora responde sem ambiguidade o que baixa e o que não baixa a dificuldade, inclusive para o Bruxo e o Astrólogo. |

## 4. O que resta

Nenhum defeito A. Sobra um B opcional, só em texto do documento:

**B1, Anexo B.3, item Focos.** "o que baixa a dificuldade é a Espiritualidade investida e a Lei da Similaridade (Cap. 6)" resume menos que a §3.5, que também admite as reduções escritas das habilidades, como a da Infusão de Sonhos. Não afeta o livro. Se quiser alinhar, troque por: "…e o que baixa a dificuldade é a Espiritualidade investida, a Lei da Similaridade (Cap. 6) e as reduções escritas das habilidades."

Também ficam, por decisão e não por defeito, os três pontos que o §8.5 leva ao autor no Portão 1:
- a Similaridade com retrato ou boneca do alvo;
- o Anel de Lilith (X-0021);
- o Desempenho de Palco (X-0023).
