# ESTADO 2.0

- **Atualizado:** 09/12/2026
- **Etapa atual:** 5 (ambiente, arte e identidade visual). Etapa 3 encerrada com 491 itens (sem cota, decisão do autor de 09/12); Etapa 4 pronta em `efeitos-v2.md`; questões abertas em `questoes-abertas.md`.
- **Pausa:** retomada marcada para 09/12 às 06:05 (horário de Brasília).
- **Contagem:** ver `python3 scripts/add.py stats`.
- **Estado de máquina:** `estado.json` (IDs dos Docs, pastas, contagens).
- **Próximas fases:** Etapa 4 (Efeitos), Etapa 5 = GUIA Fases 0, 2 e 3, Etapa 6 (verificador), Portão 1, Etapa 7 = GUIA Fases 1 e 4 a 7.
- **Caminho de download (Fase 0, 09/12):**
  - Firecrawl `formats:["file"]`: recusa imagem (só documento). Shell do ambiente: bloqueado pela lista de sites (não insistir). `fetch`/canvas/âncora pelo navegador: o arquivo não chega.
  - **Funciona:** abrir no Chrome do autor (Claude in Chrome) uma URL que o servidor entrega como download (ex.: `drive.google.com/uc?export=download&id=…`); o arquivo cai em `C:\Users\Usuário\Downloads` e entra no ambiente com `device_stage_files`. Testado com o Volume IV PT 1.2 (17,9 MB, completo: `pdf12/V4_PT.pdf`, md5 9757687f…).
  - **Pendente:** o Chrome do autor pergunta onde salvar cada arquivo; os downloads ficam "Não confirmado" até alguém responder. Pedido ao autor (09/12) para desligar "Perguntar onde salvar" durante a coleta das ~200 artes. Teste da imagem `OC22_Staff_of_the_Stars.png` refeito quando ele responder.
  - Envio de ~20 MB ao Drive: não testado ainda.
  - Artes já no computador do autor: `Downloads\B&M Artes` (aberturas 1.2, 1800 px) e `Downloads\B&M Artes - para enviar` (Cenas, Locais, Personagens; várias de 4.000 a 7.500 px). Servem às amostras e ao plano de arte.
- **Decisões:** `decisoes_2.0.md`.
