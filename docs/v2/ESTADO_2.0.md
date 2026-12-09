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
