# Decisões sobre os 12 itens "G" (antes dependiam do dono; delegadas em 05/12/2026)

Critério: nada de segredo (webhook, token) no navegador; nada que exija servidor novo, mudança nas regras do Firestore de produção ou risco de perder dado de jogador. O que tem alternativa segura e já existente fica com ela.

| Nº | Item | Decisão | Motivo |
|---|---|---|---|
| 945 | Webhooks só por servidor, nunca pelo navegador | **Mantido como regra** | Nenhum webhook está no cliente; continua assim. |
| 451 | Rolagem para o Discord por webhook | **Substituído** por "Copiar para o Discord" (bm-v34) | Mesmo resultado sem segredo, sem servidor e sem risco de spam no canal. |
| 941 | Erratas enviadas pelo site caem no canal de Erratas | **Descartado** | O fórum de erros do Discord já é o fluxo; um formulário aberto viraria porta de spam no canal de anúncios. |
| 963 | Limite de envios contra spam | **Descartado** | Depende do 941. |
| 610 | Lembrete de sessão pelo Discord | **Substituído** pela próxima sessão no fuso de cada jogador (bm-v33) e pelos Eventos do próprio Discord | O Discord já lembra os interessados nos eventos; sem bot nem token. |
| 838 | Notificação pelo Discord via bot | **Descartado** | Exige bot hospedado e token; os Eventos do Discord cobrem o uso real. |
| 687 | Bot do Discord para rolar e registrar no site | **Descartado por ora** | Exige hospedagem e token; bots de dados comuns já atendem a mesa. Reavaliar se a comunidade pedir. |
| 688 | Comando no Discord com a ficha resumida | **Descartado por ora** | Mesmo motivo; o link público da ficha já mostra o resumo. |
| 671 | Sincronização só dos campos que mudam em jogo | **Descartado** | A campanha já acompanha as fichas ao vivo; o volume atual cabe na cota gratuita. |
| 664 | Wiki da campanha | **Aprovado, versão segura** | Páginas da mesa guardadas no próprio documento da campanha, que o Mestre já pode editar: sem mudar regras do Firestore. Visíveis a todos os membros (páginas secretas, item 665, não cabem nesse modelo). |
| 711 | Mundo compartilhado entre mesas | **Descartado** | Custo alto e exige novas regras de acesso entre campanhas. |
| 832 | Diário criptografado | **Descartado** | Senha esquecida = Diário perdido, contra a regra de nunca perder dado. O Narrador só vê fichas que o jogador liga à campanha. |

Também decidido:
- **"selamento" → "selagem" nos livros em PT.** Aprovado: entra na próxima revisão dos Volumes I e II (já listado em Erratas como planejado), com a mesma regra de concordância usada no site.
