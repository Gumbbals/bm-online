# Registro de bugs — B&M Online

Severidade: crítico · alto · médio · baixo. Critério: o critério da auditoria (C1–C15) afetado.

| # | Bug | Como reproduzir | Esperado × obtido | Sev. | Crit. | Status |
|---|---|---|---|---|---|---|
| 1 | Troca de Caminho só aparecia **depois** de já ser Seq. 4: a próxima poção oferecida era a de Seq. 3 (relato do INRI no Discord) | Ficha Morte, Seq. 5 digerida → Avanço | Escolher a poção de Seq. 4 do caminho vizinho × só a do próprio caminho | alto | C4/C5 | **corrigido 01/12** |
| 2 | Grupo Senhor dos Mistérios trocava a partir da Seq. 4 (regra do autor: Seq. 3) | Ficha Tolo, Seq. 4 → card de troca | Sem troca na Seq. 4 × troca liberada | alto | C4 | **corrigido 01/12** |
| 3 | Textos da janela da poção em inglês na ficha em PT (digestão, ingredientes, Ritual pulado, Ingestão Precipitada) | Ficha PT → Beber a próxima poção | PT × EN | médio | C10 | **corrigido 01/12** |
| 4 | Criação guiada e ficha seguem o idioma do navegador, não o escolhido no site | Navegador em inglês, site em PT (bm-lang=pt) → #/criar | Passos em PT × em EN | médio | C10 | **corrigido 01/12 (ciclo 2)** |
| 5 | Ficha na aba Construção rola 13 px na horizontal em 360 px (selo SVG do cabeçalho) | 360×740 → ficha#build | Sem rolagem × 13 px | médio | C3 | **corrigido (v18: relógio decorativo recortado)** |
| 6 | 24 `<select>` sem nome acessível (rolador, efeitos, misticismo) | axe na ficha#play/#mystic | Rótulo × nenhum | alto | C2 | **corrigido (v18: nomes automáticos)** |
| 7 | `textarea` de Pistas e Vínculos sem rótulo | axe na ficha#journal | Rótulo × nenhum | médio | C2 | **corrigido (v18)** |
| 8 | Contraste 3,71:1 em `.nmlab` e no rodapé da ficha | axe em todas as abas da ficha | ≥4,5:1 × 3,71:1 | médio | C2 | **corrigido (v18: 5,67:1)** |
| 9 | Resultado das rolagens sem `aria-live` | Leitor de tela na ficha | Anúncio × silêncio | médio | C2 | **corrigido (v18)** |
| 10 | 54 de 215 controles da aba Jogo com menos de 24 px em 360 px | ficha#play mobile | ≥24 px × 21 px | médio | C2/C3 | **corrigido (v18: axe target-size 0)** |
| 11 | Início carrega `data/caminhos.json` inteiro (593 KB) e 3 fontes `.woff` (≈320 KB) | Lighthouse mobile em #/ | ≤500 KB × 1,49 MB; LCP 5,5 s | alto | C1 | **corrigido (v17: 447 KB, LCP 1,7 s)** |
| 12 | Ficha bloqueia a renderização com `ficha-fonts.css` em base64 (344 KB com brotli) | Lighthouse mobile na ficha | FCP ≤1,8 s × 3,8 s | alto | C1 | **corrigido (v17: FCP 1,7 s)** |
| 13 | Passos 5–7 da Criação guiada ficam em branco por segundos (iframe carrega a ficha inteira) | #/criar → Atributos | Conteúdo imediato × quadro vazio | médio | C1/C6 | aberto |
| 14 | Criação guiada conclui com atributos e habilidades sem distribuir, mostrando “Tudo certo” | #/criar, avançar sem distribuir | Aviso do que falta × “Tudo certo” | médio | C6 | **corrigido 01/12 (ciclo 2)** |
| 15 | Site não abre offline pela rota de fichas (só a ficha abre) | Visitar, ficar offline, abrir #/fichas | Abre do cache × erro de rede | médio | C14 | **corrigido (v18: pré-cache)** |
| 16 | Sincronização em nuvem sem controle de versão: a última gravação apaga a outra sem aviso | Editar a mesma ficha em 2 abas/aparelhos | Aviso de conflito × sobrescreve | alto | C11 | **corrigido 01/12 (ciclo 1)** |
| 17 | Apagar ficha é definitivo (sem lixeira) | #/fichas → Apagar → confirmar | Lixeira/desfazer × perda definitiva | médio | C11 | **corrigido 01/12 (ciclo 1)** |
| 18 | Sem cabeçalhos de segurança (CSP, X-Content-Type-Options, Referrer-Policy, Permissions-Policy) | `firebase.json` | Presentes × ausentes | médio | C12 | **corrigido 01/12 (ciclo 1)** |
| 19 | Ganhos de atributo das Sequências precisam ser somados à mão em “extra” | Ficha Tolo Seq. 9 | Percepção +1 automática × manual | alto | C4/C6 | **corrigido 01/12 (ciclo 2)** |
| 20 | `id="pout"` duplicado na ficha | Card de troca + Ritual | ids únicos × duplicado | baixo | C5 | **corrigido 30/11** |
| 21 | Textos de habilidades em EN usam he/him | Volumes EN | Linguagem neutra × he/him | baixo | C10 | aberto (combinado com Kajmil) |
| 22 | Livro de Regras diz “Permutabilidade a partir da Seq. 4” para todos; falta a exceção do Senhor dos Mistérios (Seq. 3) | Cap. 6, Leis do Divino | Texto com a exceção × sem | médio | C4 | aberto (livro) |
| 23 | Troca pela poção mostrava as habilidades do caminho antigo também na Sequência da troca | Morte Seq. 5 → poção da Escuridão Seq. 4 | Morte até a Seq. 5 × até a Seq. 4 | médio | C4 | **corrigido 01/12 (ciclo 2)** |
| 24 | Quem digita na ficha antes de ela terminar de carregar perde o texto (o carregamento sobrescreve) | Abrir ficha da nuvem e digitar o nome em menos de ~3 s | Texto preservado × perdido | médio | C1/C11 | corrigido (v17: ficha travada até os dados chegarem) |
