# Recursos que não podem regredir

Lista curta do que já foi pedido, corrigido ou confirmado e não pode voltar a quebrar. Cada linha aponta o teste que roda em todo `build/release.sh` (via `build/audit/run_tests.py`) e no CI antes do deploy. Se um destes testes falhar, a versão não sai.

| Recurso | Regra | Teste |
|---|---|---|
| Permutabilidade | Grupo do Tolo (Tolo, Porta, Erro) só a partir da Sequência 3; os outros grupos a partir da Sequência 4. Cap. 6. | `build/t_v59.py`; troca na criação: `build/t_c6b.py`; vizinhos no compêndio: `build/t_v25.py` |
| Vários Caminhos | A troca registrada na criação chega à ficha com origem e destino. | `build/t_c6b.py` |
| Grande Antigo / Ritual de Acomodação Sefirótica | Opção de campanha, nunca na criação comum; regra atual do livro por padrão, ritual revisado e sandbox opcionais. | `build/t_v24.py`, `build/t_v59.py` |
| Suprimir Dor | Rola a Determinação máxima efetiva (Determinação − Sanidade perdida), com a dificuldade do ferimento. | `build/t_v59.py` |
| Resistir | Rola a Determinação máxima efetiva. | `build/t_v59.py` |
| "Levar meus dados e ir" | Aviso de mudança de domínio leva as fichas locais para o endereço novo, nos dois idiomas. | `build/t_v59.py` |
| Dados da ficha | Migração versionada (`sv`), nada se perde ao abrir uma ficha antiga; conflito entre aparelhos oferece as duas versões. | `build/audit/cloud.py` |
| Termos do sistema | "Defeito" (EN Flaw), "selagem" (nunca "selamento"), Determinação. | `build/t_data.py` |
| Paridade PT/EN | Nenhum texto da ficha sem as duas línguas. | `build/t_ptscan.py` e `build/scan_pt.js` (varreduras à parte, antes de cada onda) |
| Acessibilidade | Zero violações WCAG 2.2 AA (axe) nas rotas principais. | `build/t_c4.py` (a varredura completa de rotas, `build/audit/crawl.py`, roda à parte) |
| Firebase sob demanda | O início não carrega o Firebase para quem não entrou. | `build/t_lazyfb.py`, `build/t_v51.py` |

Ao acrescentar um recurso a esta lista, acrescente também o teste e a linha em `SUITES` de `build/audit/run_tests.py`.
