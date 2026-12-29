# Como publicar o B&M Online

O site é estático (`www/`) e fica no Firebase Hosting do projeto `bm-online-cbd97`, que atende **beyonders-mysteries.web.app** (canonical) e **bm-online-cbd97.web.app**.

## Publicação automática (padrão)

1. Prepare a versão: `bash build/release.sh bm-vNN` (reconstrói a ficha a partir de `sheet/`, as páginas estáticas, o herói e o service worker; roda os testes).
2. Registre a versão em `CHANGELOG.md` e em `NEWS` (`www/js/eng.js`).
3. Faça commit e push na `main`. O workflow **Publicar site** (`.github/workflows/deploy.yml`) roda a suíte de testes e, se ela passar, publica `www/` no canal live.
   - Pull requests também rodam a suíte, sem publicar.
   - Também pode ser disparado à mão em Actions → Publicar site → Run workflow.
   - A credencial é o segredo `FIREBASE_SERVICE_ACCOUNT_BM_ONLINE_CBD97` (conta de serviço `github-deploy`, só Hosting).

## Fluxo rápido (sem perder qualidade)

- **Local:** `FAST=1 ONLY="t_vNN.py ..." bash build/release.sh bm-vNN` reconstrói tudo, roda `t_data.py` e só as suítes novas ou ligadas ao que mudou. Sempre entra também um núcleo fixo de ~40 s (`t_c4`, `t_v90`, `t_v72`, `t_v59`: acessibilidade, ordem de títulos, impressão e não regredir), porque foi ali que o CI pegou quebras que a seleção manual deixou passar.
- **Servidor de teste:** `build/audit/serve.js` comprime com brotli 5 e guarda o resultado por arquivo; com brotli 11 o `caminhos.json` levava ~10 s por pedido.
- **Portão:** o CI roda a suíte completa dividida em 4 máquinas (`BM_SHARD`), cada uma em sequência e com 2ª tentativa para separar lentidão de defeito, e só publica se tudo passar. É o mesmo portão de antes; a diferença é não rodar a suíte inteira duas vezes.
- **Enquanto o CI roda:** prepara-se a próxima leva, e a suíte completa pode rodar local em paralelo (`BM_JOBS=4`) para achar falhas antes do CI terminar. Um push novo cancela o run anterior ainda em andamento, já que o novo contém tudo.
- **Suíte completa local:** `bash build/release.sh bm-vNN` (sem `FAST`) antes de mudanças grandes de formato de dados ou de regras.
- **Pacote do plano B:** `PACK=1` (só quando o Cloud Shell for necessário).

## Conferir

1. Nos dois domínios, `/sw.js` deve mostrar a versão nova.
2. `/caminhos/fool/` deve responder 200.
3. Na página inicial, não pode haver violação de CSP.

## Plano B (Cloud Shell)

Se o Actions falhar: `release.sh` gera partes em `dep_bm-vNN/`; envie-as ao Drive, baixe no Cloud Shell, junte com `cat`, extraia e rode `firebase deploy --only hosting --project bm-online-cbd97`.

## Selos do perfil público (itens 753 e 754)

`www/data/selos.json` liga o uid de uma conta aos selos cosméticos: `{"<uid>": {"ap": 1, "er": 1}}` (`ap` = apoiador pelo Ko-fi, Apoia.se ou LivePix, `er` = relatou errata). Só acrescente alguém a pedido da própria pessoa; o selo aparece no perfil público apenas se ela também marcar “Mostrar meus selos” no Perfil.
